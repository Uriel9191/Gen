import csv
import json

with open("gen_data_j24_part6.json", "r", encoding="utf-8") as f:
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
    ("Grzegorz", "Pilaszkiewicz", "Relaszkiewicz?", "Kraśnik", "Burmistrz i ojciec manifestujący przeciw synom Tomaszowi i Wawrzyńcowi (1759)", [
        w(151, 1759, "Grzegorz Pilaszkiewicz", "Manifestujący / Ojciec", "Najście synów na domostwo")
    ]),
    ("Tomasz", "Pilaszkiewicz", "", "Kraśnik", "Syn Grzegorza Pilaszkiewicza w sporze rodzinnym (1759)", [
        w(151, 1759, "Tomasz Pilaszkiewicz", "Pozwany / Syn", "Manifestacja ojca Grzegorza")
    ]),
    ("Wawrzyniec", "Pilaszkiewicz", "", "Kraśnik", "Syn Grzegorza Pilaszkiewicza w sporze rodzinnym (1759)", [
        w(151, 1759, "Wawrzyniec Pilaszkiewicz", "Pozwany / Syn", "Manifestacja ojca Grzegorza")
    ]),
    ("Łukasz", "Pełka", "Petka?", "Kraśnik", "Brat rodzony Wojciecha Pełki w sporze z Mikołajem Nowakiem i Wojciechem Ćwiekiem (1759)", [
        w(151, 1759, "Honestus Lucas Pełka", "Powód", "Interrogatoria przeciw Nowakowi i Ćwiekowi"),
        w(152, 1759, "Łukasz Pełka", "Pozwany", "Sprawa Nowaka i Ćwieka"),
        w(153, 1759, "Lucas Pełka", "Pozwany", "Zeznania Kawki i Tokarczyka"),
        w(157, 1759, "Łukasz Pełka", "Oskarżony", "Manifestacja Nowaka"),
        w(164, 1759, "uciwy Łukasz Pełka", "Manifestujący / Poszkodowany", "Obdukcja ran za uchem"),
        w(165, 1759, "Łukasz Pełka", "Poszkodowany", "Dokończenie obdukcji")
    ]),
    ("Wojciech", "Pełka", "Petka?", "Kraśnik", "Brat rodzony Łukasza Pełki w sporze z Mikołajem Nowakiem i Wojciechem Ćwiekiem (1759)", [
        w(151, 1759, "Adalbertus Pełka", "Powód", "Interrogatoria przeciw Nowakowi i Ćwiekowi"),
        w(152, 1759, "Woyciech Pełka", "Pozwany", "Dylacja sprawy"),
        w(153, 1759, "Woyciech Pełka", "Uczestnik zajścia", "Zeznanie Tokarczyka"),
        w(157, 1759, "Woyciech Pełka", "Oskarżony", "Manifestacja Nowaka"),
        w(164, 1759, "Woyciech Pełka [Petka?]", "Wspomniany", "Zajście z Ćwiekiem")
    ]),
    ("Mikołaj", "Nowak", "", "Kraśnik", "Mieszczanin w sporach z braćmi Pełkami, Antonim Pankiem oraz świadek (1756–1760)", [
        w(151, 1759, "Honestus Nicolaus Nowak", "Pozwany", "Interrogatoria braci Pełków"),
        w(152, 1759, "Mikołay Nowak", "Powód", "Sprawa przeciw Pełkom"),
        w(153, 1759, "Nicolaus Nowak", "Powód", "Zeznania Kawki i Tokarczyka"),
        w(155, 1759, "uciwy Mikołay Nowak P. K.", "Powód", "Kondemnata na Antoniego Panka (7 grzywien)"),
        w(157, 1759, "uciwy Mikołaj Nowak P. K.", "Manifestujący", "Manifestacja pobicia przez Pełków"),
        w(160, 1756, "Testis Honestus Nicolaus Nowak", "Świadek", "Inkwizycja Ćwieka vs Bielicki"),
        w(164, 1759, "uciwy Mikołay Nowak", "Oskarżony", "Manifestacja Łukasza Pełki"),
        w(165, 1759, "Mikołay Nowak", "Oskarżony", "Obdukcja Łukasza Pełki"),
        w(168, 1760, "Testis Honestus Nicolaus Nowak Civ. Cras.", "Świadek", "Sprawa Jana Tokarza (20 złp)")
    ]),
    ("Wojciech", "Ćwiek", "", "Kraśnik", "Mieszczanin w sporze z braćmi Pełkami i Jakubem Bielickim (1756–1759)", [
        w(151, 1759, "Adalbertus Ćwiek", "Pozwany", "Interrogatoria braci Pełków"),
        w(152, 1759, "Woyciech Ćwiek", "Powód", "Sprawa przeciw Pełkom"),
        w(153, 1759, "Adalbertus Ćwiek", "Powód", "Zeznanie Tokarczyka"),
        w(160, 1756, "Adalbertus Ćwiek", "Powód", "Inkwizycja przeciw Jakubowi Bielickiemu"),
        w(163, 1759, "Woyciech Ćwik (+)", "Syn / Współzbywca", "Donacja matki Zofii Ćwikowej"),
        w(164, 1759, "Ćwiek", "Wspomniany", "Zajście z Wojciechem Pełką")
    ]),
    ("Aleksander", "Pająkowski", "Puławski?, Bajalski?", "Kraśnik", "Uczciwy obywatel kraśnicki zeznający jako świadek w sprawie Pełków z Nowakiem (1759)", [
        w(151, 1759, "Testis Honestus Alexander Pająkowski [lub Puławski / Bajalski?] Civis Cras.", "Świadek", "Bójka w gospodzie u żydówki"),
        w(152, 1759, "Aleksander Pająkowski [Puławski?]", "Świadek", "Dokończenie zeznania")
    ]),
    ("Majer Ilia", "Lewkowicz", "Elia", "Kraśnik (kahał)", "Starozakonny obywatel kraśnicki pozywający Matyasza Sykę o wybicie okna i naczyń (1759)", [
        w(152, 1759, "Starozakonny Majer Ilia [Elia?] Lewkowicz obyw. krasnic.", "Powód", "Szkody w oknie i naczyniach"),
        w(153, 1759, "Majer Lewkowicz", "Powód", "Dylacja do środy")
    ]),
    ("Matyasz", "Syka", "Łyka?", "Kraśnik", "Mieszczanin pozwany przez Majera Lewkowicza o wybicie okna i naczyń (1759)", [
        w(152, 1759, "Matyasz Syka [lub Łyka?] miesz. krasnic.", "Pozwany", "Sprawa o szkodę"),
        w(153, 1759, "Matyasz Syka [Łyka?]", "Pozwany", "Dylacja do środy")
    ]),
    ("Mikołaj", "Kawka", "", "Kraśnik", "Uczciwy obywatel kraśnicki zeznający w sprawie Nowaka i Ćwieka przeciw Pełkom (1759)", [
        w(153, 1759, "Testis Honestus Nicolaus Kawka Civis Crasn.", "Świadek", "Kradzież w gospodzie")
    ]),
    ("Antoni", "Tokarczyk", "", "Kraśnik", "Uczciwy świadek w sprawie Nowaka przeciw Łukaszowi Pełce (1759)", [
        w(153, 1759, "Testis 2dus Honestus Antoni Tokarczyk", "Świadek", "Bójka w gospodzie")
    ]),
    ("Jędrzej", "Anclarek", "Anczarek?, Janówek?", "Kraśnik", "Mieszczanin manifestujący przeciw Matyaszowi Kuśnierczykowi o grunty po Jardzikowej (1759)", [
        w(154, 1759, "uciwy Jędrzey Anclarek [lub Anczarek? / Janówek?]", "Manifestujący / Powód", "Spór o siew i sukcesję"),
        w(155, 1759, "Jędrzey Janówek [Anclarek?]", "Powód", "Dylacja do środy")
    ]),
    ("Matyasz", "Kuśnierczyk", "Kuśmierczyk?", "Kraśnik", "Pozwany przez Jędrzeja Anclarka o zabranianie siewu i sukcesję po Jardzikowej (1759)", [
        w(154, 1759, "uciwy Matyasz Kuśnierczyk [lub Kuśmierczyk?]", "Oskarżony / Pozwany", "Manifestacja z 30 IV 1759"),
        w(155, 1759, "Matyasz Kuśnierczyk", "Pozwany", "Dylacja do środy")
    ]),
    ("Zofia", "Jardakowa", "Jardzikowa?", "Kraśnik", "Wdowa pozwana wraz z Matyaszem Kuśnierczykiem o sukcesję po Drelichowskiej (1759)", [
        w(154, 1759, "uciwa Zofija Jardakowa [Jardzikowa?] wdowa", "Pozwana", "Sprawa sukcesyjna"),
        w(155, 1759, "Zofija Jardakowa [Jardzikowa?]", "Pozwana", "Dylacja do środy")
    ]),
    ("Antoni", "Panek", "Pączek?", "Kraśnik (przedmieście)", "Skazany kondemnatą za niestawiennictwo na pozew Mikołaja Nowaka (1759)", [
        w(155, 1759, "uciwy Antoni Panek P. K.", "Pozwany (kondemnata)", "7 grzywien stronie i 7 sądowi")
    ]),
    ("Adam", "Zadka", "Zadet?, Mar...?", "Kraśnik", "Ławnik kraśnicki przy kondemnacie oraz powód przeciw Jardakowi, Kiliankowi, Tokarzowi i Morelowi (1758–1760)", [
        w(155, 1759, "Sławetny Adam Zadet [Zadka?] Ławnik", "Ławnik", "Kondemnata na Antoniego Panka"),
        w(167, 1760, "Famatus Adamus Zadet Scab. Cras.", "Powód", "Interrogatoria przeciw Jardakowi, Kiliankowi i Tokarzowi"),
        w(175, 1758, "Famatus Adamus Zadet Scabini Cras.", "Powód / Ławnik", "Interrogatoria przeciw Marcinowi Morelowi")
    ]),
    ("Józef", "Jardzik", "Jardak?", "Kraśnik", "Obecny przy kondemnacie na Antoniego Panka (1759)", [
        w(155, 1759, "uciwy Jozef Jardzik [Jardak?] P. K.", "Obecny", "Kondemnata z 30 IV 1759")
    ]),
    ("Sebastyan", "Zdybł", "Zdyb?, Zdybeł?", "Kraśnik", "Nabywca wołu od poddanego Jakuba Wyrzyckiego zakładający areszt u Matuszkiewicza (1759)", [
        w(156, 1759, "uciwy Sebastyan Zdyb", "Aresztujący", "Kupno wołu i areszt pieniędzy")
    ]),
    ("Grzegorz", "Wolak", "", "Kraśnik", "Współnabywca wołu z Sebastyanem Zdybem zakładający areszt u Matuszkiewicza (1759)", [
        w(156, 1759, "uciwy Grzegorz Wolak", "Aresztujący", "Kupno wołu i areszt pieniędzy")
    ]),
    ("Jakub", "Wyrzycki", "Wierzbicki?", "Kraśnik (okolice)", "Pan poddanego sprzedającego wołu Zdybowi i Wolakowi (1759)", [
        w(156, 1759, "J. W. Pan Jakub Wyrzycki [lub Wierzbicki?]", "Pan gruntowy", "Sprawa aresztu pieniędzy za wołu")
    ]),
    ("Michał", "Matuszkiewicz", "", "Kraśnik", "Przechowawca aresztowanych pieniędzy za wołu (1759)", [
        w(156, 1759, "uciwy Michał Matuszkiewicz P. K.", "Depozytariusz", "Areszt Zdyba i Wolaka")
    ]),
    ("Sebastyan", "Szwed", "Suchanski?", "Urzędów [Wierzbica?]", "Pracowity ze wsi Urzędowa okazujący krwawe rany na twarzy i nosie po pobiciu przez Zarzyckiego (1759)", [
        w(156, 1759, "Pracowity Sebestyan Szwed [lub Suchanski?] ze wsi Urzędowa", "Poszkodowany", "Obdukcja ran z 2 V 1759"),
        w(157, 1759, "Sebestyan Szwed", "Poszkodowany", "Oskarżenie Matyasza Zarzyckiego")
    ]),
    ("Matyasz", "Zarzycki", "Łazarczyk?", "Kraśnik", "Uczciwy oskarżony o pobicie Sebestyana Szweda (1759)", [
        w(157, 1759, "uciwy Matyasz Zarzycki [lub Łazarczyk?] P. K.", "Oskarżony", "Obdukcja Sebestyana Szweda")
    ]),
    ("Jan", "Lubartowski", "", "Kraśnik", "Mieszczanin w sprawie przed Starostą (1756)", [
        w(158, 1756, "Jan Lubartowski", "Strona sprawy", "Zeznanie z fol. 76r")
    ]),
    ("Jan", "Piestawski", "Pielawski?, Postawski?", "Kraśnik", "Świadek w sprawie Jana Lubartowskiego (1756)", [
        w(158, 1756, "Jan Piestawski", "Świadek", "Zeznanie w gospodzie")
    ]),
    ("Marcin", "Morel", "", "Kraśnik", "Sławetny w sporach z Walentym Rachoniem, w sprawie testamentu Sobeckiej oraz pozwany przez Adama Zadeta (1756–1760)", [
        w(158, 1756, "Famatus Martinus Morel", "Powód", "Inkwizycja przeciw Walentemu Rachoniowi"),
        w(173, 1760, "Sławet. Marcin Morel", "Pozwany", "Sprawa niwki Sobeckiej"),
        w(174, 1760, "Marcin Morel", "Pozwany", "Zastaw 40 złp na niwce Sobeckiej"),
        w(175, 1758, "Famatus Martinus Morel Scab.", "Ławnik / Pozwany", "Interrogatoria Adama Zadeta")
    ]),
    ("Walenty", "Rachoń", "", "Kraśnik", "Pozwany przez Marcina Morela o zabranie wołu (1756)", [
        w(158, 1756, "Valentinus Rachoń", "Pozwany", "Inkwizycja z 17 XII 1756")
    ]),
    ("Antoni", "Kowalski", "", "Kraśnik", "Świadek w inkwizycji Marcina Morela przeciw Walentemu Rachoniowi (1756)", [
        w(158, 1756, "Testis 1mus Antonius Kowalski", "Świadek", "Rozmowa o zabranym wole")
    ]),
    ("Kazimierz", "Młynarski", "", "Kraśnik", "Cechmistrz szewski napadnięty przez Posuniaków, świadek Łosia i opiekun z testamentu Sobeckiej (1756–1760)", [
        w(158, 1756, "Famatus Casimirus Młynarski", "Powód", "Inkwizycja przeciw Adamowi Posuniakowi"),
        w(159, 1756, "cechmistrz Kazimierz Młynarski", "Powód", "Znieważenie w gospodzie"),
        w(160, 1757, "1mus Testis Casimirus Młynarski", "Świadek", "Inkwizycja Antoniego Łosia"),
        w(161, 1756, "cechmistrz Kazimierz Młynarski", "Napadnięty", "Bójka i rozdarcie futra Posuniaka"),
        w(173, 1760, "Kazimierz Młynarski kunsztu szewskiego Cechmistrz", "Cechmistrz / Opiekun", "Testament Łucji Sobeckiej")
    ]),
    ("Adam", "Posuniak", "", "Kraśnik", "Pozwany przez Kazimierza Młynarskiego za znieważenie i bójkę w gospodzie oraz świadek Nowackiego (1756–1760)", [
        w(158, 1756, "Honestus Adamus Posuniak", "Pozwany", "Inkwizycja Młynarskiego z 9 VI 1756"),
        w(159, 1756, "Adam Posuniak", "Pozwany", "Zeznanie Wojciecha Stacha"),
        w(161, 1756, "Adam Posuniak", "Napastnik", "Bójka z Młynarskim"),
        w(169, 1760, "Testis Honestus Adamus Posuniak", "Świadek", "Inkwizycja Szymona Nowackiego")
    ]),
    ("Antoni", "Grymuza", "", "Kraśnik", "Sławetny świadek w inkwizycji Kazimierza Młynarskiego przeciw Adamowi Posuniakowi (1756)", [
        w(159, 1756, "1mus Testis Famatus Antoni Grimura [Grymuza]", "Świadek", "Inkwizycja z 9 VI 1756")
    ]),
    ("Wojciech", "Stach", "Stacho?", "Kraśnik", "Uczciwy świadek szczegółowo opisujący bójkę Posuniaków z Kazimierzem Młynarskim (1756)", [
        w(159, 1756, "2dus Testis Honestus Adalbertus Stach [lub Stacho?]", "Świadek", "Zajście w gospodzie")
    ]),
    ("Walenty", "Łafranowski", "Łafranski?", "Kraśnik", "Obecny w gospodzie podczas zajścia Adama Posuniaka z Kazimierzem Młynarskim (1756)", [
        w(159, 1756, "Walenty Łafranski", "Świadek zajścia", "Wzmianka w zeznaniu Stacha")
    ]),
    ("Wawrzyniec", "Posuniak", "", "Kraśnik", "Uczestnik bójki z cechmistrzem Kazimierzem Młynarskim, któremu rozdarto futro (1756)", [
        w(159, 1756, "Wawrzyniec Posuniak", "Uczestnik bójki", "Poszukiwanie Dudka w gospodzie"),
        w(161, 1756, "Wawrzyniec Posuniak", "Napastnik", "Rozdarcie futra przez Młynarskiego")
    ]),
    ("Antoni", "Dudek", "Dudko?", "Kraśnik", "Wspomniany w zajściu Posuniaków z cechmistrzem Młynarskim (1756)", [
        w(159, 1756, "Antoni Dudek", "Wspomniany", "Zeznanie Wojciecha Stacha")
    ]),
    ("Jakub", "Bielicki", "", "Kraśnik", "Pozwany przez Wojciecha Ćwieka w sprawie kłótni i bójki w młynie (1756)", [
        w(160, 1756, "Honestus Jacobus Bielicki", "Pozwany", "Inkwizycja z 10 XII 1756")
    ]),
    ("Wojciech", "Burek", "Kurek?", "Kraśnik", "Rozjemca z żoną podczas bójki Ćwieka z Bielickim przed młynem (1756)", [
        w(160, 1756, "Woyciech Burek [lub Kurek?]", "Rozjemca", "Zeznanie Mikołaja Nowaka")
    ]),
    ("Antoni", "Łoś", "", "Kraśnik", "Powód w inkwizycji przeciw Wojciechowi Potokowiczowi (1757)", [
        w(160, 1757, "Antonius Łoś", "Powód", "Inkwizycja z 1 VII 1757 (20 złp)")
    ]),
    ("Wojciech", "Potokowicz", "Potokowicki?", "Kraśnik", "Pozwany przez Antoniego Łosia, świadek tenutariusza Zakrzewskiego i opiekun z testamentu Sobeckiej (1757–1760)", [
        w(160, 1757, "Famatus Adalbertus Potokowicz", "Pozwany", "Inkwizycja z 1 VII 1757"),
        w(170, 1760, "Testis Famatus Adalbertus Potokowicz", "Świadek", "Interrogatoria Walentego Zakrzewskiego"),
        w(173, 1760, "Woyciech Potokowicz", "Opiekun", "Testament Łucji Sobeckiej")
    ]),
    ("Michał", "Posuniak", "", "Kraśnik", "Uczestnik bójki z Kazimierzem Młynarskim oraz powód przeciw Szymonowi Nowackiemu (1756–1760)", [
        w(161, 1756, "Michał Posuniak", "Napastnik", "Chwytanie Młynarskiego za czuprynę"),
        w(168, 1760, "Honestus Michael Posuniak Civis Cras.", "Powód", "Interrogatoria przeciw Szymonowi Nowackiemu"),
        w(169, 1760, "Honestus Michael Posuniak", "Pozwany", "Interrogatoria Nowackiego")
    ]),
    ("Bartłomiej", "Łatka", "Łatko?", "Kraśnik", "Mieszczanin darujący z żoną Marianną plac przy okopie za 60 złp (1759)", [
        w(162, 1759, "uciwy Bartłomiey Łatka [Łatko?] (+)", "Darczyńca", "Donacja placu na 60 złp")
    ]),
    ("Marianna", "Łatka", "Łacina?, Łatkowa?", "Kraśnik", "Żona Bartłomieja Łatki współdarująca plac przy okopie za 60 złp (1759)", [
        w(162, 1759, "Maryna Łacina [Łatkowa?] (+)", "Współdarczyńczyni", "Donacja placu na 60 złp")
    ]),
    ("Haim", "Jakubowicz", "", "Kraśnik (kahał)", "Kupiec starozakonny, przy którego okopie leżał plac darowany przez Łatków (1759)", [
        w(162, 1759, "kupiec starozakonny Haym Jakubowicz", "Sąsiad graniczny", "Donacja Bartłomieja Łatki")
    ]),
    ("Zofia", "Ćwikowa", "", "Kraśnik", "Wdowa darująca i sprzedająca niwkę za 100 złp Marcinowi Jajczykowi (1759)", [
        w(162, 1759, "uciwa Zofiya wdowa Ćwikowa (+)", "Darczyńczyni / Matka", "Donacja dla Marcina Jajczyka"),
        w(163, 1759, "uciwa Zofiya Ćwikowa wdowa", "Sprzedająca", "Intromisja za 100 złp")
    ]),
    ("Marcin", "Jajczyk", "", "Kraśnik", "Nabywca niwki od wdowy Zofii Ćwikowej i jej dzieci za 100 złp (1759)", [
        w(162, 1759, "uciwy Marcin Jayczyk", "Obdarowany", "Donacja Zofii Ćwikowej"),
        w(163, 1759, "uciwy Marcin Jayczyk P. K.", "Kupujący", "Intromisja w niwkę za 100 złp")
    ]),
    ("Matyasz", "Ćwik", "", "Kraśnik", "Syn Zofii Ćwikowej potwierdzający sprzedaż niwki Marcinowi Jajczykowi (1759)", [
        w(163, 1759, "Matyasz Ćwik (+)", "Syn / Współzbywca", "Donacja Zofii Ćwikowej")
    ]),
    ("Krzysztof", "Ćwik", "", "Kraśnik", "Syn Zofii Ćwikowej potwierdzający sprzedaż niwki Marcinowi Jajczykowi (1759)", [
        w(163, 1759, "Krzysztof Ćwik", "Syn / Współzbywca", "Donacja Zofii Ćwikowej")
    ]),
    ("Marianna", "Ćwikowa", "", "Kraśnik", "Członkini rodziny Ćwików podpisująca sprzedaż niwki Marcinowi Jajczykowi (1759)", [
        w(163, 1759, "Marianna Ćwikowa", "Współzbywczyni", "Donacja Zofii Ćwikowej")
    ]),
    ("Katarzyna", "Ćwikówna", "", "Kraśnik", "Córka Zofii Ćwikowej podpisująca sprzedaż niwki Marcinowi Jajczykowi (1759)", [
        w(163, 1759, "Katarzyna Ćwikówna", "Córka / Współzbywczyni", "Donacja Zofii Ćwikowej")
    ]),
    ("Stanisław", "Wolak", "", "Kraśnik", "Sąsiad graniczny niwki nabytej przez Marcina Jajczyka (1759)", [
        w(163, 1759, "uciwy Stanisław Wolak", "Sąsiad graniczny", "Intromisja Jajczyka")
    ]),
    ("Antoni", "Potokowicz", "", "Kraśnik", "Sławetny sąsiad graniczny niwki nabytej przez Marcina Jajczyka (1759)", [
        w(163, 1759, "sławetny Antoni Potokowicz", "Sąsiad graniczny", "Intromisja Jajczyka")
    ]),
    ("Łukasz", "Krzeszowski", "", "Kraśnik", "Burmistrz kraśnicki obecny przy intromisji Jajczyka oraz pozwany przez Wojciecha Busia (1758–1759)", [
        w(163, 1759, "Łukasz Krzeszowski Burm.", "Burmistrz", "Intromisja Marcina Jajczyka"),
        w(175, 1758, "Sławet. Łukasz Krzeszowski", "Pozwany", "Manifestacja Wojciecha Busia")
    ]),
    ("Jan", "Szubartowski", "", "Kraśnik", "Ławnik obecny przy intromisji Jajczyka, świadek ks. Wirnera i opiekun z testamentu Sobeckiej (1759–1760)", [
        w(163, 1759, "Jan Szubartowski Ław. Kras.", "Ławnik", "Intromisja Marcina Jajczyka"),
        w(167, 1760, "Testis Famatus Joannes Szubartowski Scab. Cras.", "Ławnik / Świadek", "Sprawa długu Jana Tokarza (20 złp)"),
        w(173, 1760, "Jan Szubartowski", "Opiekun", "Testament Łucji Sobeckiej")
    ]),
    ("Antoni", "Pilaszkiewicz", "", "Kraśnik", "Ławnik obecny przy intromisji Marcina Jajczyka (1759)", [
        w(163, 1759, "Antoni Pilaszkiewicz Ław. Kras.", "Ławnik", "Intromisja Marcina Jajczyka")
    ]),
    ("Andrzej", "Nowicki", "", "Kraśnik", "Mieszczanin w sekwestrze odbierający z urzędu swój żółty pas (1759)", [
        w(163, 1759, "Andrzey Nowicki (+)", "Odbierający depozyt", "Zwrot pasa żółtego z sekwestru")
    ]),
    ("Józef", "Koza", "", "Kraśnik", "Mieszczanin zakładający areszt na sznur Sebestyana Piątkowskiego (1759)", [
        w(164, 1759, "uciwy Jozef Koza", "Aresztujący", "Areszt sznura na stawisku"),
        w(165, 1759, "uciwy Jozef Koza P. K.", "Pozwany", "Manifestacja Sebestyana Piątkowskiego")
    ]),
    ("Sebastyan", "Piątkowski", "", "Kraśnik (stawisko)", "Dorobnik posiadający od 15 lat sznur na stawisku i opłacający czynsz do skarbu (1759)", [
        w(164, 1759, "uciwy Sebestyan Piątkowski", "Aresztowany", "Areszt Józefa Kozy"),
        w(165, 1759, "uciwy Sebestyan Piątkowski P. K.", "Manifestujący", "Posiadanie sznura od 15 lat")
    ]),
    ("Łukasz", "Mazur", "", "Kraśnik", "Gospodarz, u którego Łukasz Pełka został pobity i znieważony przez Mikołaja Nowaka (1759)", [
        w(164, 1759, "Łukasz Mazur", "Gospodarz", "Manifestacja Łukasza Pełki")
    ]),
    ("Stefan", "Biegaj", "Biegayczyk?", "Kraśnik (okolice)", "Pracowity oskarżony wraz z Szymonem Frankiem o pobicie Andrzeja Bratkowskiego (1760)", [
        w(166, 1760, "Stefan Biegay", "Oskarżony", "Zeznania Bugalskiego i Nowaczka"),
        w(171, 1760, "Stefanus Biegayczyk / Stefan Biegay", "Pozwany", "Interrogatoria Andrzeja Bratkowskiego")
    ]),
    ("Szymon", "Franek", "Franko?", "Kraśnik (okolice)", "Pracowity oskarżony o pobicie Andrzeja Bratkowskiego i powalenie Antoniego Bugalskiego (1760)", [
        w(166, 1760, "Szymon Franek", "Oskarżony", "Zeznania Bugalskiego i Nowaczka"),
        w(171, 1760, "Symon Franek / Szymon Franko", "Pozwany", "Interrogatoria Bratkowskiego")
    ]),
    ("Andrzej", "Bratkowski", "", "Kraśnik", "Sławetny obywatel kraśnicki pobity przez Stefana Biegaja, Szymona Franka i Andrzeja Flisaka (1760)", [
        w(166, 1760, "Andrzey Bratkowski", "Poszkodowany", "Bitwa z udziałem chłopów ze Stróży i Rzeczycy"),
        w(171, 1760, "Famatus Andreas Bratkowski Civis Cras.", "Powód", "Interrogatoria z 10 X 1760")
    ]),
    ("Antoni", "Bugalski", "", "Kraśnik", "Uczciwy obywatel kraśnicki broniący Andrzeja Bratkowskiego i powalony przez Szymona Franka (1760)", [
        w(166, 1760, "Testis 2dus Honestus Antonij Bugalski Civis Crasn.", "Świadek / Obrońca", "Zeznanie o bójce")
    ]),
    ("Wojciech", "Nowaczek", "", "Kraśnik (przedmieście)", "Uczciwy świadek z przedmieścia zeznający w sprawie pobicia Andrzeja Bratkowskiego (1760)", [
        w(166, 1760, "Testis 3tius Honestus Adalbertus Nowaczek", "Świadek", "Zeznanie o bójce"),
        w(167, 1760, "Wojciech Nowaczek", "Świadek", "Dokończenie zeznania")
    ]),
    ("Andrzej", "Plinder", "Flinder?", "Kraśnik", "Uczestnik zajścia z Szymonem Frankiem, którego żona została uderzona (1760)", [
        w(166, 1760, "Andrzey Plinder [lub Flinder?]", "Wspomniany", "Zeznanie Wojciecha Nowaczka")
    ]),
    ("Grzegorz", "Jardak", "", "Kraśnik", "Pozwany w interrogatoriach ławnika Adama Zadeta (1760)", [
        w(167, 1760, "Honestus Gregorius Jardak", "Pozwany", "Interrogatoria Adama Zadeta")
    ]),
    ("Bartłomiej", "Kilianek", "", "Kraśnik", "Pozwany w interrogatoriach ławnika Adama Zadeta (1760)", [
        w(167, 1760, "Honestus Bartholomaeus Kilianek", "Pozwany", "Interrogatoria Adama Zadeta")
    ]),
    ("Antoni", "Tokarz", "", "Kraśnik", "Sławetny pozwany przez Zadeta oraz świadek w sprawie długu 5 złp Jana Tokarza (1760)", [
        w(167, 1760, "Famatus Anto: Tokarz", "Pozwany / Świadek", "Interrogatoria Zadeta i ks. Wirnera"),
        w(168, 1760, "Antoni Tokarz", "Świadek", "Dokończenie zeznania (5 złp podymnego)")
    ]),
    ("Smircz", "Wirner", "Smircius", "Kraśnik (konwent)", "Wielebny ksiądz kustosz kraśnicki Kanoników Regularnych Laterańskich pozywający o dług Jana Tokarza (1760)", [
        w(167, 1760, "Pel. R. Dominus Smircius Wirner Custos Crasnic. Can. Lateran.", "Powód", "Interrogatoria z 18 VI 1760")
    ]),
    ("Jan", "Tokarz", "", "Kraśnik", "Nieboszczyk mający przed śmiercią 20 złp na chacie Wolakowskiej (1760)", [
        w(167, 1760, "nieboszczyk Jan Tokarz", "Zmarły", "Wyznanie przed śmiercią (20 złp)"),
        w(168, 1760, "nieboszczyk Jan Tokarz", "Zmarły", "Sprawa kwatery pola (20 złp)")
    ]),
    ("Matyasz", "Fruzinski", "Fruga?", "Kraśnik", "Potwierdzający wyznanie przedśmiertne Jana Tokarza o 13 złp (1760)", [
        w(167, 1760, "Matyasz Fruzinski [lub Fruga?]", "Świadek / Wspomniany", "Sprawa długu Jana Tokarza")
    ]),
    ("Szymon", "Nowacki", "", "Kraśnik", "Mieszczanin w obustronnych interrogatoriach z Michałem Posuniakiem o rzucanie kamieniami (1760)", [
        w(168, 1760, "Honestus Symon Nowacki Civ. Cras.", "Pozwany", "Interrogatoria Michała Posuniaka"),
        w(169, 1760, "Honestus Symon Nowacki", "Powód", "Interrogatoria przeciw Michałowi Posuniakowi")
    ]),
    ("Zofia", "Pawłowska", "", "Kraśnik", "Zamężna świadek w sprawie Michała Posuniaka przeciw Szymonowi Nowackiemu (1760)", [
        w(168, 1760, "Testis 1mus Zofya Pawłowska Coniugata", "Świadek", "Zajście z kamieniem")
    ]),
    ("Katarzyna", "Posuniakowa", "", "Kraśnik", "Wdowa zeznająca jako świadek o pogoni Szymona Nowackiego za synem z kamieniem (1760)", [
        w(168, 1760, "Testis 2dus Katarzyna Posuniakowa Vidua", "Świadek", "Interrogatoria Michała Posuniaka")
    ]),
    ("Jan", "Tokarz", "", "Kraśnik", "Młodzian prowadzący interrogatoria w sprawie 20 złp pozostałych po nieboszczyku Janie Tokarzu (1760)", [
        w(168, 1760, "Honestus Joannes Tokarz Juvenis", "Powód", "Interrogatoria z 17 IX 1760")
    ]),
    ("Jan", "Janczyk", "Jajczyk?", "Kraśnik", "Drugi świadek w sprawie młodziana Jana Tokarza o kupno pola u Tomasza Bartoszka (1760)", [
        w(169, 1760, "Testis 2dus Jan Janczyk [lub Jajczyk?] P. K.", "Świadek", "Zeznanie z 17 IX 1760 (5 złp)")
    ]),
    ("Tomasz", "Bartoszek", "", "Kraśnik (okolice)", "Sprzedający rolę dla Wawrzyńca Tokarza (1760)", [
        w(169, 1760, "Tomasz Bartoszek", "Sprzedający", "Zeznanie Jana Janczyka")
    ]),
    ("Wawrzyniec", "Tokarz", "", "Kraśnik", "Nabywca roli od Tomasza Bartoszka (1760)", [
        w(169, 1760, "Wawrzyniec Tokarz", "Kupujący", "Zeznanie Jana Janczyka")
    ]),
    ("Zofia", "Okoniowa", "", "Kraśnik", "Zamężna świadek w sprawie Szymona Nowackiego przeciw Michałowi Posuniakowi (1760)", [
        w(169, 1760, "Testis Honesta Zofya Okoniowa Coniugata", "Świadek", "Interrogatoria Szymona Nowackiego")
    ]),
    ("Antoniowa", "Pawłowska", "", "Kraśnik", "Wspomniana jako świadek potwierdzający zeznanie w sprawie Nowackiego (1760)", [
        w(169, 1760, "uczciwa Antoniowa Pawłowska", "Świadek", "Zeznanie Adama Posuniaka")
    ]),
    ("Wojciech", "Koc", "Koca?", "Kraśnik", "Powód w nagłówku z 24 X 1760 r. przeciw Andrzejowi Pankowi i Wawrzyńcowi Anczarkowi (1760)", [
        w(169, 1760, "Honestus Adalbertus Koca [?]", "Powód", "Nagłówek z 24 X 1760")
    ]),
    ("Andrzej", "Panek", "", "Kraśnik", "Pozwany w nagłówku z 24 X 1760 r. wraz z Wawrzyńcem Anczarkiem (1760)", [
        w(169, 1760, "Andreas Panka [?]", "Pozwany", "Nagłówek z 24 X 1760")
    ]),
    ("Wawrzyniec", "Anczarek", "Anclarek?", "Kraśnik", "Pozwany w nagłówku z 24 X 1760 r. wraz z Andrzejem Pankiem (1760)", [
        w(169, 1760, "Laurentius Anczarek", "Pozwany", "Nagłówek z 24 X 1760")
    ]),
    ("Wawrzyniec", "Biegaj", "", "Kraśnik", "Powód w inkwizycji z 3 XI 1760 r. przeciw Stanisławowi Krzyżkowi (1760)", [
        w(170, 1760, "Honestus Laurentius Biegay", "Powód", "Inkwizycja z 3 XI 1760")
    ]),
    ("Stanisław", "Krzyżek", "", "Kraśnik", "Pozwany w inkwizycji Wawrzyńca Biegaja z 3 XI 1760 r. (1760)", [
        w(170, 1760, "Honestus Stanislaus Krzyżek [?]", "Pozwany", "Inkwizycja z 3 XI 1760")
    ]),
    ("Maciej", "Kępa", "", "Kraśnik", "Uczciwy świadek w sprawie Wawrzyńca Biegaja przeciw Stanisławowi Krzyżkowi (1760)", [
        w(170, 1760, "Testis Honestus Mathias Kępa", "Świadek", "Uderzenie kijem")
    ]),
    ("Walenty", "Zakrzewski", "Zaleski?", "Kraśnik (klasztor OO. Franciszkanów)", "Wielmożny tenutariusz dóbr OO. Franciszkanów kraśnickich prowadzący interrogatoria z 20 II 1760 r. (1760)", [
        w(170, 1760, "Magnificus Dnus Valentinus Zakrzewski [lub Zaleski?] Tenutarius", "Tenutariusz / Powód", "Interrogatoria z 20 II 1760")
    ]),
    ("[NN]", "Słomkowski", "", "Kraśnik", "Właściciel pary koni widzianej na drodze w sprawie tenutariusza Zakrzewskiego (1760)", [
        w(170, 1760, "Słomkowski", "Właściciel koni", "Zeznanie Wojciecha Potokowicza")
    ]),
    ("Jan", "Wójcik", "Wuycik?", "Kraśnik (okolice)", "Powód w inkwizycji o pobicie przeciw ziemianom Franciszkowi i Marcinowi Zdybom (1760)", [
        w(171, 1760, "Joannes Wuycik [Wójcik]", "Powód / Poszkodowany", "Pobicie na drodze")
    ]),
    ("Franciszek", "Zdyb", "", "Kraśnik (okolice)", "Ziemianin oskarżony wraz z Marcinem Zdybem o pobicie Jana Wójcika (1760)", [
        w(171, 1760, "Honestus Franciscus Zdyb ziemianin", "Pozwany", "Inkwizycja Jana Wójcika")
    ]),
    ("Marcin", "Zdyb", "", "Kraśnik (okolice)", "Ziemianin oskarżony wraz z Franciszkiem Zdybem o pobicie Jana Wójcika (1760)", [
        w(171, 1760, "Honestus Martinus Zdyb ziemianin", "Pozwany", "Inkwizycja Jana Wójcika")
    ]),
    ("Stanisław", "Pełka", "", "Kraśnik", "Uczciwy świadek w inkwizycji Jana Wójcika przeciw Zdybom (1760)", [
        w(171, 1760, "Testis Honestus Stan. Pełka", "Świadek", "Zajście na drodze")
    ]),
    ("Andrzej", "Flisak", "", "Kraśnik (okolice)", "Pracowity pozwany wraz z Szymonem Frankiem i Stefanem Biegajczykiem przez Andrzeja Bratkowskiego (1760)", [
        w(171, 1760, "Laboriosus Andreas Flisak", "Pozwany", "Interrogatoria z 10 X 1760")
    ]),
    ("Matyasz", "Fruga", "Frudze?", "Kraśnik", "Uczciwy świadek w sprawie Andrzeja Bratkowskiego przeciw Biegajowi i Frankowi (1760)", [
        w(171, 1760, "Testis 1mus Honestus Mathias Fruga", "Świadek", "Napaść na Bratkowskiego")
    ]),
    ("Franek", "Syproni", "", "Kraśnik (okolice)", "Uczestnik zajścia z Stefanem Biegajem przeciw Andrzejowi Bratkowskiemu (1760)", [
        w(171, 1760, "Franek Syproni [?]", "Uczestnik zajścia", "Zeznanie Matyasza Frugi")
    ]),
    ("Mikołaj", "Biegaj", "", "Kraśnik", "Sławetny świadek w sprawie sukcesji lubelskiej i pochówku Pastuszki (1760)", [
        w(172, 1760, "Testis Famatus Nicolaus Biegay Civ.", "Świadek", "Sprawa kwatery pola i Lublina")
    ]),
    ("Wojciech", "Koza", "", "Kraśnik", "Wspomniany w sprawie sukcesji lubelskiej i dwóch kwart pola (1760)", [
        w(172, 1760, "pan Woyciech Koza", "Wspomniany", "Zeznanie Mikołaja Biegaja")
    ]),
    ("[NN]", "Pastuszka", "", "Kraśnik", "Zmarła osoba, której pochówek opisano w zeznaniu Mikołaja Biegaja (1760)", [
        w(172, 1760, "Pastuszka", "Zmarła", "Pochówek i sprawa spadkowa")
    ]),
    ("Krzysztof", "Cebej", "Cebeja?", "Kraśnik", "Drugi świadek potwierdzający zeznanie Mikołaja Biegaja (1760)", [
        w(172, 1760, "Testis 2dus Honestus Krzysztof Cebey", "Świadek", "Sprawa dwóch kwart pola")
    ]),
    ("Zofia", "Jardzikowa", "", "Kraśnik", "Trzecia świadek potwierdzająca zeznania o dwóch kwartach pola (1760)", [
        w(172, 1760, "Testis 3tius Zofija Jardzikowa", "Świadek", "Sprawa dwóch kwart pola")
    ]),
    ("Jadwiga", "Dutkowska", "", "Kraśnik (okolice)", "Matka pracowitego Macieja Reychty (1760)", [
        w(172, 1760, "Jadwiga Dutkowska", "Matka powoda", "Inkwizycja Macieja Reychty")
    ]),
    ("Maciej", "Reychta", "Rychta?", "Kraśnik (okolice)", "Pracowity syn Jadwigi Dutkowskiej pobity przez Łukasza i Wojciecha Pełków (1760)", [
        w(172, 1760, "Maciej Reychta [lub Rychta?]", "Poszkodowany / Manifestujący", "Pobicie na prawej ręce")
    ]),
    ("Michał Józef", "Panek", "", "Kraśnik (okolice)", "Pracowity świadek pobicia Macieja Reychty (1760)", [
        w(172, 1760, "Pracowity Michał Jozef Panek [?]", "Świadek", "Inkwizycja Macieja Reychty")
    ]),
    ("Tomasz", "Naramowski", "", "Kraśnik (okolice)", "Jaśnie Wielmożny Pan wymieniony w sprawie dóbr podległych kościołowi farnemu i testamentu Sobeckiej (1760)", [
        w(173, 1760, "Jaśnie Wiel. Jmć Pan Tomasz Naramowski", "Dygnitarz / Wspomniany", "Sprawa testamentu Sobeckiej")
    ]),
    ("Łucja Kazimierzowa", "Sobecka", "", "Kraśnik", "Zmarła mieszczanka, której testament ustanawiający opiekunów rozpatrywano w sądzie (1760)", [
        w(173, 1760, "Łucya Kazimierzowa Sobecka", "Zmarła testatorka", "Testament przy brygadzie urzędników"),
        w(174, 1760, "zmarła wdowa Sobecka", "Zmarła testatorka", "Sprawa niwki Sobeckiej")
    ]),
    ("Stanisław", "Bryszkiewicz", "", "Kraśnik", "Sławetny świadek spisania testamentu Łucji Sobeckiej (1760)", [
        w(173, 1760, "Stanisław Bryszkiewicz", "Świadek testamentu", "Testament Łucji Sobeckiej")
    ]),
    ("Wojciech", "Strawiński", "Krasnowski?", "Kraśnik", "Sukcesor zastawiający niwkę Sobecką Marcinowi Morelowi za 40 złp (1760)", [
        w(174, 1760, "Woyciech Strawiński [lub Krasnowski?]", "Sukcesor / Zastawiający", "Zastaw 40 złp u Morela")
    ]),
    ("[NN]", "Rzewuski", "", "Ordynacja Zamoyska / Kraśnik", "Jaśnie Wielmożny Pan, którego brak akceptacji unieważniał testament Sobeckiej (1760)", [
        w(174, 1760, "Jas. Wiel. Imć Pan Rzewuski [?]", "Zwierzchnik", "Akceptacja testamentu")
    ]),
    ("Jadwiga", "Potokowiczowa", "Piotrowa Potokowiczowa", "Kraśnik", "Siostra rodzona zmarłej wdowy Sobeckiej przejmująca opiekę i spłatę 40 złp (1758–1760)", [
        w(174, 1760, "uciwa Piotrowa Potokowiczowa / Jadwiga Potokowiczowa (+)", "Siostra / Opiekunka", "Opieka po Sobeckiej (40 złp)"),
        w(175, 1758, "Jadwiga Potokowiczowa (+)", "Strona ugody", "Spłata 40 złp i 2 złp prowizji")
    ]),
    ("Szymon", "Szajowski", "Srajowski?", "Kraśnik", "Opiekun po Sobeckiej wraz z Jadwigą Potokowiczową zobowiązujący się spłacić 40 złp Wojciechowi Busiowi (1758–1760)", [
        w(174, 1760, "uciwy Szymon Szajowski [Srajowski?] (+)", "Opiekun", "Opieka po Sobeckiej (40 złp)"),
        w(175, 1758, "Szymon Szajowski (+)", "Strona ugody", "Spłata 40 złp i domostwo")
    ]),
    ("Wojciech", "Buś", "Ruś?, Paszkowski?", "Kraśnik", "Wierzyciel 40 złp ze schedy Sobeckiej i manifestujący przeciw Łukaszowi Krzeszowskiemu (1758–1760)", [
        w(174, 1760, "uciwy Woyciech Buś [Ruś?]", "Wierzyciel", "Dług pogrzebowy 40 złp"),
        w(175, 1758, "uciwy Woyciech Buś [Paszkowski?] miesz. kras.", "Wierzyciel / Manifestujący", "Spłata 40 złp i manifestacja")
    ]),
]

for imie, nazwisko, wariant, miejsce, funkcja, wyst in entries:
    merge_or_add(imie, nazwisko, wariant, miejsce, funkcja, wyst)

with open("gen_data_j24_part7.json", "w", encoding="utf-8") as f:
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

print(f"Zapisano gen_data_j24_part7.json ({len(gen_data)} profili) i CSV.")
