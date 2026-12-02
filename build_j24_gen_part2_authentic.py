import csv
import json

with open("gen_data_j24_part1.json", "r", encoding="utf-8") as f:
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
        min_rok = years[0] if years else 1757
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
    ("Walenty", "Janaszkowic", "", "Kraśnik", "Wójt kraśnicki (1682)", [
        w(26, 1682, "Sław. P. Walenty Janaszkowic Woyt", "Wójt", "Delegacja na obdukcję Piaseckiego")
    ]),
    ("Sebastian", "Bałusieński", "", "Kraśnik", "Ławnik przysięgły kraśnicki (1682)", [
        w(26, 1682, "Sławetny Sebastian Bałusieński Ławnik", "Ławnik", "Obdukcja ran Piaseckiego")
    ]),
    ("Tomasz", "Paźkiewicz", "", "Kraśnik", "Ławnik przysięgły kraśnicki (1682)", [
        w(26, 1682, "Thomas Paźkiewicz Ławnik", "Ławnik", "Obdukcja ran Piaseckiego")
    ]),
    ("Tomasz", "Piasecki", "Jan?", "Kraśnik", "Poszkodowany w obdukcji ran szyi i rąk (1682)", [
        w(26, 1682, "Faber [lub Jan?] Piasecki", "Poszkodowany", "Obdukcja ran")
    ]),
    ("Tomasz", "Maślanek", "Maślak?", "Kraśnik", "Oskarżony o pobicie Piaseckiego (1682)", [
        w(26, 1682, "Tomasz Maślanek [lub Maślak?]", "Oskarżony", "Obdukcja Piaseckiego")
    ]),
    ("Judka", "Feliks", "", "Kraśnik", "Żyd kraśnicki kwitujący z żoną Mirel Jakuba Lisa z 50 złp (1682)", [
        w(26, 1682, "Pfidus Judaeus Judka Felix", "Kwitujący", "50 złp z komplanacji")
    ]),
    ("Mirel", "Feliks", "Mirianna?", "Kraśnik", "Żydówka, małżonka Judki Feliksa kwitująca 50 złp (1682)", [
        w(26, 1682, "Mirel [lub Mirianna?]", "Kwitująca", "50 złp z komplanacji")
    ]),
    ("Jakub", "Lis", "", "Kraśnik", "Mieszczanin kwitowany z 50 złp przez Judkę Feliksa (1682)", [
        w(26, 1682, "Jacobus Lis", "Kwitowany", "50 złp za ćwierć roli")
    ]),
    ("Katarzyna", "Lis", "", "Kraśnik", "Małżonka Jakuba Lisa kwitowana z 50 złp (1682)", [
        w(26, 1682, "Catharina Consors Jacobi Lis", "Kwitowana", "50 złp")
    ]),
    ("Sebastian", "Kielianka", "", "Kraśnik", "Zmarły posiadacz ćwierci roli Bałajowskiej (wzm. 1682)", [
        w(26, 1682, "nieboszczyk Sebastian Kielianka", "Zmarły", "Ćwierć roli Bałajowskiej")
    ]),
    ("Stanisław", "Szadzik", "", "Kraśnik", "Mąż pozwanej w sprawie wdowy Frissowej (1682)", [
        w(27, 1682, "Stanislaus Szadzik", "Mąż pozwanej", "Odesłanie na Rynek")
    ]),
    ("Stanisław", "Magierowski", "", "Kraśnik", "Strona sporu z braćmi Wardęgami (1682)", [
        w(27, 1682, "Stanislaus Magierowski", "Strona", "Świadectwo Doroty Jajczykowej"),
        w(28, 1682, "Stanislaus Magierowski", "Pozwany", "Sprawa z Wardęgami")
    ]),
    ("Dorota", "Jajczyk", "", "Kraśnik", "Małżonka Sebastiana Jajczyka składająca zeznanie o ogrodzie Wardęgów i Kozłów (1682)", [
        w(27, 1682, "Uczciwa Dorotha Małżonka Sebastiana Jajczyka", "Świadek", "Zeznanie o ogrodzie i roli"),
        w(28, 1682, "Dorota Jajczykowa", "Świadek", "Dokończenie zeznania")
    ]),
    ("Andrzej", "Wardęga", "", "Kraśnik", "Dawny mąż Doroty, wymieniony w zeznaniu o ogrodzie (wzm. 1682)", [
        w(27, 1682, "Andrzej Wardęga", "Zmarły mąż", "Rozliczenie 50 złp")
    ]),
    ("Janowa", "Kozieł", "", "Kraśnik", "Wzmiankowana w zeznaniu Doroty Jajczykowej (1682)", [
        w(27, 1682, "Janowa Kozłowa", "Wzmiankowana", "Spadek po Kozle")
    ]),
    ("Marcin", "Wardęga", "", "Kraśnik", "Wzmiankowany w zeznaniu Doroty Jajczykowej (1682)", [
        w(27, 1682, "Marcin Wardęga", "Wzmiankowany", "Spadek Wardęgów")
    ]),
    ("Józef", "Wardęga", "", "Kraśnik", "Wzmiankowany w zeznaniu Doroty Jajczykowej (1682)", [
        w(27, 1682, "Józef Wardęga", "Wzmiankowany", "Spadek Wardęgów")
    ]),
    ("Wojciech", "Wardęga", "Wardęski", "Kraśnik", "Powód przeciw Stanisławowi Magierowskiemu (1682)", [
        w(28, 1682, "Albertus Wardęski", "Powód", "Dylacja na świadectwo")
    ]),
    ("Jakub", "Wardęga", "Wardęski", "Kraśnik", "Powód przeciw Stanisławowi Magierowskiemu (1682)", [
        w(28, 1682, "Jacobus Wardęski", "Powód", "Dylacja na świadectwo")
    ]),
    ("Sebastian", "Kłobucki", "Kłobuszewski?", "Kraśnik", "Plenipotent w sprawie Jana Grudniewica (1682)", [
        w(28, 1682, "Hnus Sebastianus Kłobucki [lub Kłobuszewski?] Plenipotentiarius", "Plenipotent", "Plenipotencja dla Grudniewica")
    ]),
    ("Jan", "Grudniewicz", "", "Kraśnik", "Strona reprezentowana przez Sebastiana Kłobuckiego (1682)", [
        w(28, 1682, "Joannes Grudniewic", "Strona", "Plenipotencja")
    ]),
    ("Szymon", "Czyrski", "Czyż?", "Kraśnik", "Przysięgły świadek rozmowy na Podwalu o krowie i siodle (1682)", [
        w(28, 1682, "Hnus Simon Czyrski [lub Czyż?]", "Świadek", "Rozmowa na Podwalu")
    ]),
    ("Wojciech", "Kozieł", "", "Kraśnik", "Uczestnik rozmowy na Podwalu o krowie i siodle (1682)", [
        w(28, 1682, "Wojciech Kozieł", "Wzmiankowany", "Sprawa o krowę i siodło")
    ]),
    ("Matyjasz", "Sosnowy", "", "Kraśnik", "Uczestnik rozmowy na Podwalu o krowie i siodle (1682)", [
        w(28, 1682, "Matyjasz Sosnowy", "Wzmiankowany", "Sprawa o krowę i siodło")
    ]),
    ("Kasper", "Świstek", "", "Kraśnik", "Uczestnik rozmowy na Podwalu (1682)", [
        w(28, 1682, "Kasper Świstek", "Wzmiankowany", "Rozmowa na Podwalu")
    ]),
    ("Sebastian", "Sowicki", "Sowiński?", "Kraśnik", "Powód przeciw Stanisławowi Paryce (1682)", [
        w(28, 1682, "Hnus Sebastianus Sowicki [lub Sowiński?]", "Powód", "Dylacja")
    ]),
    ("Stanisław", "Paryka", "Pacyka?", "Kraśnik", "Pozwany przez Sebastiana Sowickiego (1682)", [
        w(28, 1682, "Stanislaus Paryka [lub Pacyka?]", "Pozwany", "Dylacja")
    ]),
    ("Jan", "Szubartowski", "", "Kraśnik", "Mieszczanin i ławnik kraśnicki (1757, 1776)", [
        w(29, 1776, "Jan Szubartowski", "Obwiniony", "Inkwizycja o słody w propinacji"),
        w(49, 1757, "Jan Szubartowski Ławnik", "Ławnik", "Skład sądu ławniczego")
    ]),
    ("Aron", "Cudykiewicz", "", "Kraśnik", "Żyd kraśnicki zeznający w inkwizycji propinacyjnej o 15 korczykach słodu (1776)", [
        w(29, 1776, "Aron Cudykiewicz", "Świadek", "15 korczyków warpania"),
        w(30, 1776, "Aron", "Świadek", "Pożyczka słodu")
    ]),
    ("Antoni", "Boguta", "", "Kraśnik", "Parobek zeznający w inkwizycji propinacyjnej przeciw Szubartowskiemu (1776)", [
        w(29, 1776, "Antoni Boguta Parobek", "Świadek", "Inkwizycja propinacji"),
        w(30, 1776, "Antoni Boguta parobek", "Świadek", "11 korczyków nad mytem")
    ]),
    ("Jura", "Winiarz", "", "Kraśnik", "Żyd kraśnicki zeznający w inkwizycji propinacyjnej o zaginionym worze słodu (1776)", [
        w(29, 1776, "Żyd Jura Winiarz", "Świadek", "Słodownia"),
        w(30, 1776, "Żyd Jura Winiarz", "Świadek", "Wór słodu z winnicy skarbowej")
    ]),
    ("Szymon", "Biedkowski", "Białkowski?", "Kraśnik", "Młynarczyk u Jana Szubartowskiego, świadek w inkwizycji (1776)", [
        w(29, 1776, "Szymon Biedkowski [lub Białkowski?] młynarczyk", "Młynarczyk / Świadek", "Inkwizycja propinacyjna")
    ]),
    ("Stanisław", "Bogdanowski", "Bogdański?", "Kraśnik", "Komornik u Jana Szubartowskiego, świadek w inkwizycji (1776)", [
        w(29, 1776, "Stanisław Bogdanowski [lub Bogdański?] komornik", "Komornik / Świadek", "Inkwizycja propinacyjna")
    ]),
    ("Florian Junosza", "Drewnowski", "", "Warszawa (gród)", "Podczaszy łomżyński, sekretarz konfederacji generalnej i sejmu oblatujący konstytucję 1775 r.", [
        w(31, 1775, "Magnificus Dnus Florianus Junosza Drewnowski Secretarius", "Sekretarz Sejmu", "Oblata konstytucji Podymne Generalne")
    ]),
    ("Wojciech", "Rutkowski", "", "Kraśnik", "Cieśla gościnny poszkodowany w obdukcji ran głowy i rąk (1757)", [
        w(37, 1757, "Woyciech Rutkowski Cieśla gościnny", "Cieśla / Poszkodowany", "Obdukcja ran")
    ]),
    ("Mikołaj", "Synow", "Synowski?", "Kraśnik", "Oskarżony o pobicie cieśli Rutkowskiego i Karoka oraz najście na Zelmana Moskowicza (1757)", [
        w(37, 1757, "Sławet. Mikołay Synow [lub Synowski?]", "Oskarżony", "Pobicie Rutkowskiego"),
        w(38, 1757, "Sławet. Mikołay Synow", "Oskarżony", "Pobicie Karoka i najście na Moskowicza")
    ]),
    ("Maciej", "Karok", "", "Opatów / Kraśnik", "Cieśla z Opatowa poszkodowany w obdukcji ran głowy i ręki (1757)", [
        w(38, 1757, "Macyiey Karok Cieśla z Opatowa", "Cieśla / Poszkodowany", "Obdukcja ran")
    ]),
    ("Zelman", "Moskowicz", "", "Kraśnik", "Żyd kraśnicki poszkodowany zbrojnym najściem na arendowany dom i rabunkiem cyny (1757)", [
        w(38, 1757, "Niewierny Zelman Moskowicz obywatel kraśnicki", "Protestujący", "Najście i rabunek cyny"),
        w(39, 1757, "Zelman Moskowicz", "Protestujący", "4 półmiski i 4 garce cynowe")
    ]),
    ("Andrzej", "Łonart", "Konart?", "Kraśnik", "Syn Jana Łonarta oskarżony o najście na dom Zelmana Moskowicza (1757)", [
        w(38, 1757, "Andrzey Łonart [lub Konart?]", "Oskarżony", "Najście na Zelmana Moskowicza")
    ]),
    ("Jędrzej", "Łonart", "Konart?", "Kraśnik", "Syn Jana Łonarta oskarżony o najście na dom Zelmana Moskowicza (1757)", [
        w(38, 1757, "Jędrzey Łonart [lub Konart?]", "Oskarżony", "Najście na Zelmana Moskowicza")
    ]),
    ("Maciej", "Łonart", "Konart?", "Kraśnik", "Syn Jana Łonarta oskarżony o najście na dom Zelmana Moskowicza (1757)", [
        w(38, 1757, "Macyiey Łonart [lub Konart?]", "Oskarżony", "Najście na Zelmana Moskowicza")
    ]),
    ("Jan", "Łonart", "Konart?", "Kraśnik", "Ojciec braci Łonartów (wzm. 1757)", [
        w(38, 1757, "Jan Łonart [lub Konart?]", "Ojciec oskarżonych", "Najście na Zelmana Moskowicza")
    ]),
    ("Szymon", "Nowacki", "", "Kraśnik", "Mieszczanin kraśnicki w sporze o pobicie i zniewagę malarzy Dereszowskiego i Sowińskiego (1757)", [
        w(39, 1757, "uczciwy Szymon Nowacki", "Poszkodowany", "Obdukcja ran"),
        w(40, 1757, "uczciwy Szymon Nowacki młody", "Oskarżony", "Kontrmanifestacja Szafrańskiego"),
        w(45, 1757, "Szymon nowacki (znak krzyża +)", "Przepraszający", "Ugoda z malarzami (12 grzywien wadium)"),
        w(48, 1757, "Szymon Nowacki", "Pozwany", "Dylacja")
    ]),
    ("Walenty", "Szafrański", "", "Kraśnik", "Uczciwy mieszczanin w sporze z Szymonem Nowackim (1757)", [
        w(39, 1757, "uczciwy Walenty Szafrański", "Oskarżony", "Obdukcja Nowackiego"),
        w(40, 1757, "uczciwy Walenty Szafrański młody", "Protestujący", "Manifestacja przeciw Nowackiemu")
    ]),
    ("Stanisław", "Przybyszowski", "Przybyłowski?, Przybyłowicz?", "Kraśnik", "Burmistrz i ławnik kraśnicki (1757)", [
        w(39, 1757, "Sławetny Stanisław Przybyszowski [lub Przybyłowski?]", "Poszkodowany", "Obdukcja ran"),
        w(40, 1757, "Stanisław Przybyszowski", "Poszkodowany", "Pobicie laską"),
        w(45, 1757, "Stanisław Przybyłowicz Burmistrz Kraś.", "Burmistrz", "Ugoda malarzy"),
        w(49, 1757, "Stanisław Przybyszowski Ławnik", "Ławnik", "Skład sądu")
    ]),
    ("Szymon", "Kańciarz", "Kanciarz?", "Kraśnik", "Sławetny mieszczanin i ławnik kraśnicki (1757)", [
        w(40, 1757, "Sławet. Szymon Kańciarz [lub Kanciarz?]", "Oskarżony", "Pobicie Przybyszowskiego"),
        w(49, 1757, "Szymon Kańciarz Ławnik", "Ławnik", "Skład sądu")
    ]),
    ("Grzegorz", "Pilaszkiewicz", "Relaszkiewicz?", "Kraśnik", "Sławetny rajca i ławnik pobity i związany przez własnych synów (1757–1758)", [
        w(41, 1758, "Sławet. Grzegorz Pilaszkiewicz [lub Relaszkiewicz?]", "Poszkodowany", "Pobicie i związanie przez synów"),
        w(49, 1757, "Grzegorz Pilaszkiewicz Ławnik", "Ławnik", "Skład sądu")
    ]),
    ("Tomasz", "Pilaszkiewicz", "", "Kraśnik", "Najstarszy syn Grzegorza Pilaszkiewicza oskarżony o pobicie ojca (1758)", [
        w(41, 1758, "Tomasz syn naystarszy Pilaszkiewicz", "Oskarżony", "Pobicie i związanie ojca")
    ]),
    ("Stanisław", "Pilaszkiewicz", "", "Kraśnik", "Syn Grzegorza Pilaszkiewicza oskarżony o pobicie ojca (1758)", [
        w(41, 1758, "Stanisław Pilaszkiewicz", "Oskarżony", "Pobicie ojca")
    ]),
    ("Wawrzyniec", "Pilaszkiewicz", "", "Kraśnik", "Syn Grzegorza Pilaszkiewicza oskarżony o pobicie ojca (1758)", [
        w(41, 1758, "Wawrzyniec Pilaszkiewicz", "Oskarżony", "Pobicie ojca")
    ]),
    ("Michał", "Korycki", "Koszycki?", "Kraśnik", "Rajca i wójt kraśnicki (1757–1758)", [
        w(41, 1758, "Michał Korycki [lub Koszycki?] racny sławetny", "Rajca", "Obdukcja Grzegorza Pilaszkiewicza"),
        w(49, 1757, "Sławet. Michał Korycki Woyt", "Wójt", "Skład sądu")
    ]),
    ("Antoni", "Suleżyński", "Suleżycki?", "Kraśnik", "Rajca, pisarz przysięgły i ławnik kraśnicki (1757–1758)", [
        w(41, 1758, "Antoni Suleżyński [lub Suleżycki?] pisarz przys.", "Rajca / Pisarz", "Obdukcja Pilaszkiewicza"),
        w(49, 1757, "Antoni Suleżyński Ławnik", "Ławnik", "Skład sądu")
    ]),
    ("Jan", "Barankiewicz", "", "Kraśnik", "Ławnik przysięgły kraśnicki (1758)", [
        w(41, 1758, "Jan Barankiewicz Ławnik", "Ławnik", "Obdukcja Pilaszkiewicza")
    ]),
    ("Jędrzejowa", "Bogucka", "Boguczka", "Kraśnik", "Wdowa poszkodowana pobiciem i wyrwaniem kołtuna (1758)", [
        w(42, 1758, "uczciwa Jędrzejowa Boguczka wdowa", "Powódka", "3 grzywny za wyrwanie kołtuna")
    ]),
    ("Aleksandrowa", "Baiatska", "Białecka?", "Kraśnik", "Mieszczka skazana za pobicie Jędrzejowej Boguckiej i wyrwanie kołtuna (1758)", [
        w(42, 1758, "uczciwa Alexandrowa Baiatska [lub Białecka?]", "Pozwana / Skazana", "3 grzywny i więzienie")
    ]),
    ("Abram", "Bogatz", "Bogacz?", "Kraśnik", "Żyd kraśnicki procesujący się z Teresą Kacprową o fartuch (1758)", [
        w(42, 1758, "Abram Bogatz [lub Bogacz?]", "Powód", "Sprawa o fartuch")
    ]),
    ("Teresa", "Kacprowa", "", "Kraśnik", "Pozwana przez Abrama Bogatza o fartuch (1758)", [
        w(42, 1758, "uczciwa Teressa Kacprowa", "Pozwana", "Sprawa o fartuch")
    ]),
    ("Józef", "Dereszowski", "", "Opatów / Kraśnik", "Urodzony magister kunsztu malarskiego z Opatowa działający w Kraśniku (1757)", [
        w(43, 1757, "Magister artis Liberalis malarz z Opatowa", "Mistrz malarski / Protestujący", "Obrona honoru"),
        w(45, 1757, "Urodzony Józef Dereszowskij magister malarski", "Mistrz malarski", "Ugoda z Szymonem Nowackim"),
        w(48, 1757, "Urodzony Józef Dereszowski", "Powód", "Dylacja")
    ]),
    ("Andrzej", "Owczarek", "", "Kraśnik", "Przedmieszczanin czyniący areszt na braci Wawrzyńca i Marcina (1757)", [
        w(43, 1757, "uczciwy Andrzej Owczarek Przed. Kraśn.", "Aresztujący", "Areszt w sprawie komplanacji")
    ]),
    ("Wawrzyniec", "Owczarek", "", "Kraśnik", "Brat Andrzeja Owczarka objęty aresztem (1757)", [
        w(43, 1757, "Wawrzyniec brat Owczarka", "Strona", "Areszt braterski")
    ]),
    ("Marcin", "Owczarek", "", "Kraśnik", "Brat Andrzeja Owczarka objęty aresztem (1757)", [
        w(43, 1757, "uczciwy Marcin brat", "Pozwany", "Areszt braterski")
    ]),
    ("Marcin", "Morel", "", "Kraśnik", "Mieszczanin skazany kondemnatą w sprawie Samuela Koseckiego (1757)", [
        w(44, 1757, "Sławet. Marcin Morel", "Pozwany (kondemnata)", "Grzywny i dzień wieży")
    ]),
    ("Walenty", "Jorgiel", "Gorgiel?", "Kraśnik", "Mieszczanin skazany kondemnatą w sprawie Samuela Koseckiego (1757)", [
        w(44, 1757, "uczciwy Walenty Jorgiel [lub Gorgiel?]", "Pozwany (kondemnata)", "Grzywny i dzień wieży")
    ]),
    ("Samuel", "Kosecki", "Kostecki?", "Kraśnik (okolice)", "Urodzony powód w sprawie o pobicie przeciw Morelowi i Jorgielowi (1757)", [
        w(44, 1757, "Jgomć P. Samuel Kosecki [lub Kostecki?]", "Powód", "Kondemnata za pobicie")
    ]),
    ("Michał", "Posuniak", "", "Kraśnik", "Magister kunsztu szewskiego skazany za nieposłuszeństwo prawu (1757)", [
        w(44, 1757, "uczciwy Michał Posuniak magister szewski", "Mistrz szewski / Skazany", "Grzywny i dzień wieży")
    ]),
    ("Wojciech", "Kmita", "", "Kraśnik", "Magister kunsztu szewskiego skazany za nieposłuszeństwo prawu (1757)", [
        w(44, 1757, "Woyciech Kmita magister szewski", "Mistrz szewski / Skazany", "Grzywny i dzień wieży")
    ]),
    ("Franciszek", "Sowiński", "", "Kraśnik", "Urodzony towarzysz kunsztu malarskiego podpisujący ugodę z Nowackim (1757)", [
        w(45, 1757, "Urodzony Franciszek Sowienskii Towarzysz malarski", "Towarzysz malarski", "Ugoda z Nowackim"),
        w(48, 1757, "Franciszek Sowiński", "Powód", "Dylacja")
    ]),
    ("Łukasz", "Szukański", "", "Kraśnik", "Prezydent i ławnik kraśnicki (1757)", [
        w(45, 1757, "Sławet. Pan Łukasz Szukański Prezydent Kraś.", "Prezydent", "Ugoda malarzy"),
        w(49, 1757, "Łukasz Szukański Ławnik", "Ławnik", "Skład sądu")
    ]),
    ("Piotr", "Kielianek", "", "Kraśnik", "Przedmieszczanin kraśnicki poszkodowany w obdukcji ran (1757)", [
        w(45, 1757, "uczciwy Piotr Kielianek Przed. Kraś.", "Poszkodowany", "Obdukcja ran")
    ]),
    ("Wawrzyniec", "Królikiewicz", "Królik", "Józefów", "Sitarz i posesor z miasta Józefowa pobity przez Franciszka Barankiewicza (1757)", [
        w(46, 1757, "uczciwy Wawrzyniec Królikiewicz młodzian z Józefowa", "Sitarz / Protestujący", "Sprzedaż przetaka i sita"),
        w(47, 1757, "Wawrzyniec Królikiewicz", "Protestujący", "Napaść przed kościołem św. Ducha"),
        w(48, 1757, "Wawrzyniec Królik Sitarz józefowski", "Powód", "Wyrok: 5 grzywien"),
        w(49, 1757, "Wawrzyniec Królik sitarz z Józefowa", "Powód", "Apelacja Barankiewicza")
    ]),
    ("Franciszek", "Barankiewicz", "", "Kraśnik", "Ławnik kraśnicki skazany za pobicie sitarza z Józefowa, apelujący do Trybunału Zamojskiego (1757)", [
        w(46, 1757, "Sławet. Franciszek Barankiewicz ławnik kraś.", "Ławnik / Oskarżony", "Protestacja Królikiewicza"),
        w(47, 1757, "Franciszek Barankiewicz", "Oskarżony", "Napaść przed kościołem św. Ducha"),
        w(48, 1757, "Sławet. Franciszek Barankiewicz", "Pozwany / Skazany", "5 grzywien sądowi i 5 aktorowi"),
        w(49, 1757, "Sławet. Franciszek Barankiewicz Ław. Kraś.", "Apelujący / Protestujący", "Apelacja do Trybunału Zamojskiego"),
        w(50, 1757, "Franciszek Barankiewicz", "Protestujący", "Dokończenie protestacji")
    ]),
    ("Wojciech", "Potokowicz", "Potokowicki?", "Kraśnik", "Sławetny mieszczanin wymuszający zakup przetaka od sitarza z Józefowa (1757)", [
        w(46, 1757, "Sławet. Woyciech Potokowicz [lub Potokowicki?]", "Wzmiankowany", "Wymuszenie sprzedaży przetaka"),
        w(47, 1757, "Woyciech Potokowic", "Wzmiankowany", "Przetak i sito"),
        w(48, 1757, "Sławet. Woyciech Potokowicz", "Wzmiankowany", "Wyrok sądu")
    ]),
    ("Szymon", "Kruszowski", "Kruczkowski?", "Kraśnik", "Ławnik kraśnicki zapraszający sitarza Królikiewicza na obiad (1757)", [
        w(47, 1757, "Sławet. Szymon Kruszowski [lub Kruczkowski?] Ławnik Kraś.", "Ławnik", "Świadek tła zajścia")
    ]),
    ("Antoni", "Pilaszkiewicz", "", "Kraśnik", "Ławnik kraśnicki zasiadający w sprawie sitarza z Józefowa (1757)", [
        w(49, 1757, "Antoni Pilaszkiewicz Ławnik", "Ławnik", "Skład sądu")
    ]),
    ("Wojciech", "Baś", "Bąk?", "Kraśnik", "Powód przeciw Mikołajowi Kańce o bezprawne zaoranie pola (1757)", [
        w(50, 1757, "uczciwy Woyciech Baś [lub Bąk?]", "Powód", "Zwrot kóp zboża")
    ]),
    ("Mikołaj", "Kańka", "Kanka?", "Kraśnik", "Skazany na grzywnę i wieżę za bezprawne zaoranie pola Wojciecha Basia (1757)", [
        w(50, 1757, "uczciwy Mikołay Kańka [lub Kanka?]", "Pozwany / Skazany", "1 grzywna i wieża")
    ]),
]

for imie, nazwisko, wariant, miejsce, funkcja, wyst in entries:
    merge_or_add(imie, nazwisko, wariant, miejsce, funkcja, wyst)

with open("gen_data_j24_part2.json", "w", encoding="utf-8") as f:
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

print(f"Zapisano gen_data_j24_part2.json ({len(gen_data)} profili) i CSV.")
