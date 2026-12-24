import csv
import json

with open("gen_data_j24_part13.json", "r", encoding="utf-8") as f:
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
    ("Jakub", "Jozefowicz", "Łaziennik?, Łazienniczy?", "Kraśnik", "Łaziennik żydowski w sporze z Adamem Poświatkiem o poduszkę i kurę (1749)", [
        w(326, 1749, "Niewierny Jakub Jozefowicz Łaziennik [Łazienniczy?]", "Powód", "Sprawa z 18 VI 1749")
    ]),
    ("Adam", "Poświatek", "Pośniatek?", "Kraśnik", "Mieszkaniec Kraśnika pozwany o zatrzymanie poduszki łaziennika Jakuba Jozefowicza (1749)", [
        w(326, 1749, "uczciwy Adam Poświatek [Pośniatek?]", "Pozwany", "Sprawa z 18 VI 1749")
    ]),
    ("Dubowa", "Remijowiczowa", "Dukowa?, Kenijowiczowa?", "Kraśnik", "Mieszkanka Kraśnika w sporze z Walentym Goracem o 3 zł długu, kwaterę okna i cynowy talerz (1749)", [
        w(326, 1749, "Niewierna Dubowa [Dukowa?] Remijowiczowa [Kenijowiczowa?]", "Powódka", "Dekret z 20 VI 1749")
    ]),
    ("Walenty", "Gorac", "", "Kraśnik", "Rzemieślnik kraśnicki pozwany przez Dubową Remijowiczową o naprawę kwatery okna i zastaw talerza (1749)", [
        w(326, 1749, "uczciwy Walenty Gorac", "Pozwany", "Dekret z 20 VI 1749")
    ]),
    ("Jan", "Kozłowski", "", "Kraśnik", "Ksiądz kanonik regularny (CRZ), kustosz kościoła i konwentu kraśnickiego (1749)", [
        w(326, 1749, "IMć Xiądz Kozłowski CRZ Custosz Kościoła Kraśnickiego", "Powód", "Sprawa o 245 zł długu"),
        w(332, 1749, "IMć Xiądz Jan Kozłowski Custosz Konwentu Kraśnickiego CRZ", "Świadek ugody", "Ugoda ks. Zaskiego ze Stefankiem")
    ]),
    ("Antoni", "Jardzik", "Jazdzyk", "Kraśnik", "Plenipotent ks. kustosza Kozłowskiego w sprawie przeciw Wojciechowi Łakowskiemu (1749)", [
        w(326, 1749, "uczciwy Antoni Jazdzyk", "Plenipotent", "Sprawa ks. Kozłowskiego")
    ]),
    ("Stanisław", "Putehłopski", "Putekłopski?", "Kraśnik", "Zmarły ksiądz kustosz kościoła kraśnickiego, testamentariusz na rzecz ks. Kozłowskiego (1749)", [
        w(326, 1749, "śp. IMć Xiądz Custosz Stanisław Putehłopski [Putekłopski?]", "Testator (zm.)", "Przekazanie 245 zł długu")
    ]),
    ("Wojciech", "Łakowski", "", "Kraśnik", "Mieszkaniec Kraśnika pozwany o 245 zł długu (1749) oraz powód przeciw Mikołajowi Grymkowi i Janowi Pastusze (1735)", [
        w(326, 1749, "uczciwy Wojciech Łakowski", "Pozwany", "Sprawa o 245 zł długu"),
        w(333, 1735, "Wojciech Łakowski", "Poszkodowany", "Inkwizycja Jana Pastuchy"),
        w(335, 1735, "uczciwy Wojciech Łakowski", "Protestant / Powód", "Protestacja przeciw Mikołajowi Grymkowi")
    ]),
    ("Jakub", "Bietecki", "Bielecki?", "Kraśnik", "Młynarz górny, u którego chorował i sporządził testament śp. ks. kustosz Stanisław Putehłopski (1749)", [
        w(326, 1749, "Jakub Bielecki Młynarz Górny", "Świadek testamentu", "Sprawa o 245 zł długu")
    ]),
    ("Wulf", "Ickowicz", "", "Kraśnik", "Żyd kraśnicki dochodzący 22 zł z karty od Michała Goniaka i zobowiązany do przysięgi w bożnicy (1749)", [
        w(327, 1749, "Niewierny Wulf Ickowicz", "Powód", "Dekret z 20 VI 1749")
    ]),
    ("Michał", "Goniak", "Joniak?", "Kraśnik", "Mieszkaniec Kraśnika pozwany przez Wulfa Ickowicza o 22 zł z karty i 6 gęsi (1749)", [
        w(327, 1749, "Michał Goniak [Joniak?]", "Pozwany", "Dekret z 20 VI 1749")
    ]),
    ("Nissyn", "Jakubowicz", "Missin?, Nissin?", "Kraśnik", "Krawiec żydowski ciężko pobity przez kaprala Dobrowolskiego i ugodzony za 6 talarów bitych (1749)", [
        w(327, 1749, "Niewierny Nissin [Missin?] Krawiec", "Poszkodowany", "Obdukcja ran z 20 VI 1749"),
        w(329, 1749, "Nissyn Jakubowicz Obywatel Kraśnicki", "Kwitujący", "Ugoda z kapralem Dobrowolskim")
    ]),
    ("Itka", "Jakubowiczowa", "Nissinowa?", "Kraśnik", "Żona krawca Nissyna Jakubowicza, również pobita w domu przez żołnierzy (1749)", [
        w(327, 1749, "Żona pomienionego Nissina Krawca", "Poszkodowana", "Obdukcja ran z 20 VI 1749"),
        w(329, 1749, "Itka Małżonka Nissyna Jakubowicza", "Kwitująca", "Ugoda z kapralem Dobrowolskim")
    ]),
    ("Szymon", "Marszałkowski", "Marszałek", "Kraśnik", "Wójt kraśnicki uczestniczący w obdukcji ran krawca Nissina (1749)", [
        w(327, 1749, "Sławetny Pan Szymon Marszałek Wójt Krasnicki", "Wójt (obdukcja)", "Zejście do domu Nissina")
    ]),
    ("Antoni", "Łakowski", "", "Kraśnik", "Rezydent kraśnicki obecny przy obdukcji ran krawca Nissina (1749)", [
        w(327, 1749, "Antoni Łakowski na ten czas Rezydent", "Rezydent (obdukcja)", "Zejście do domu Nissina")
    ]),
    ("Antoni", "Szewczyk", "", "Kraśnik", "Ławnik kraśnicki obecny przy obdukcji ran krawca Nissina (1749)", [
        w(327, 1749, "Antoni Szewczyk Ławnik", "Ławnik (obdukcja)", "Zejście do domu Nissina")
    ]),
    ("Antoni", "Suliczyński", "Szuliczyński?, Szulciński", "Kraśnik", "Ławnik kraśnicki przy obdukcjach i wizjach (1749) oraz pozwany przez Szymonową Pinkwasową (1735)", [
        w(327, 1749, "Antoni Szulciński Ławnik", "Ławnik (obdukcja)", "Zejście do domu Nissina"),
        w(330, 1749, "Antoni Szulciński Ławnik", "Taksator (wizja)", "Wizja u Kazimierza Młynarczykowskiego"),
        w(335, 1735, "uczciwy Antoni Szulciński", "Pozwany", "Sprawa Szymonowej Pinkwasowej")
    ]),
    ("Andrzej", "Sadowski", "", "Kraśnik", "Pisarz miejski kraśnicki obecny przy obdukcji ran krawca Nissina (1749)", [
        w(327, 1749, "Andrzej Sadowski Pisarz", "Pisarz (obdukcja)", "Zejście do domu Nissina")
    ]),
    ("[N.N.]", "Dąbrowolski", "Dobrowolski?", "Kraśnik (garnizon)", "Kapral komendy stacjonującej w Kraśniku, obwiniony o pobicie krawca Nissyna i szkodę w jęczmieniu (1749)", [
        w(327, 1749, "Pan Dobrowolski Kapral od komendy", "Obwiniony", "Pobicie krawca Nissina"),
        w(328, 1749, "Pan Dobrowolski", "Poszkodowany", "Wizja szkody w jęczmieniu"),
        w(329, 1749, "IMć Pan Dobrowolski", "Strona ugody", "Kwitacja za 6 talarów bitych")
    ]),
    ("Antoni", "Petrykowski", "Strykowski?", "Kraśnik", "Sławetny mąż wyznaczony do wizji szkody w jęczmieniu Pana Dobrowolskiego (1749)", [
        w(328, 1749, "sławetny Antoni Petrykowski", "Taksator (wizja)", "Wizja szkody w jęczmieniu")
    ]),
    ("Grzegorz", "Pilaszkiewicz", "Relaszkiewicz?", "Kraśnik", "Sławetny mąż wyznaczony do wizji szkody w jęczmieniu Pana Dobrowolskiego (1749)", [
        w(328, 1749, "Grzegorz Pilaszkiewicz", "Taksator (wizja)", "Wizja szkody w jęczmieniu")
    ]),
    ("Antoni", "Pilaszkiewicz", "", "Kraśnik", "Ławnik kraśnicki, uczestnik wizji szkód oraz strona głośnej bójki z Janem Szubartowskim (1749)", [
        w(328, 1749, "BK Antoni Pilaszkiewicz Ławnik Kras[nicki]", "Ławnik (wizja)", "Wizja szkody w jęczmieniu"),
        w(329, 1749, "Sławetny Antoni Pilaszkiewicz", "Manifestant", "Manifestacja przeciw Szubartowskiemu"),
        w(330, 1749, "Antoni Pilaszkiewicz Ławnik", "Strona / Ławnik (wizja)", "Remanifestacja Szubartowskiego i wizja"),
        w(331, 1749, "sławetny Antoni Pilaszkiewicz", "Powód", "Sprawa z 11 VII 1749"),
        w(332, 1749, "Pilaszkiewicz", "Strona sporu", "Inkwizycja Tomasza Szubartowskiego")
    ]),
    ("Wawrzyniec", "Kukiel", "Kekiel?", "Kraśnik", "Mieszkaniec Kraśnika obwiniony o szkodę w jęczmieniu Pana Dobrowolskiego (1749)", [
        w(328, 1749, "uczciwy Wawrzyniec Kukiel [Kekiel?]", "Obwiniony", "Wizja szkody na Grodziskach")
    ]),
    ("[N.N.]", "Krzyński", "", "Kraśnik", "Szlachetny powód przeciw Mikołajowi Biegajowi o pobicie jego niewiasty na polu Stasieta (1749)", [
        w(328, 1749, "JM Pan Krzyński", "Powód", "Sprawa z 26 VI 1749")
    ]),
    ("Mikołaj", "Biegaj", "Biegay", "Kraśnik", "Mieszkaniec Kraśnika pozwany przez JM Pana Krzyńskiego o spór o drogę i pobicie niewiasty (1749)", [
        w(328, 1749, "uczciwy Mikołaj Biegaj", "Pozwany", "Sprawa z 26 VI 1749")
    ]),
    ("Frandla", "Ofyrowa", "Otyrowa?", "Kraśnik", "Wdowa żydowska składająca w urzędzie kradzione sukno Szymona Frankiewicza (1749)", [
        w(328, 1749, "Niewierna Frandla Ofyrowa [Otyrowa?] Wdowa", "Składająca depozyt", "Zwrot kradzionego sukna")
    ]),
    ("Szymon", "Frankiewicz", "", "Kraśnik", "Kupiec kraśnicki, któremu parobek ukradł kilka sztuk sukna wiezionego na jarmark (1749)", [
        w(328, 1749, "Sławetny Szymon Frankiewicz", "Poszkodowany kupiec", "Kradzież sukna na jarmark")
    ]),
    ("Franciszek", "Wetławski", "Vetławski?", "Wilkołaz", "Parobek Szymona Frankiewicza rodem z Wilkołaza [Wildowa?], oskarżony o kradzież sukna na jarmark (1749)", [
        w(328, 1749, "parobek Franciszek Wetławski [Vetławski?]", "Podejrzany o kradzież", "Kradzież sukna Frankiewicza")
    ]),
    ("Jan", "Szubartowski", "Szubertowski?", "Kraśnik", "Młynarz i mieszczanin kraśnicki w sporze i bójce z ławnikiem Antonim Pilaszkiewiczem (1749)", [
        w(329, 1749, "Sławetny Jan Szubartowski", "Pozwany / Remanifestant", "Spór z Antonim Pilaszkiewiczem"),
        w(330, 1749, "Jan Szubartowski", "Remanifestant", "Opis bójki z łopatą"),
        w(331, 1749, "sławetny Jan Szubartowski", "Pozwany / Wnioskodawca", "Sprawa i inkwizycja z 9–11 VII 1749"),
        w(332, 1749, "Jan Szubartowski", "Strona sporu", "Inkwizycja Tomasza Szubartowskiego")
    ]),
    ("Kazimierz", "Młynarczykowski", "Młynarcikowski?", "Kraśnik", "Gospodarz ogrodu na Barankowiczowskim, który z czeladnikiem pobił wieprzka Stanisławowej Młynarczykowskiej (1749)", [
        w(330, 1749, "uczciwy Kazimierz Młynarczykowski [Młynarcikowski?]", "Poszkodowany / Sprawca pobicia wieprzka", "Wizja szkody w jęczmieniu i prosie"),
        w(331, 1749, "Kazimierz Młynarczykowski", "Strona taksy", "Taksa wieprzka na 5 zł")
    ]),
    ("Stanisławowa", "Młynarczykowska", "", "Kraśnik", "Właścicielka wieprzka pobitego przez Kazimierza Młynarczykowskiego (1749)", [
        w(330, 1749, "uczciwa Stanisławowa Młynarczykowska", "Właścicielka wieprzka", "Wizja szkody na Barankowiczowskim")
    ]),
    ("Zuzanna", "Dąbrowska", "", "Kraśnik", "Sławetna mieszczanka kraśnicka zeznająca o wyzwiskach Antoniego Pilaszkiewicza na podsieniu wójta (1749)", [
        w(331, 1749, "Sławetna Pani Zuzanna Dąbrowska", "Świadek", "Inkwizycja Jana Szubartowskiego")
    ]),
    ("Tomasz", "Szubartowski", "", "Kraśnik", "Brat Jana Szubartowskiego, świadek bójki z Antonim Pilaszkiewiczem z użyciem zydla i łopaty (1749)", [
        w(331, 1749, "uczciwy Tomasz Szubartowski", "Świadek", "Inkwizycja Jana Szubartowskiego"),
        w(332, 1749, "Tomasz Szubartowski", "Świadek", "Rozdzielanie walczących")
    ]),
    ("Marcin", "Kordel", "Kordecki?", "Kraśnik", "Mieszkaniec Kraśnika rozdzielający z Tomaszem Szubartowskim walczących Jana Szubartowskiego i Antoniego Pilaszkiewicza (1749)", [
        w(332, 1749, "Marcin Kordel [Kordecki?]", "Rozjemca bójki", "Inkwizycja Tomasza Szubartowskiego")
    ]),
    ("Wojciech", "Stefanek", "", "Wilkołaz", "Pracowity poddany ze wsi Wilkołaza pobity przez ks. Zaskiego i ugodzony za 10 zł (1749)", [
        w(332, 1749, "pracowity Wojciech Stefanek ze wsi Wilkołaza (+)", "Poszkodowany / Kwitujący", "Obdukcja i ugoda z 14 VII 1749")
    ]),
    ("[N.N.]", "Zaski", "Zaskry?", "Kraśnik (konwent)", "Ksiądz administrator konwentu kraśnickiego CRZ, sprawca pobicia Wojciecha Stefanka z Wilkołaza (1749)", [
        w(332, 1749, "IMć Xiądz Zaski [Zaskry?] Administrator Konwentu Kraśnickiego", "Sprawca / Strona ugody", "Obdukcja i ugoda za 10 zł")
    ]),
    ("Jan", "Chomik", "", "Wilkołaz", "Pracowity wójt wilkołaski obecny przy ugodzie Wojciecha Stefanka z ks. Zaskim (1749)", [
        w(332, 1749, "pracowity Jan Chomik Wójt Wilkołaski (+)", "Wójt / Świadek ugody", "Ugoda z 14 VII 1749")
    ]),
    ("Jan", "Pastucha", "", "Kraśnik", "Mieszkaniec Kraśnika, który w kłótni u Maryanki rzucił szklanką w twarz Wojciecha Łakowskiego (1735)", [
        w(333, 1735, "Jan Pastucha", "Sprawca / Wnioskodawca inkwizycji", "Inkwizycja z 1735 r.")
    ]),
    ("Michał", "Grymuza", "", "Kraśnik", "Świadek awantury Jana Pastuchy z Wojciechem Łakowskim u Maryanki (1735)", [
        w(333, 1735, "Michał Grymuza", "Świadek", "Inkwizycja Jana Pastuchy")
    ]),
    ("Maryanka", "[N.N.]", "", "Kraśnik", "Szynkarka w Kraśniku, u której pito piwo i gorzałkę podczas zajścia Pastuchy z Łakowskim (1735)", [
        w(333, 1735, "Maryanka", "Szynkarka", "Inkwizycja Jana Pastuchy")
    ]),
    ("Wojciech", "Szczepanik", "", "Rzeczyca Księża", "Mieszkaniec Rzeczycy Księżej, świadek sporu o 10 gr za pasanie jałówki (1735)", [
        w(333, 1735, "Wojciech Szczepanik ze wsi Rzeczycy Księżey", "Świadek", "Inkwizycja Jana Pastuchy")
    ]),
    ("Lewek", "Szmulowicz", "", "Kraśnik", "Żyd kraśnicki ciężko pobity przez Marcina syna gospodarza dworskiego (1734)", [
        w(333, 1734, "Niewierny Lewek Szmulowicz", "Poszkodowany", "Obdukcja ran z 21 IV 1734"),
        w(334, 1734, "Niewierny Lewek Szmulowicz", "Poszkodowany", "Dokończenie obdukcji ran")
    ]),
    ("Marcin", "[N.N.]", "", "Kraśnik (część dworska)", "Pracowity syn gospodarza dworskiego (Michała), obwiniony o pobicie Lewka Szmulowicza i Abusia Jachymowicza (1734)", [
        w(333, 1734, "pracowity Marcin Syn Gospodarza Dworskiego", "Obwiniony", "Obdukcja Lewka Szmulowicza"),
        w(334, 1734, "pracowity Marcin Syn Gospodarza Dworskiego", "Obwiniony", "Obdukcja Lewka i Abusia")
    ]),
    ("[N.N.]", "Słowicki", "Słowikowski?", "Kraśnik (część dworska)", "Zmarły wielmożny dziedzic części dóbr w Kraśniku, po którym część objął Stanisław Domoradzki (1734)", [
        w(333, 1734, "Nieboszczyk W. IMć Pan Słowicki [Słowikowski?]", "Poprzedni dziedzic (zm.)", "Wzmianka posesyjna z 1734 r."),
        w(334, 1734, "Nieboszczyk W. IMć Pan Słowicki [Słowikowski?]", "Poprzedni dziedzic (zm.)", "Wzmianka posesyjna z 1734 r.")
    ]),
    ("Stanisław", "Domoradzki", "", "Kraśnik / Lublin", "Wielmożny wicegerent lubelski, posesor części dóbr po śp. Słowickim (1734)", [
        w(334, 1734, "W. IMć Pan Stanisław Domoradzki Vicegerent Lubelski", "Wicegerent lubelski / Posesor", "Obdukcja z 21 IV 1734")
    ]),
    ("Abuś", "Jachymowicz", "", "Kraśnik", "Żyd kraśnicki tak ciężko pobity przez syna gospodarza dworskiego, że urząd musiał zejść na oględziny (1734)", [
        w(334, 1734, "Niewierny Abuś Jachymowicz", "Poszkodowany", "Obdukcja z 21 IV 1734")
    ]),
    ("Szymonowa", "Pinkwasowa", "", "Kraśnik", "Starozakonna córka Pinkwasowa pobita pałkami na jarmarku św. Marcina z okazji soli w piwie (1735)", [
        w(335, 1735, "Starozakonna Szymonowa Córka Pinkwasowa", "Powódka / Poszkodowana", "Komplanacja z 24 XI 1735")
    ]),
    ("Sebastian", "Surdka", "Surdyka?", "Kraśnik", "Mieszkaniec Kraśnika ugodzony na zapłatę 4 zł za pobicie Szymonowej Pinkwasowej (1735)", [
        w(335, 1735, "uczciwy Sebastyan Surdka [Surdyka?]", "Pozwany / Strona komplanacji", "Komplanacja z 24 XI 1735")
    ]),
    ("Tomasz", "Giziński", "", "Kraśnik", "Mieszkaniec Kraśnika ugodzony na zapłatę 1 zł 15 gr za pobicie Szymonowej Pinkwasowej (1735)", [
        w(335, 1735, "Tomasz Giziński", "Pozwany / Strona komplanacji", "Komplanacja z 24 XI 1735")
    ]),
    ("Wojciech", "Jardzyk", "Jazdzyk", "Kraśnik", "Komplanator rozstrzygający sprawę Szymonowej Pinkwasowej z Sebastianem Surdką i Tomaszem Gizińskim (1735)", [
        w(335, 1735, "Wojciech Jazdzyk", "Komplanator", "Komplanacja z 24 XI 1735")
    ]),
    ("Augustyn", "Piotrowczyk", "", "Kraśnik", "Komplanator w sprawie Szymonowej Pinkwasowej (1735) i nabywca ogródka Rymarzowskiego (1749)", [
        w(335, 1735, "Augustyn Piotrowczyk", "Komplanator", "Komplanacja z 24 XI 1735")
    ]),
    ("Mikołaj", "Grymek", "", "Kraśnik", "Sławetny mieszczanin kraśnicki w bójce z Wojciechem Łakowskim i Kowalem (1735)", [
        w(335, 1735, "Sławetny Mikołaj Grymek", "Pozwany", "Protestacja Wojciecha Łakowskiego"),
        w(336, 1735, "Sławetny Mikołaj Grymek", "Strona bójki / Wnioskodawca", "Inkwizycja z 28 XI 1735")
    ]),
    ("Krzysztof", "Grymek", "", "Kraśnik", "Uczestnik swywolnej kupy bijącej Wojciecha Łakowskiego (1735)", [
        w(335, 1735, "Krzysztof Grymek", "Obwiniony o pobicie", "Protestacja Wojciecha Łakowskiego")
    ]),
    ("Jakub", "Balowski", "Bąkowski?", "Kraśnik", "Świadek w inkwizycji Wojciecha Łakowskiego o bójce Mikołaja Grymka z kowalem (1735)", [
        w(335, 1735, "uczciwy Jakub Balowski [Bąkowski?]", "Świadek", "Inkwizycja z 28 XI 1735"),
        w(336, 1735, "Jakub Balowski", "Świadek", "Dokończenie zeznania o bójce")
    ]),
    ("Bartłomiej", "Baron", "", "Kraśnik", "Drugi świadek potwierdzający zeznanie Jakuba Balowskiego o bójce z kowalem (1735)", [
        w(336, 1735, "Bartłomiej Baron", "Świadek", "Inkwizycja z 28 XI 1735")
    ]),
    ("Marcin", "Daniel", "", "Wilkołaz", "Pracowity ze wsi Wilkołaza dochodzący skradzionych w jarmark św. Franciszka pieniędzy od Pawła Wiatrka (1735)", [
        w(336, 1735, "Pracowity Marcin Daniel ze wsi Wilkołaza", "Powód", "Inkwizycja i sprawa z 28 XI 1735")
    ]),
    ("Grzegorz", "Rycerz", "", "Kraśnik", "Sławetny były wójt kraśnicki zeznający jako świadek w sprawie Marcina Daniela przeciw Pawłowi Wiatrkowi (1735)", [
        w(336, 1735, "Sławetny Grzegorz Rycerz", "Świadek (były wójt)", "Inkwizycja Marcina Daniela")
    ]),
    ("Paweł", "Wiatrek", "", "Kraśnik", "Mieszkaniec Kraśnika pozwany przez Marcina Daniela o kradzież pieniędzy w jarmark św. Franciszka (1735)", [
        w(336, 1735, "uczciwy Paweł Wiatrek", "Pozwany", "Inkwizycja i sprawa z 28 XI 1735")
    ]),
    ("Matyasz", "Jerzyk", "", "Kraśnik", "Gospodarz, w którego domu słyszano rozmowę Pawła Wiatrka o pieniądzach z jarmarku (1735)", [
        w(336, 1735, "Matyasz Jerzyk", "Właściciel domu", "Zeznanie Grzegorza Rycerza")
    ]),
    ("Stanisław", "Konarowski", "", "Kraśnik", "Świadek zeznający na instancję Mikołaja Grymka o bójce z kowalem przy piecu (1735)", [
        w(336, 1735, "uczciwy Stanisław Konarowski", "Świadek", "Inkwizycja Mikołaja Grymka")
    ]),
]

for imie, nazwisko, wariant, miejsce, funkcja, wystapienia in entries:
    merge_or_add(imie, nazwisko, wariant, miejsce, funkcja, wystapienia)

# Przeliczenie lp
for idx, p in enumerate(gen_data, 1):
    p["lp"] = idx

with open("gen_data_j24_part14.json", "w", encoding="utf-8") as f:
    json.dump(gen_data, f, ensure_ascii=False, indent=2)

# Eksport do CSV (UTF-8-SIG, ';', 9 kolumn zgodnie z SKILL.md i wcześniejszymi partiami)
with open("krasnik_j24_slownik_genealogiczny.csv", "w", encoding="utf-8-sig", newline="") as f:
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

print(f"Zapisano gen_data_j24_part14.json ({len(gen_data)} profili) oraz krasnik_j24_slownik_genealogiczny.csv.")
