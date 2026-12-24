import csv
import json

with open("gen_data_j24_part11.json", "r", encoding="utf-8") as f:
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
        min_rok = years[0] if years else 1749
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


def w(skan, rok, nazwa, rola, kontekst):
    return {"skan": skan, "rok": rok, "nazwa": nazwa, "rola": rola, "kontekst": kontekst}


entries = [
    ("Helena", "Ptaszczykowa", "", "Stróża", "Poddana ze wsi Stróża zeznająca jako świadek w sprawie przeciw Pawłowi Strudze (1759)", [
        w(276, 1759, "Testis secundus Helena Ptaszczykowa ex villa Stróża", "Świadek", "Zeznanie z 27 VIII 1759")
    ]),
    ("Leybusiewicz", "Struski", "", "Kraśnik (kahał)", "Starozakonny obywatel kraśnicki zeznający w sprawie Matyasza Ptaszczyka ze Stróży przeciw Pawłowi Strudze (1759)", [
        w(276, 1759, "Starozakonny Leybusiewicz Struski obyw. krasn.", "Świadek", "Zeznanie z 27 VIII 1759")
    ]),
    ("Wawrzyniec", "Pałukowski", "", "Sieniawa / Kraśnik", "Mularz rodem z Sieniawy zeznający jako świadek ze strony Pawła Strugi (1759)", [
        w(276, 1759, "Honestus Laurentius Pałukowski mularz z miasta Sieniawy", "Świadek", "Zeznanie z 27 VIII 1759")
    ]),
    ("Paweł", "Struga", "", "Kraśnik", "Mieszczanin kraśnicki skazany na 4 grzywny za pobicie Matyasza Ptaszczyka i jego żony (1759)", [
        w(276, 1759, "uczciwy Paweł Struga M.K.", "Pozwany", "Dekret 4 grzywien")
    ]),
    ("Matyasz", "Ptaszczyk", "", "Stróża", "Poddany ze wsi Stróża wygrywający sprawę o pobicie przeciw Pawłowi Strudze (1759)", [
        w(276, 1759, "pracowity Matyasz Ptaszczyk ze wsi Stróży", "Powód", "Dekret z 27 VIII 1759")
    ]),
    ("Andrzej", "Kis", "Kos?", "Stróża / Kraśnik", "Wymieniony w dekrecie Ptaszczyka ze Strugą jako pan dworski (1759)", [
        w(276, 1759, "pan uczciwy Andrzej Kis [Kos?]", "Wspomniany", "Dekret z 27 VIII 1759")
    ]),
    ("Antoni", "Suliczyński", "", "Kraśnik", "Ławnik kraśnicki pozywający Michała Posuniaka i jego syna Stanisława o zgubioną poduszkę (1759)", [
        w(277, 1759, "Sławet. [Antoni] Suliczyński Ł.K.", "Powód", "Sprawa o poduszkę"),
        w(278, 1759, "Sławetny Antoni Suliczyński Ł.K.", "Powód", "Dekret 3,5 grzywny")
    ]),
    ("Michał", "Posuniak", "", "Kraśnik", "Mieszczanin pozwany przez Suliczyńskiego o poduszkę oraz w sporze z Łukaszem Krzeszowskim o chałupę i ogródek (1749, 1759)", [
        w(277, 1759, "uczciwy Michał Posuniak M.K.", "Pozwany", "Sprawa o poduszkę"),
        w(278, 1759, "Michał Posuniak", "Ojciec pozwanego", "Dekret o poduszkę"),
        w(279, 1749, "uczciwy Michał Posoniak [Posuniak]", "Powód", "Sprawa o domek z 1745 r."),
        w(281, 1749, "uczciwy Michał Posoniak [Posuniak]", "Powód", "Inkwizycja z 23 VII 1749"),
        w(282, 1749, "uczciwy Michał Posoniak", "Powód", "Dalsze zeznania i dylacja"),
        w(283, 1749, "uczciwy Michał Posoniak [Posuniak]", "Manifestujący", "Manifestacja z 28 VII 1749"),
        w(286, 1749, "uczciwy Michał Posoniak", "Powód", "Zeznanie Dorobowicza"),
        w(287, 1749, "uczciwy Michał Posoniak", "Powód", "Skarga z 8 VIII 1749"),
        w(288, 1749, "uczciwy Michał Posoniak", "Powód", "Dekret 15 zł"),
        w(290, 1749, "uczciwy Michał Posoniak [Posuniak]", "Strona", "Dylacja z Adamem Posuniakiem")
    ]),
    ("Stanisław", "Posuniak", "", "Kraśnik", "Syn Michała Posuniaka skazany na 3,5 grzywny i przeproszenie Antoniego Suliczyńskiego za poduszkę (1759)", [
        w(277, 1759, "syn [Michała Posuniaka]", "Pozwany", "Sprawa o poduszkę"),
        w(278, 1759, "Michała Posuniaka syn Stanisław", "Pozwany", "Dekret 3,5 grzywny")
    ]),
    ("Tomasz", "Łykas", "", "Kraśnik", "Winiarz pozywający Annę wdowę Mogilakową o pozostałe rzeczy po żonie (1759)", [
        w(277, 1759, "Tomasz Łykas winiarz", "Powód", "Sprawa z 29 VIII 1759"),
        w(278, 1759, "Tomasz Łykas", "Powód", "Dokończenie dylacji")
    ]),
    ("Anna", "Mogilakowa", "Strzelecka", "Kraśnik", "Wdowa po nieboszczyku Andrzeju Mogile alias Strzeleckim pozwana przez Tomasza Łykasa (1759)", [
        w(277, 1759, "Anna wdowa mogilakowa po Andrzeju Mogile alias Strzeleckim", "Pozwana", "Sprawa z 29 VIII 1759"),
        w(278, 1759, "Anna Mogilakowa", "Pozwana", "Dokończenie dylacji")
    ]),
    ("Andrzej", "Mogiła", "Strzelecki", "Kraśnik", "Zmarły mąż Anny Mogilakowej (zm. przed 1759)", [
        w(277, 1759, "nieboszczyk Andrzej Mogiła alias Strzelecki", "Zmarły", "Sprawa Łykasa z Mogilakową")
    ]),
    ("Wawrzyńcowa", "Posuniakowa", "", "Kraśnik", "Mieszczka zgłaszająca przed sądem pretensję o dług (1759)", [
        w(278, 1759, "uczciwa Wawrzyńcowa Posuniakowa", "Wierzycielka", "Pretensja długu z 29 VIII 1759")
    ]),
    ("Mikołaj", "Nowak", "", "Kraśnik", "Przedmieszczanin (Nowaczek) w sporach z Tomaszem Młynarczykiem, Wojciechem Bąkowskim i Jadwigą Tokarzową oraz przyjęty do prawa miejskiego w 1762 r. (1749, 1762)", [
        w(279, 1749, "uczciwy Mikołaj Nowaczek przedmieszczanin kraśnicki", "Manifestujący", "Manifestacja z 17 VII 1749"),
        w(280, 1749, "uczciwy Mikołaj Nowaczek", "Powód", "Sprawa o pasiekę i pszczoły"),
        w(281, 1749, "uczciwy Mikołaj Nowaczek", "Powód", "Dekret 14 zł przeciw Tokarzowej"),
        w(293, 1762, "Mikołaj Nowak", "Nowy mieszczanin", "Przysięga miejska 3 III 1762")
    ]),
    ("Tomasz", "Młynarczyk", "", "Kraśnik", "Mieszczanin protestowany przez Mikołaja Nowaczka o zadanie cudzołóstwa i ugryzienie w palec (1749)", [
        w(279, 1749, "uczciwy Tomasz Młynarczyk", "Protestowany", "Manifestacja z 17 VII 1749")
    ]),
    ("Łukasz", "Krzeszowski", "Kreszowski?, Kresiowski?", "Kraśnik", "Sławetny w procesie z Michałem Posuniakiem o chałupę z 1745 r. oraz z Wigdorem Leybowiczem o rabunek w Modliborzycach (1749)", [
        w(279, 1749, "Sławetny Łukasz Krzeszowski", "Pozwany", "Sprawa o domek z 1745 r."),
        w(281, 1749, "Łukasz Krzeszowski", "Pozwany", "Inkwizycja Posuniaka"),
        w(282, 1749, "Sławetny Łukasz Krzeszowski", "Pozwany", "Komplanacja z Posuniakiem"),
        w(283, 1749, "Sławetny Łukasz Krzeszowski", "Protestowany", "Manifestacja Posuniaka"),
        w(286, 1749, "Łukasz Krzeszowski", "Pozwany", "Zeznanie Dorobowicza"),
        w(287, 1749, "Sławetny Łukasz Krzeszowski", "Pozwany", "Skarga Posuniaka"),
        w(288, 1749, "Sławetny Łukasz Krzeszowski", "Pozwany", "Dekret 15 zł"),
        w(296, 1749, "Sławetny Łukasz Krzeszowski", "Pozwany", "Sprawa Wigdora Leybowicza"),
        w(297, 1749, "Sławetny Łukasz Krzeszowski", "Pozwany", "Ugoda o dwa szóstaki bite")
    ]),
    ("Katarzyna", "Tokarzowa", "", "Kraśnik", "Wdowa dochodząca od Jana Wiatrka rozmierzenia sznura Starobratowskiego na Rabińcu (1749)", [
        w(280, 1749, "uczciwa Katarzyna Tokarzowa wdowa", "Powódka", "Dekret z 18 VII 1749")
    ]),
    ("Jan", "Wiatrek", "", "Kraśnik", "Przedmieszczanin skazany na 1 grzywnę za sianie na nierozdzielonym sznurze Starobratowskim (1749)", [
        w(280, 1749, "uczciwy Jan Wiatrek", "Pozwany", "Dekret z 18 VII 1749")
    ]),
    ("Wojciech", "Bąkowski", "Łakowski?", "Kraśnik", "Mieszczanin w sporze pasiecznym z Mikołajem Nowaczkiem o pniaki pszczół, siekierę i jęczmień (1749)", [
        w(280, 1749, "uczciwy Wojciech Bąkowski [Łakowski?]", "Pozwany", "Dekret o 5 zł i półrojek")
    ]),
    ("Jadwiga", "Potokowiczowa", "Piotrowa Potokowiczowa, Tokarzowa?", "Kraśnik", "Wdowa pozwana przez Mikołaja Nowaczka o 14 zł i Ewę Tokarzównę o staje żyta oraz protestowana przez Macieja Bryczka (1749)", [
        w(281, 1749, "uczciwa Jadwiga Tokarzowa wdowa", "Pozwana", "Dekret 14 zł w dwóch ratach"),
        w(285, 1749, "uczciwa Jadwiga Tokarzowa wdowa", "Pozwana", "Dekret o staje żyta"),
        w(291, 1749, "uczciwa Jadwiga Potokowiczowa", "Protestowana", "Manifestacja Macieja Bryczka")
    ]),
    ("Jan", "Szubartowski", "Szubertowski?", "Kraśnik", "Sławetny manifestujący przeciw Antoniemu Pilaszkiewiczowi o niepopieranie rozpoczętego procesu (1749)", [
        w(281, 1749, "Sławetny Jan Szubartowski", "Manifestujący", "Manifestacja z 18 VII 1749")
    ]),
    ("Antoni", "Pilaszkiewicz", "", "Kraśnik", "Sławetny protestowany przez Jana Szubartowskiego o zwłokę w procesie (1749)", [
        w(281, 1749, "Sławetny Antoni Pilaszkiewicz", "Protestowany", "Manifestacja Szubartowskiego")
    ]),
    ("Maciej", "Struga", "", "Kraśnik", "Świadek zeznający o konsensie na ćwierć Chudowską i umowie z Antonim Troyczakiem (1749)", [
        w(281, 1749, "1mus Testis Uczciwy Maciey Struga", "Świadek", "Inkwizycja z 23 VII 1749")
    ]),
    ("Antoni", "Troyczak", "", "Kraśnik", "Świadek zeznający w sprawie ćwierci Chudowskiej i chałupy Michała Posuniaka (1749)", [
        w(281, 1749, "2dus Testis Antoni Troyczak", "Świadek", "Inkwizycja z 23 VII 1749")
    ]),
    ("[N.N.]", "Łoziński", "", "Kraśnik (okolica)", "JMć Pan, który odebrał ćwierć Chudowską Troyczakowi i oddał ją Łukaszowi Krzeszowskiemu (1749)", [
        w(281, 1749, "JMć Pan Łoziński", "Urzędnik / Dysponent", "Zeznanie Macieja Strugi")
    ]),
    ("Maryna", "Bąkowska", "Bączkowska?", "Kraśnik", "Świadek zeznający o skargach żony Łukasza Krzeszowskiego na Michała Posuniaka (1749)", [
        w(282, 1749, "3tius Testis Uczciwa Maryna Bąkowska [Bączkowska?]", "Świadek", "Inkwizycja z 23 VII 1749")
    ]),
    ("Adam", "Posuniak", "", "Kraśnik", "Świadek w sprawie Michała Posuniaka z Krzeszowskim oraz strona w sprawie z Michałem Posuniakiem (1749)", [
        w(282, 1749, "4tus Testis Uczciwy Adam Posoniak [Posuniak]", "Świadek", "Inkwizycja z 23 VII 1749"),
        w(290, 1749, "uczciwy Adam Posoniak [Posuniak]", "Strona", "Dylacja z Michałem Posuniakiem")
    ]),
    ("Marcinowa", "Madeyczykowa", "", "Kraśnik", "Mieszczka prezentująca obdukcję ran zadanych przez męża (1749)", [
        w(282, 1749, "uczciwa Marcinowa Madeyczykowa", "Poszkodowana", "Obdukcja z 28 VII 1749")
    ]),
    ("Marcin", "Madeyczyk", "", "Kraśnik", "Mąż oskarżony o pobicie żony i wyrwanie jej włosów (1749)", [
        w(282, 1749, "mąż [Marcin Madeyczyk]", "Oskarżony", "Obdukcja Marcinowej Madeyczykowej")
    ]),
    ("Wojciech", "Tokarczyk", "", "Kraśnik", "Przedmieszczanin w sporze z Ewą Tokarczykówną o ćwierć Tokarzowską oraz powołany w sprawie Pawła Biegaya (1749)", [
        w(283, 1749, "uczciwy Wojciech Tokarczyk", "Powód", "Dekret z 28 VII 1749"),
        w(284, 1749, "Wojciech Tokarczyk", "Powód", "Dokończenie dekretu"),
        w(299, 1749, "Wojciech Tokarczyk", "Świadek", "Sprawa Pawła Biegaya"),
        w(300, 1749, "uczciwy Wojciech Tokarczyk", "Świadek", "Dylacja z 14 III 1749")
    ]),
    ("Ewa", "Tokarczykówna", "Tokarzówna?", "Kraśnik", "Panna służąca pozywana przez Wojciecha Tokarczyka i pozywająca Jadwigę Tokarzową o ćwierć Tokarzowską (1749)", [
        w(283, 1749, "uczciwa Ewa Tokarczykowa / Ewa Tokarzówna panna", "Pozwana", "Dekret z 28 VII 1749"),
        w(284, 1749, "Ewa Tokarczykowa", "Pozwana", "Dokończenie dekretu"),
        w(285, 1749, "uczciwa Ewa Tokarzówna panna", "Powódka", "Dekret o staje żyta")
    ]),
    ("Wojciech", "Wilczyński", "", "Kraśnik", "Opiekun ćwierci Tokarzowskiej podczas służby Ewy Tokarzówny (1749)", [
        w(283, 1749, "uczciwy Wojciech Wilczyński", "Opiekun", "Dekret Tokarczyka z Tokarzówną"),
        w(285, 1749, "Wojciech Wilczyński", "Opiekun", "Dekret z 2 VIII 1749")
    ]),
    ("Marcin", "Morel", "", "Kraśnik", "Mieszczanin w gwałtownym zatargu z żołnierzem Janem Politańskim oraz oskarżony przez Jana Pszczołę o zabranie pieniędzy za wieprze (1749)", [
        w(284, 1749, "uczciwy Marcin Morel", "Manifestujący", "Zatarg z Janem Politańskim"),
        w(285, 1749, "Marcin Morel", "Protestowany", "Remanifestacja Politańskiego"),
        w(290, 1749, "uczciwy Marcin Morel", "Protestowany", "Manifestacja Jana Pszczoły")
    ]),
    ("Jan", "Politański", "", "Kraśnik (garnizon)", "Żołnierz komendy stacjonującej w Kraśniku w zatargu z Marcinem Morelem o podarcie kołmana i obelgi (1749)", [
        w(284, 1749, "Pan Jan Politański", "Protestowany / Remanifestujący", "Sesja z 30 VII 1749"),
        w(285, 1749, "Pan Jan Politański", "Remanifestujący", "Dokończenie remanifestacji")
    ]),
    ("Łukasz", "Głowacki", "", "Kraśnik", "Dawny przedmieszczanin kraśnicki, później żołnierz komendy w Kraśniku (1749)", [
        w(284, 1749, "Łukasz Głowacki quondam przedmieszczanin kraśnicki, żołnierz", "Wspomniany", "Manifestacja Marcina Morela")
    ]),
    ("Stanisław", "Zaruski", "", "Kraśnik (okolica)", "Szlachcic manifestujący przeciw złotnikowi Herszkowi Abraamowiczowi o niewykonanie sygnetu, pobicie w nos i wyrwanie szabli (1749)", [
        w(285, 1749, "Pan Stanisław Zaruski", "Manifestujący", "Manifestacja z 4 VIII 1749"),
        w(286, 1749, "Stanisław Zaruski", "Manifestujący", "Dokończenie manifestacji")
    ]),
    ("Herszek", "Abraamowicz", "", "Kraśnik (kahał)", "Złotnik kraśnicki protestowany przez Stanisława Zaruskiego o pobicie w nos i wyrwanie szabli przy sporze o sygnet (1749)", [
        w(285, 1749, "Niewierny Herszek Abraamowicz Złotnik Obywatel Kraśnicki", "Protestowany", "Manifestacja Zaruskiego"),
        w(286, 1749, "Herszek Abraamowicz Złotnik", "Protestowany", "Dokończenie manifestacji")
    ]),
    ("Wojciech", "Dorobowicz", "Doroszkowicz?", "Kraśnik", "Sławetny świadek zeznający przy kupnie chałupy Michała Posuniaka w 1745 r. (1749)", [
        w(286, 1749, "1mus Testis Sławetny Woyciech Dorobowicz [Doroszkowicz?]", "Świadek", "Inkwizycja z 4 VIII 1749")
    ]),
    ("Wojciech", "Buś", "Ruś?, Paszkowski?", "Kraśnik", "Mieszczanin zgłaszający wizję szkody 10 snopów żyta przeciw synowi burmistrza Grzegorza Pilaszkiewicza (1749)", [
        w(287, 1749, "uczciwy Woyciech Buś", "Poszkodowany", "Wizja szkody z 8 VIII 1749")
    ]),
    ("Kazimierz", "Słomkowski", "", "Kraśnik", "Sławetny delegowany wraz z Antonim Suliczyńskim do wizji szkody w życie Wojciecha Busia (1749)", [
        w(287, 1749, "Sławetny Kazimierz Słomkowski", "Deputowany", "Wizja szkody z 8 VIII 1749")
    ]),
    ("Grzegorz", "Pilaszkiewicz", "", "Kraśnik", "Burmistrz kraśnicki, którego syn oskarżony o szkodę u Busia, oraz powód przeciw Pawłowi Biegajowi o pomówienie (1749)", [
        w(287, 1749, "Sławetny Grzegorz Pilaszkiewicz Burmistrz Kraśnicki", "Ojciec oskarżonego", "Wizja szkody Busia"),
        w(295, 1749, "Sławetny Grzegorz Pilaszkiewicz", "Powód", "Sprawa o szarwarkowe pieniądze"),
        w(299, 1749, "Sławetny Grzegorz Pilaszkiewicz", "Powód", "Wyrok 8 grzywien na Biegaya"),
        w(300, 1749, "Sławetny Grzegorz Pilaszkiewicz", "Pozwany", "Dylacja z 14 III 1749")
    ]),
    ("Szymon", "Marszałkowski", "", "Kraśnik", "Zacnie Sławetny wójt kraśnicki przewodniczący sądowi w sprawie Posuniaka z Krzeszowskim (1749)", [
        w(288, 1749, "Zacnie Sławetny Szymon Marszałek [Marszałkowski] Wóyt Kraśnicki", "Wójt / Sędzia", "Sąd z 8 VIII 1749")
    ]),
    ("Mateusz", "Szudłt", "Szuldt?", "Kraśnik", "Kramarz w sporze na rynku z Michałem Nowickim o miejsce pod kram i zarzut bękarctwa (1749)", [
        w(288, 1749, "uczciwy Mathaeusz Szudłt [Szuldt?] kramarz", "Powód", "Inkwizycja z 16 VIII 1749"),
        w(289, 1749, "uczciwy Mathaeusz Szudłt kramarz", "Powód", "Dekret z nakazem okazania metryki")
    ]),
    ("Józef", "Ziutkowski", "Ziółkowski?", "Kraśnik", "Kramarz zeznający jako świadek w sporze Mateusza Szudłta z Michałem Nowickim (1749)", [
        w(288, 1749, "1mus Testis Uczciwy Józef Ziutkowski [Ziółkowski?]", "Świadek", "Inkwizycja z 16 VIII 1749"),
        w(289, 1749, "Józef Ziutkowski [Ziółkowski?]", "Świadek", "Dokończenie zeznania")
    ]),
    ("Michał", "Nowicki", "", "Kraśnik", "Kramarz skazany na 2 grzywny dla Mateusza Szudłta za zabranie miejsca na rynku i obelgi (1749)", [
        w(289, 1749, "uczciwy Michał Nowicki kramarz", "Pozwany", "Dekret z 16 VIII 1749")
    ]),
    ("Jan", "Pszczoła", "Psczoła?", "Kraśnik", "Mieszczanin protestujący przeciw Marcinowi Morelowi o zagarnięcie pieniędzy za parę wieprzów (1749)", [
        w(290, 1749, "uczciwy Jan Psczoła [Pszczoła]", "Manifestujący", "Manifestacja z 18 VIII 1749")
    ]),
    ("[N.N.]", "Wybranowski", "", "Kraśnik (okolica)", "WIMć Pan, którego kuchmistrz kupował parę wieprzów od żony Jana Pszczoły za 4 czerwone złote (1749)", [
        w(290, 1749, "WIMć Pan Wybranowski", "Pan dworski", "Manifestacja Jana Pszczoły")
    ]),
    ("Bartłomiej", "Zdybeł", "", "Kraśnik", "Świadek powołany przez Michała i Adama Posuniaków w sprawie z dekretami cechowymi (1749)", [
        w(290, 1749, "Bartłomiej Zdybeł", "Powołany świadek", "Dylacja z 18 VIII 1749")
    ]),
    ("Maciej", "Bryczek", "", "Kraśnik", "Mieszczanin manifestujący przeciw Jadwidze Potokowiczowej o pobicie na weselu i zadanie kradzieży mięsa (1749)", [
        w(291, 1749, "uczciwy Maciey Bryczek", "Manifestujący", "Manifestacja z 30 I 1749")
    ]),
    ("Szymon", "Szankiewicz", "Stankiewicz?, Kańkiewicz?", "Kraśnik", "Burmistrz kraśnicki przeprowadzający rewizję w domu Jana Fisiera za skradzionym owsem (1749)", [
        w(291, 1749, "Sławetny Szymon Szankiewicz Burmistrz Kraśnicki", "Powód / Burmistrz", "Wizja z 1 II 1749"),
        w(292, 1749, "Szymon Szankiewicz", "Powód", "Dekret na Fisiera i Gordela")
    ]),
    ("Jan", "Fisier", "Fissier?", "Kraśnik", "Mieszczanin skazany z Walentym Gordelem za kradzież owsa burmistrza Szankiewicza (1749)", [
        w(291, 1749, "Jan Fissier [Fisier?]", "Pozwany", "Wizja i proces z 1 II 1749"),
        w(292, 1749, "Jan Fissier [Fisier?]", "Pozwany", "Dekret z grzywnami do kaplicy Różańcowej")
    ]),
    ("Franciszek", "Kosidło", "", "Kraśnik", "Towarzyszący burmistrzowi Szankiewiczowi przy rewizji i odnalezieniu owsa (1749)", [
        w(291, 1749, "Franciszek Kosidło", "Asystujący", "Wizja z 1 II 1749")
    ]),
    ("Antoni", "Petrykowski", "Strykowski?", "Kraśnik", "Rezydent obecny przy wizji skradzionego owsa u Jana Fisiera (1749)", [
        w(291, 1749, "Sławetny Antoni Petrykowski Rezydent", "Świadek wizji", "Wizja z 1 II 1749")
    ]),
    ("Mikołaj", "Biegaj", "Biegay", "Kraśnik", "Sławetny obecny przy wizji skradzionego owsa burmistrza Szankiewicza (1749)", [
        w(291, 1749, "Mikołaj Biegay", "Świadek wizji", "Wizja z 1 II 1749")
    ]),
    ("Maciej", "Latosowicz", "Łatoszowicz?", "Kraśnik", "Ławnik kraśnicki obecny przy wizji skradzionego owsa (1749)", [
        w(291, 1749, "Sławetny Maciey Latosowicz Ławnik", "Ławnik", "Wizja z 1 II 1749")
    ]),
    ("Antoni", "Tokarczyk", "", "Kraśnik", "Ławnik i powód przeciw Pawłowi Biegajowi oraz przeciw Jakubowi Bieleckiemu o bydło i dług (1749)", [
        w(291, 1749, "Antoni Tokarczyk Ławnik", "Ławnik", "Wizja z 1 II 1749"),
        w(295, 1749, "Sławetny Antoni Tokarczyk", "Powód", "Sprawa z Pawłem Bielskim"),
        w(298, 1749, "uczciwy Antoni Tokarczyk", "Powód", "Sprawa z Jakubem Bieleckim"),
        w(299, 1749, "uczciwy Antoni Tokarczyk", "Powód", "Dekret 3 zł i sprawa Biegaya"),
        w(300, 1749, "Sławetny Antoni Tokarczyk", "Pozwany", "Dylacja z 14 III 1749")
    ]),
    ("Walenty", "Gordel", "Jordel?", "Kraśnik", "Współpozwany z Janem Fisierem przez Szymona Szankiewicza o kradzież owsa (1749)", [
        w(291, 1749, "Walenty Gordel [Jordel?]", "Pozwany", "Sprawa z 1 II 1749"),
        w(292, 1749, "Walenty Gordel [Jordel?]", "Pozwany", "Dekret z 1 II 1749")
    ]),
    ("Kazimierz", "Bakałarczyk", "", "Pasieka", "Pracowity ze wsi Pasieki obiecujący posag (2 krowy, zboże, tatarka) dla córki Katarzyny i zięcia Macieja (1749)", [
        w(292, 1749, "Pracowity Kazimierz Bakałarczyk ze wsi Pasieki (+)", "Ojciec panny młodej", "Zapis posagu z 14 II 1749")
    ]),
    ("Katarzyna", "Bakałarczykówna", "", "Pasieka", "Córka Kazimierza Bakałarczyka zaręczona z parobkiem Maciejem z Pasieki (1749)", [
        w(292, 1749, "córka Katarzyna [Bakałarczykówna]", "Panna młoda", "Zapis posagu z 14 II 1749")
    ]),
    ("Maciej", "[Parobek z Pasieki]", "", "Pasieka", "Parobek na Pasiece biorący za żonę Katarzynę Bakałarczykównę z posagiem (1749)", [
        w(292, 1749, "Maciey parobek na Pasiece", "Pan młody", "Zapis posagu z 14 II 1749")
    ]),
    # Wszyta kartka przyjęć do prawa miejskiego 1761-1766 (#293-#294)
    ("Jakub", "Pawłowski", "", "Kraśnik", "Młody mieszczanin wpisany na liście przyjęć do prawa miejskiego (1761–1766)", [
        w(293, 1761, "Jakub Pawłowski", "Nowy mieszczanin", "Wszyty rejestr prawa miejskiego")
    ]),
    ("Bartłomiej", "Grządka", "", "Kraśnik", "Młody mieszczanin wpisany na liście przyjęć do prawa miejskiego (1761–1766)", [
        w(293, 1761, "Bartłomiey Grządka", "Nowy mieszczanin", "Wszyty rejestr prawa miejskiego")
    ]),
    ("Matyasz", "Kępa", "", "Kraśnik", "Młody mieszczanin wpisany na liście przyjęć do prawa miejskiego (1761–1766)", [
        w(293, 1761, "Matyasz Kępa młodzi", "Nowy mieszczanin", "Wszyty rejestr prawa miejskiego")
    ]),
    ("Franciszek", "Frankiewicz", "", "Kraśnik", "Mieszczanin wpisany pod datą 6 II 1761 r. na liście przyjęć do prawa miejskiego (1761)", [
        w(293, 1761, "uczciwy Fran. Frankiewicz", "Nowy mieszczanin", "Wpis z 6 II 1761")
    ]),
    ("Jakub", "Jasiewicz", "", "Kraśnik", "Mieszczanin wpisany pod datą 6 II 1761 r. na liście przyjęć do prawa miejskiego (1761)", [
        w(293, 1761, "Jakub Jasiewicz", "Nowy mieszczanin", "Wpis z 6 II 1761")
    ]),
    ("Szymon", "Wójcik", "Wuycik?", "Kraśnik", "Mieszczanin wpisany pod datą 6 II 1761 r. na liście przyjęć do prawa miejskiego (1761)", [
        w(293, 1761, "Szymon Wuycik [Wójcik?]", "Nowy mieszczanin", "Wpis z 6 II 1761")
    ]),
    ("Franciszek", "Michałek", "", "Kraśnik", "Mieszczanin wpisany pod datą 6 II 1761 r. na liście przyjęć do prawa miejskiego (1761)", [
        w(293, 1761, "Franc. Michałek", "Nowy mieszczanin", "Wpis z 6 II 1761")
    ]),
    ("Maciej", "Paruszkowicz", "", "Kraśnik", "Mieszczanin wpisany pod datą 6 II 1761 r. na liście przyjęć do prawa miejskiego (1761)", [
        w(293, 1761, "Maciey Paruszkowicz", "Nowy mieszczanin", "Wpis z 6 II 1761")
    ]),
    ("Marcin", "Kilianek", "", "Kraśnik", "Mieszczanin składający przysięgę na prawo miejskie 3 III 1762 r. (1762)", [
        w(293, 1762, "Marcin Kilianek", "Nowy mieszczanin", "Przysięga miejska 3 III 1762")
    ]),
    ("Michał", "Twardziński", "", "Kraśnik", "Mieszczanin składający przysięgę na prawo miejskie 3 III 1762 r. (1762)", [
        w(293, 1762, "Michał Twardziński", "Nowy mieszczanin", "Przysięga miejska 3 III 1762")
    ]),
    ("Michał", "Chrzanowski", "", "Kraśnik", "Mieszczanin składający przysięgę na prawo miejskie 3 III 1762 r. (1762)", [
        w(293, 1762, "Michał Chrzanowski", "Nowy mieszczanin", "Przysięga miejska 3 III 1762")
    ]),
    ("Krzysztof", "Szubczyński", "Szulczyński?", "Kraśnik", "Mieszczanin składający przysięgę na prawo miejskie 3 III 1762 r. (1762)", [
        w(293, 1762, "Krzysztof Szubczyński [Szulczyński?]", "Nowy mieszczanin", "Przysięga miejska 3 III 1762")
    ]),
    ("Grzegorz", "Szajewski", "", "Kraśnik", "Mieszczanin składający przysięgę na prawo miejskie 3 III 1762 r. (1762)", [
        w(293, 1762, "Grzegorz Szajewski", "Nowy mieszczanin", "Przysięga miejska 3 III 1762")
    ]),
    ("Stanisław", "Rzychowski", "Szychowski?", "Kraśnik", "Mieszczanin składający przysięgę na prawo miejskie 3 III 1762 r. (1762)", [
        w(293, 1762, "Stanisław Rzychowski [Szychowski?]", "Nowy mieszczanin", "Przysięga miejska 3 III 1762")
    ]),
    ("Stanisław", "Posuniak", "", "Kraśnik", "Mieszczanin składający przysięgę na prawo miejskie 3 III 1762 r. (1762)", [
        w(293, 1762, "Stanisław Posoniak [Posuniak]", "Nowy mieszczanin", "Przysięga miejska 3 III 1762")
    ]),
    ("Jan", "Wolak", "", "Kraśnik", "Mieszczanin składający przysięgę na prawo miejskie 3 III 1762 r. (1762)", [
        w(293, 1762, "Jan Wolak", "Nowy mieszczanin", "Przysięga miejska 3 III 1762")
    ]),
    ("Jacenty", "Fisier", "", "Kraśnik", "Mieszczanin wpisany 10 II 1763 r. w rejestrze przysiąg miejskich (1763)", [
        w(293, 1763, "Jacenty Fisier", "Nowy mieszczanin", "Wpis z 10 II 1763")
    ]),
    ("Grzegorz", "Olchowicz", "", "Kraśnik", "Mieszczanin wpisany 10 II 1763 r. w rejestrze przysiąg miejskich (1763)", [
        w(293, 1763, "Grzegorz Olchowicz", "Nowy mieszczanin", "Wpis z 10 II 1763")
    ]),
    ("Jan", "Potokowicz", "", "Kraśnik", "Mieszczanin wpisany do rejestru przyjęć do prawa miejskiego w 1764 r. (1764)", [
        w(294, 1764, "Jan Potokowicz", "Nowy mieszczanin", "Wpis z 1764 r.")
    ]),
    ("Maciej", "Bębenkowicz", "", "Kraśnik", "Mieszczanin wpisany do rejestru przyjęć do prawa miejskiego w 1764 r. (1764)", [
        w(294, 1764, "Maciey Bębenkowicz", "Nowy mieszczanin", "Wpis z 1764 r.")
    ]),
    ("Piotr", "Potokowicz", "", "Kraśnik", "Mieszczanin wpisany do rejestru przyjęć do prawa miejskiego w 1764 r. (1764)", [
        w(294, 1764, "Piotr Potokowicz", "Nowy mieszczanin", "Wpis z 1764 r.")
    ]),
    ("Jacenty", "Przymęk", "", "Kraśnik", "Mieszczanin wpisany do rejestru przyjęć do prawa miejskiego w 1764 r. (1764)", [
        w(294, 1764, "Jacenty Przymęk", "Nowy mieszczanin", "Wpis z 1764 r.")
    ]),
    ("Augustyn", "Macat", "", "Kraśnik", "Mieszczanin wpisany do rejestru przyjęć do prawa miejskiego w 1764 r. (1764)", [
        w(294, 1764, "Augustyn Macat", "Nowy mieszczanin", "Wpis z 1764 r.")
    ]),
    ("Antoni", "Jakubowski", "", "Kraśnik", "Mieszczanin wpisany do rejestru przyjęć do prawa miejskiego w 1764 r. (1764)", [
        w(294, 1764, "Antoni Jakubowski", "Nowy mieszczanin", "Wpis z 1764 r.")
    ]),
    ("Andrzej", "Kępa", "", "Kraśnik", "Mieszczanin wpisany do rejestru przyjęć do prawa miejskiego w 1764 r. (1764)", [
        w(294, 1764, "Andrzej Kępa", "Nowy mieszczanin", "Wpis z 1764 r.")
    ]),
    ("Tomek", "Żeberek", "Zerberek?", "Kraśnik", "Mieszczanin wpisany do rejestru przyjęć do prawa miejskiego w 1764 r. (1764)", [
        w(294, 1764, "Tomek Żeberek [Zerberek?]", "Nowy mieszczanin", "Wpis z 1764 r.")
    ]),
    ("Maciej", "Rodzonek", "", "Kraśnik", "Mieszczanin wpisany do rejestru przyjęć do prawa miejskiego w 1764 r. (1764)", [
        w(294, 1764, "Maciey Rodzonek", "Nowy mieszczanin", "Wpis z 1764 r.")
    ]),
    ("Mikołaj", "Buczak", "", "Kraśnik", "Mieszczanin wpisany do rejestru przyjęć do prawa miejskiego w 1764 r. (1764)", [
        w(294, 1764, "Mikołaj Buczak", "Nowy mieszczanin", "Wpis z 1764 r.")
    ]),
    ("Michał", "Maydobur", "Maydabor?", "Kraśnik", "Mieszczanin wpisany do rejestru przyjęć do prawa miejskiego w 1764 r. (1764)", [
        w(294, 1764, "Michał Maydobur [Maydabor?]", "Nowy mieszczanin", "Wpis z 1764 r.")
    ]),
    ("Walenty", "Łyżik", "", "Kraśnik", "Mieszczanin wpisany do rejestru przyjęć do prawa miejskiego w 1765 r. (1765)", [
        w(294, 1765, "Walenty Łyżik", "Nowy mieszczanin", "Wpis z 1765 r.")
    ]),
    ("Franciszek", "Kłopot", "", "Kraśnik", "Mieszczanin wpisany do rejestru przyjęć do prawa miejskiego w 1765 r. (1765)", [
        w(294, 1765, "Franciszek Kłopot", "Nowy mieszczanin", "Wpis z 1765 r.")
    ]),
    ("Antoni", "Krzeszowski", "", "Kraśnik", "Mieszczanin wpisany do rejestru przyjęć do prawa miejskiego w 1765 r. (1765)", [
        w(294, 1765, "Antoni Krzeszowski", "Nowy mieszczanin", "Wpis z 1765 r.")
    ]),
    ("Antoni", "Boguta", "", "Kraśnik", "Mieszczanin wpisany do rejestru przyjęć do prawa miejskiego w 1765 r. (1765)", [
        w(294, 1765, "Antoni Boguta", "Nowy mieszczanin", "Wpis z 1765 r.")
    ]),
    ("Aleksander", "Okoń", "", "Kraśnik", "Mieszczanin wpisany do rejestru przyjęć do prawa miejskiego w 1766 r. (1766)", [
        w(294, 1766, "Alexander Okoń", "Nowy mieszczanin", "Wpis z 1766 r.")
    ]),
    ("Wojciech", "Krzeszowski", "Kreszowski?", "Kraśnik", "Mieszczanin wpisany do rejestru przyjęć do prawa miejskiego w 1766 r. (1766)", [
        w(294, 1766, "Woyciech Krzeszowski", "Nowy mieszczanin", "Wpis z 1766 r.")
    ]),
    ("Sebastian", "Kilianek", "", "Kraśnik", "Mieszczanin wpisany do rejestru przyjęć do prawa miejskiego w 1766 r. (1766)", [
        w(294, 1766, "Sebestyan Kilianek", "Nowy mieszczanin", "Wpis z 1766 r.")
    ]),
    ("Łukasz", "Kilianek", "", "Kraśnik", "Mieszczanin wpisany do rejestru przyjęć do prawa miejskiego w 1766 r. (1766)", [
        w(294, 1766, "Łukasz Kilianek", "Nowy mieszczanin", "Wpis z 1766 r.")
    ]),
    ("Marcin", "Łapka", "", "Kraśnik", "Mieszczanin wpisany do rejestru przyjęć do prawa miejskiego w 1766 r. (1766)", [
        w(294, 1766, "Marcin Łapka", "Nowy mieszczanin", "Wpis z 1766 r.")
    ]),
    # Kontynuacja akt z 1749 r. (#295-#300)
    ("Kazimierz", "Młynarski", "", "Kraśnik", "Mieszczanin zawierający ugodę o złamaną nogę kobyły (8 zł dla Jana) (1749)", [
        w(295, 1749, "uczciwy Kazimierz Młynarski", "Pozwany / Strona ugody", "Ugoda z 20 II 1749")
    ]),
    ("Antoni", "Lewiński", "", "Kraśnik", "Sławetny wicecechmistrz kunsztu szewskiego protestujący przeciw Wojciechowi Stachowiczowi (1749)", [
        w(295, 1749, "Sławetny Antoni Lewiński Vice Cechmistrz Kunsztu Szewskiego", "Manifestujący", "Protest z 20 II 1749")
    ]),
    ("Wojciech", "Stachowicz", "", "Kraśnik", "Mieszczanin protestowany przez wicecechmistrza Antoniego Lewińskiego o zadanie mszy świętej (1749)", [
        w(295, 1749, "uczciwy Wojciech Stachowicz", "Protestowany", "Protest z 20 II 1749")
    ]),
    ("Paweł", "Biegaj", "Bielski?, Biegay", "Kraśnik", "Mieszczanin skazany na 8 grzywien i tydzień więzienia za pomówienie Pilaszkiewicza i Tokarza o wzięcie pieniędzy od Żydów (1749)", [
        w(295, 1749, "uczciwy Paweł Bielski [Biegaj?]", "Pozwany", "Sprawa z 21 II 1749"),
        w(299, 1749, "uczciwy Paweł Biegay", "Pozwany", "Wyrok 8 grzywien i tydzień więzienia"),
        w(300, 1749, "uczciwy Paweł Biegaj", "Powód", "Dylacja z 14 III 1749")
    ]),
    ("Bartosz", "Rejkowski", "Readkowski?", "Kraśnik", "Powołany jako informator w sprawie o pomówienie Pilaszkiewicza i Tokarczyka (1749)", [
        w(295, 1749, "Bartosz Rejkowski [Readkowski?]", "Powołany", "Sprawa z 21 II 1749")
    ]),
    ("Józef", "Tokarczyk", "", "Kraśnik", "Powołany w sprawie o pomówienie Pilaszkiewicza i Tokarczyka (1749)", [
        w(295, 1749, "Józef Tokarczyk", "Powołany", "Sprawa z 21 II 1749")
    ]),
    ("Dawid", "Pekowicz", "Pesachowicz?", "Kraśnik (kahał)", "Obywatel kraśnicki protestujący przeciw Moszkowi Abraamowiczowi o zepsucie waru miodu w browarze Taśmienickiego (1749)", [
        w(295, 1749, "Niewierny Dawid Pekowicz [Pesachowicz?] obywatel kraśnicki", "Protestujący", "Protest z 27 II 1749"),
        w(296, 1749, "Dawid Pekowicz", "Protestujący", "Dokończenie protestu")
    ]),
    ("Moszek", "Abraamowicz", "", "Kraśnik (kahał)", "Starozakonny protestowany przez Dawida Pekowicza o zrzucenie sita z kotła i zepsucie miodu (1749)", [
        w(296, 1749, "Niewierny Moszek Abraamowicz", "Protestowany", "Protest z 27 II 1749")
    ]),
    ("Jakub", "Taśmienicki", "", "Kraśnik", "Właściciel browaru, w którym Dawid Pekowicz warzył miód (1749)", [
        w(296, 1749, "Jakub Taśmienicki", "Właściciel browaru", "Protest Pekowicza")
    ]),
    ("Maciej", "Żądał", "Żądał?", "Kraśnik", "Mieszczanin otrzymujący roczną i 6-niedzielną libertację na budowanie domu (1749)", [
        w(296, 1749, "uczciwy Maciey [Żądał?]", "Libertowany", "Libertacja z 27 II 1749")
    ]),
    ("Antoni", "Latosowicz", "Łatoszowicz?", "Kraśnik", "Mieszczanin skarżący Wawrzyńca Posuniaka o przekąszenie palca oraz pozwany przez Wigdora Leybowicza o 6 zł za mięso (1749)", [
        w(296, 1749, "uczciwy Antoni Latosowicz", "Poszkodowany", "Skarga z 27 II 1749"),
        w(297, 1749, "uczciwy Antoni Latosowicz", "Pozwany", "Sprawa o dług za mięso"),
        w(298, 1749, "Antoni Latosowicz", "Pozwany", "Nakaz przysięgi w synagodze")
    ]),
    ("Wawrzyniec", "Posuniak", "", "Kraśnik", "Oskarżony przez Antoniego Latosowicza o przekąszenie palca prawej ręki (1749)", [
        w(296, 1749, "Wawrzyniec Posoniak [Posuniak]", "Oskarżony", "Skarga z 27 II 1749")
    ]),
    ("Wigdor", "Leybowicz", "", "Kraśnik (kahał)", "Starozakonny pozywający Łukasza Krzeszowskiego o rabunek w Modliborzycach oraz Antoniego Latosowicza o 6 zł za mięso (1749)", [
        w(296, 1749, "Niewierny Wigdor Leybowicz", "Powód", "Sprawa z 28 II 1749"),
        w(297, 1749, "Niewierny Wigdor Leybowicz", "Powód", "Ugoda z Krzeszowskim i sprawa o mięso"),
        w(298, 1749, "Wigdor Leybowicz", "Powód", "Przysięga w synagodze")
    ]),
    ("Paweł", "Kamiński", "", "Modliborzyce", "IMć Pan obecny we dworze w Modliborzycach podczas zatargu u pani Karwoskiej (1749)", [
        w(297, 1749, "IMć Pan Kamiński", "Wspomniany", "Sprawa Leybowicza z Krzeszowskim")
    ]),
    ("Izrael", "Leybusiowicz", "", "Kraśnik (kahał)", "Starozakonny pozywający Grzegorza Jardzika o zastawiony pas spalony w pożarze i kosę (1749)", [
        w(297, 1749, "Niewierny Izrael Leybusiowicz", "Powód", "Dekret z 28 II 1749")
    ]),
    ("Grzegorz", "Jardzik", "", "Kraśnik", "Mieszczanin pozwany przez Izraela Leybusiowicza o 3 zł 15 gr na zastaw pasa i 4 szóstaki za kosę (1749)", [
        w(297, 1749, "uczciwy Grzegorz Jardzyk [Jardzik]", "Pozwany", "Dekret z 28 II 1749")
    ]),
    ("Katarzyna", "Grzęczyna", "Grzenczyna?", "Kraśnik", "Mieszczka zawierająca kompromis majątkowy z pasierbem Grzegorzem na 15 tynfów (1749)", [
        w(298, 1749, "uczciwa Katarzyna Grzęczyna [Grzenczyna?]", "Strona kompromisu", "Kompromis z 5 III 1749")
    ]),
    ("Grzegorz", "Szynek", "Szynek?", "Kraśnik", "Pasierb Katarzyny Grzęczyny apelujący do sądu najwyższego w sprawie 15 tynfów (1749)", [
        w(298, 1749, "Grzegorz [Szynek?] pasierb", "Pasierb / Apelujący", "Kompromis z 5 III 1749")
    ]),
    ("Jakub", "Bietecki", "Bielecki?", "Kraśnik", "Mieszczanin pozwany przez Antoniego Tokarczyka o dług 22 zł i 3 zł za pasanie bydła (1749)", [
        w(298, 1749, "uczciwy Jakub Bielecki [Bietecki?]", "Pozwany", "Dylacja z 5 III 1749"),
        w(299, 1749, "uczciwy Jakub Bielecki [Bietecki?]", "Pozwany", "Dekret 3 zł")
    ]),
    ("Pawłowa", "Tokarczykowa", "", "Kraśnik", "Powołana jako świadek w sprawie Antoniego Tokarczyka przeciw Jakubowi Bieteckiemu (1749)", [
        w(298, 1749, "Pawłowa Tokarczykowa", "Powołana", "Dylacja z 5 III 1749")
    ]),
    ("Łukasz", "Pasierb", "", "Kraśnik", "Powołany jako świadek w sprawie Antoniego Tokarczyka przeciw Jakubowi Bieteckiemu (1749)", [
        w(298, 1749, "Łukasz Pasierb", "Powołany", "Dylacja z 5 III 1749")
    ]),
    ("Maciej", "Łysak", "Łyssak?", "Kraśnik", "Mąż Marianny Łysakowej zobowiązujący się dopłacić 29 zł Adamowi Tokarzowi za ćwierć pola (1749)", [
        w(298, 1749, "Maciey Łyssak (+)", "Dłużnik", "Skrypt z 5 III 1749")
    ]),
    ("Marianna", "Łysakowa", "Łyssakowa?", "Kraśnik", "Żona Macieja Łysaka współpodpisująca krzyżykiem skrypt na 29 zł dla Adama Tokarza (1749)", [
        w(298, 1749, "Marianna [Łyssakowa] (+)", "Dłużniczka", "Skrypt z 5 III 1749")
    ]),
    ("Adam", "Tokarz", "", "Kraśnik", "Mieszczanin odbierający dopłatę 29 zł za ćwierć pola od małżonków Łysaków (1749)", [
        w(298, 1749, "uczciwy Adam Tokarz", "Wierzyciel", "Skrypt z 5 III 1749")
    ]),
    ("Jan", "Klimek", "", "Kraśnik", "Parobek Józefa Gąski zeznający jako naoczny świadek w sprawie podpalenia u Jana Ćwieka (1749)", [
        w(299, 1749, "Jan Klimek parobek Józefa Gąski", "Świadek", "Zeznanie z 8 III 1749"),
        w(300, 1749, "Jan Klimek parobek Józefa Gąski", "Świadek", "Zeznanie o ogniu pod parciantką")
    ]),
    ("Józef", "Gąska", "", "Kraśnik", "Gospodarz parobka Jana Klimka zeznającego w śledztwie pożarowym (1749)", [
        w(299, 1749, "uczciwy Józef Gąska", "Gospodarz", "Zeznanie Jana Klimka"),
        w(300, 1749, "uczciwy Józef Gąska", "Gospodarz", "Zeznanie z 10 III 1749")
    ]),
    ("Katarzyna", "Ćwiekówna", "", "Kraśnik", "Córka Jana Ćwieka widziana z ogniem pod parciantką tuż przed wybuchem pożaru (1749)", [
        w(299, 1749, "Katarzyna [Ćwiekówna]", "Podejrzana o podpalenie", "Zeznanie Jana Klimka"),
        w(300, 1749, "Katarzyna córka Jana Ćwieka", "Podejrzana o podpalenie", "Śledztwo z 10 III 1749")
    ]),
    ("Jan", "Ćwiek", "", "Kraśnik", "Ojciec Katarzyny Ćwiekówny, w którego zabudowaniach wybuchł pożar (1749)", [
        w(300, 1749, "Jan Ćwiek", "Poszkodowany / Ojciec", "Śledztwo pożarowe z 10 III 1749")
    ]),
    ("Jakub", "Maziarczyk", "", "Kraśnik", "Mieszczanin zeznający w śledztwie pożarowym o pogróżkach Ćwiekowej (1749)", [
        w(300, 1749, "uczciwy Jakub Maziarczyk", "Świadek", "Zeznanie z 10 III 1749")
    ]),
]

for imie, nazwisko, wariant, miejsce, funkcja, wyst in entries:
    merge_or_add(imie, nazwisko, wariant, miejsce, funkcja, wyst)

with open("gen_data_j24_part12.json", "w", encoding="utf-8") as f:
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

print(f"Zapisano gen_data_j24_part12.json ({len(gen_data)} profili) i CSV.")
