# -*- coding: utf-8 -*-
import json
import csv

with open("gen_data_j21_part18.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("main_data_j21_part19.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

scan_meta = {s["nr_skanu"]: s for s in main_data}

def find_profile(nazwisko, imie, miejsce=None):
    for p in gen_data:
        if p["nazwisko"] == nazwisko and p["imie"] == imie:
            if miejsce is None or p["miejsce"] == miejsce:
                return p
    return None

def add_mention(nazwisko, imie, miejsce, funkcja, skan, rola, szczegoly, wariant=None):
    p = find_profile(nazwisko, imie, miejsce)
    if p is None:
        matches = [x for x in gen_data if x["nazwisko"] == nazwisko and x["imie"] == imie]
        if len(matches) == 1:
            p = matches[0]
    rok_str = str(scan_meta[skan]["data_rok"])
    if p is None:
        p = {
            "lp": len(gen_data) + 1,
            "nazwisko": nazwisko,
            "imie": imie,
            "miejsce": miejsce,
            "funkcja": funkcja,
            "wariant_nazwiska": wariant or "",
            "skany_list": [],
            "skany_roboczo": "",
            "min_rok": int(rok_str[:4]) if rok_str[:4].isdigit() else 1683,
            "zakres_lat": rok_str,
            "liczba_wystapien": 0,
            "wystapienia": [],
            "notatka_biograficzna": ""
        }
        gen_data.append(p)
    else:
        if funkcja and funkcja not in p["funkcja"]:
            p["funkcja"] = f"{p['funkcja']}; {funkcja}" if p["funkcja"] else funkcja
        if wariant:
            existing_vars = [v.strip() for v in (p.get("wariant_nazwiska") or "").split(",") if v.strip()]
            for v in [x.strip() for x in wariant.split(",") if x.strip()]:
                if v not in existing_vars:
                    existing_vars.append(v)
            p["wariant_nazwiska"] = ", ".join(existing_vars)

    if skan not in p["skany_list"]:
        p["skany_list"].append(skan)
        p["skany_list"].sort()

    zapis_oryg = f"{imie} {nazwisko}" if imie and not imie.startswith("[") else nazwisko
    if not any(w["skan"] == skan and w["rola"] == rola and w.get("kwota_ctx") == szczegoly for w in p["wystapienia"]):
        p["wystapienia"].append({
            "skan": skan,
            "rok": rok_str,
            "zapis_oryginalny": zapis_oryg,
            "rola": rola,
            "kwota_ctx": szczegoly
        })

# Skan 451
add_mention("Borkowski", "Stanisław Dunin", "Kraśnik / Połaniec", "Kasztelan Połaniecki", 451, "Sędzia apelacyjny", "Aprobata dekretu opolskiego i zgoda na uwolnienie Szymona Diaka", wariant="Sutaniecki [Połanieckiego?]")
add_mention("Diak", "Szymon", "Opole", "Obwiniony (o czary)", 451, "Obwiniony", "Przewieziony do więzienia w Kraśniku; dopuszczony do przysięgi oczyszczającej")
add_mention("Diakowa", "Zofia", "Opole", "Obwiniona (o czary) / Zmarła", 451, "Zmarła w więzieniu", "Zmarła w więzieniu kraśnickim przed egzekucją dekretu")
add_mention("Skokowska", "Elżbieta", "Opole [?]", "Powódka (wdowa)", 451, "Powódka", "Odstąpiła od konwikcji Szymona Diaka")
add_mention("Skokowski", "Jan", "Opole [?]", "Pan / Zmarły", 451, "Wzmiankowany (zmarły)", "Mąż Elżbiety Skokowskiej, w sprawie o śmierć z czarów")

# Skan 452
add_mention("Diak", "Szymon", "Opole", "Obwiniony (o czary)", 452, "Zeznający", "Zeznanie o zabobonnych modlitwach żony Zofii w kościele")
add_mention("Diakowa", "Zofia", "Opole", "Zmarła", 452, "Wzmiankowana (zmarła)", "Praktyki zabobonne przeciw Skokowskiemu i Wilkowskiemu")
add_mention("Skokowski", "Jan", "Opole [?]", "Pan / Zmarły", 452, "Wzmiankowany (zmarły)", "Przedmiot zabobonnych modlitw")

# Skan 453
add_mention("Diak", "Szymon", "Opole", "Obwiniony (o czary)", 453, "Zeznający / Przysięgający", "Zeznanie o czarach z mlekiem i dopuszczenie do przysięgi oczyszczającej")
add_mention("Diakowa", "Zofia", "Opole", "Zmarła", 453, "Wzmiankowana (zmarła)", "Oskarżona o czary przeciw Skokowskiemu")
add_mention("Skokowska", "Elżbieta", "Opole [?]", "Powódka", 453, "Wzmiankowana", "Miała oferować 3 złp za odczynienie uroku")
add_mention("Skokowski", "Jan", "Opole [?]", "Pan / Zmarły", 453, "Wzmiankowany (zmarły)", "Zmarły na suchoty")

# Skan 454
add_mention("Diak", "Szymon", "Opole", "Obwiniony / Uwolniony", 454, "Uwolniony (po przysiędze)", "Złożenie przysięgi evasionis i de non laedendo (17 VIII 1683)")
add_mention("Skokowska", "Elżbieta", "Opole [?]", "Powódka", 454, "Powódka", "Odstąpienie od kary śmierci dla Diaka")
add_mention("Borkowski", "Stanisław Dunin", "Kraśnik / Połaniec", "Kasztelan Połaniecki", 454, "Wzmiankowany", "Deklaracja listowna o uwolnieniu Diaka", wariant="Sutaniecki [Połanieckiego?]")

# Skan 455
add_mention("Psikit", "Maciej", "Kraśnik / Urzędów", "Uczciwy / Mieszczanin (Instygator)", 455, "Instygator aresztu", "Areszt na półćwierci roli Psikitowskiej w Zarzeczu", wariant="Pszkiet [?]")
add_mention("Kilianek", "Wawrzyniec", "Kraśnik", "Uczciwy / Pozwany", 455, "Pozwany", "Areszt zbiorów z półćwierci Psikitowskiej", wariant="Kilian")
add_mention("Dębnicki", "Jan", "Kraśnik", "Woźny przysięgły", 455, "Woźny (Relator)", "Relacja z założenia aresztu na roli Psikitowskiej (18 VIII 1683)")

# Skan 456
add_mention("Dębnicki", "Jan", "Kraśnik", "Woźny przysięgły", 456, "Woźny (Relator)", "Dokończenie relacji o areszcie roli Psikitowskiej")
add_mention("Kilianek", "Wawrzyniec", "Kraśnik", "Uczciwy / Pozwany", 456, "Pozwany", "Posiadacz półćwierci Psikitowskiej", wariant="Kilian")
add_mention("Psikit", "Maciej", "Kraśnik / Urzędów", "Instygator", 456, "Instygator", "Spór o półćwierć Psikitowską", wariant="Pszkiet [?]")
add_mention("Nawoyski", "Wojciech", "Sienadowska [Strzadowska / Szenadowska?]", "Uczciwy / Poddany / Powód", 456, "Powód", "Pozew przeciw Mikołajowi Kuczmańskiemu i żonie o 3-letnie współżycie")
add_mention("Kuczmański", "Mikołaj", "Kraśnik", "Uczciwy / Mieszkaniec / Pozwany", 456, "Pozwany", "Współżycie z żoną Wojciecha Nawoyskiego")
add_mention("Nawoyska", "Wojciechowa", "Sienadowska [Strzadowska / Szenadowska?]", "Pozwana (małżonka)", 456, "Pozwana", "Przyznanie do ślubu z Wojciechem Nawoyskim")

# Skan 457
add_mention("Nawoyski", "Wojciech", "Sienadowska [Strzadowska / Szenadowska?]", "Powód", 457, "Powód", "Replika o niewoli i powrocie do żony")
add_mention("Kuczmański", "Mikołaj", "Kraśnik", "Pozwany", 457, "Pozwany", "Dekret nakazujący rozłączenie z żoną powoda")
add_mention("Nawoyska", "Wojciechowa", "Sienadowska [Strzadowska / Szenadowska?]", "Pozwana (małżonka)", 457, "Pozwana", "Nakaz powrotu do ślubnego męża")

# Skan 458
add_mention("Butka", "Wojciech", "Kraśnik", "Uczciwy / Sprzedający", 458, "Sprzedający", "Sprzedaż ogrodu ojczystego na Podzamczu za 15 złp")
add_mention("Rymarczyk", "Marcin", "Kraśnik", "Uczciwy / Przedmieszczanin / Kupujący", 458, "Kupujący", "Kupno ogrodu na Podzamczu za 15 złp")
add_mention("Sitarski", "Marcin", "Kraśnik", "Sławetny / Sąsiad", 458, "Sąsiad (granica)", "Miedza przy ogrodzie na Podzamczu")

# Skan 459
add_mention("Grymuszka", "Stanisław", "Kraśnik", "Burmistrz / Opiekun", 459, "Opiekun (Sprzedający)", "Targ opiekunów o ćwierć roli po zm. Janie Sułce za 70 złp", wariant="Grymuza")
add_mention("Troyczak", "Krzysztof", "Kraśnik", "Wójt przedmieszczan / Opiekun", 459, "Opiekun (Sprzedający)", "Targ o ćwierć Sułczyńską", wariant="Troycak")
add_mention("Sułka", "Jan", "Kraśnik", "Zmarły", 459, "Wzmiankowany (zmarły)", "Po nim ćwierć roli Sułczyńska")
add_mention("Sułka", "Grzegorz", "Kraśnik", "Uczciwy / Sukcesor", 459, "Wzmiankowany (sukcesor)", "Syn Jana Sułki nieobecny w Kraśniku")
add_mention("Piotrowczyk", "Wawrzyniec", "Kraśnik", "Uczciwy / Przedmieszczanin / Kupujący", 459, "Kupujący", "Kupno ćwierci Sułczyńskiej za 70 złp")

# Skan 460
add_mention("Jajczyk", "Tomasz", "Kraśnik", "Powód", 460, "Powód", "Skarga na Wawrzyńca Piotrowskiego o niezagrodzenie zagrody i szkodę (1684)")
add_mention("Piotrowski", "Wawrzyniec", "Kraśnik", "Pozwany", 460, "Pozwany", "Nakaz zagrodzenia zagrody i oddania kosztów")
add_mention("Smoczek", "Jan", "Kraśnik", "Niestawający (Contumax)", 460, "Contumax", "Niestawiennictwo w terminie Jajczykowym")
add_mention("Nawrocki", "Stanisław", "Kraśnik", "Strona", 460, "Strona", "Dylacja w sprawie z Pielatkowskim [Prolatkowskim?] i Pieleskowicem (31 VII 1684)")

# Skan 461
add_mention("Nawrocki", "Stanisław", "Kraśnik", "Powód", 461, "Powód", "Skarga na Michała Pietrowskiego o podkupienie wieprza")
add_mention("Pietrowski", "Michał", "Kraśnik", "Pozwany", 461, "Pozwany (Skazany)", "Kara grzywny na szpital i 3 dni więzienia za podkupienie wieprza")
add_mention("Jajczyk", "Tomasz", "Kraśnik", "Powód", 461, "Powód", "Dekret wykonawczy przeciw Wawrzyńcowi Piotrowskiemu")
add_mention("Piotrowski", "Wawrzyniec", "Kraśnik", "Pozwany", 461, "Pozwany", "Nakaz zagrodzenia pod groźbą więzienia")

# Skan 462
add_mention("Chudzik", "Wojciech", "Kraśnik", "Powód", 462, "Powód", "Spór z Tomaszem Zdebikiem o ćwierć roli Zdebiowskiej na Zarzeczu")
add_mention("Zdebik", "Tomasz", "Kraśnik", "Pozwany / Sukcesor", 462, "Pozwany", "Taksacja ćwierci Zdebiowskiej na 80 złp (w tym 50 złp wyderkaufu Bractwa)", wariant="Zdebrowska [?], Zdebiowska [?]")
add_mention("Konkowski", "Paweł", "Kraśnik", "Sławetny / Podwójci", 462, "Taksator (Podwójci)", "Taksacja ćwierci Zdebiowskiej")
add_mention("Małachowicz", "Sebastian", "Kraśnik", "Sławetny / Ławnik", 462, "Taksator (Ławnik)", "Taksacja ćwierci Zdebiowskiej", wariant="Małaszowicz [?]")
add_mention("Grymuza", "Jan", "Kraśnik", "Sławetny / Ławnik", 462, "Taksator (Ławnik)", "Taksacja ćwierci Zdebiowskiej")
add_mention("Łogakowski", "Jan", "Kraśnik", "Sławetny / Pisarz przysięgły", 462, "Taksator (Pisarz)", "Taksacja ćwierci Zdebiowskiej", wariant="Łozański [?], Pogakowski [?]")
add_mention("Lis", "Jakub", "Kraśnik (Przedmieście)", "Uczciwy / Przedmieszczanin / Taksator", 462, "Taksator", "Wycena gruntu Zdebiowskiego")
add_mention("Siatka", "Jan", "Kraśnik", "Uczciwy / Przedmieszczanin / Taksator", 462, "Taksator", "Wycena gruntu Zdebiowskiego", wariant="Skatka [?]")
add_mention("Łanek", "Jan", "Kraśnik", "Sąsiad", 462, "Sąsiad (granica)", "Miedza przy ćwierci Zdebiowskiej na Zarzeczu", wariant="Łonek [?], Janek [?]")
add_mention("Łęgka", "Grzegorz", "Kraśnik", "Zmarły / Sąsiad", 462, "Sąsiad (zmarły)", "Miedza przy ćwierci Zdebiowskiej na Zarzeczu", wariant="Łęcka [?]")
add_mention("Zdebikowa", "Katarzyna", "Kraśnik", "Wdowa po Tomaszu Zdebiku / Dziedziczka", 462, "Dziedziczka (Wdowa)", "Redukcja taksacji na 80 złp i rozporządzenie działem dzieci")
add_mention("Zdebik", "Wojciech", "Kraśnik", "Zmarły", 462, "Wzmiankowany (zmarły)", "Wzmiankowany przy prawach spadkowych dzieci Zdebików")

# Skan 463
add_mention("Zdebik", "Tomasz", "Kraśnik", "Sukcesor", 463, "Zgadzający się", "Zgoda na taksację i spłatę Wojciecha Chudzika (24 IV 1684)")
add_mention("Chudzik", "Wojciech", "Kraśnik", "Spłacany", 463, "Wzmiankowany", "Spłata za część jego żony z ćwierci Zdebiowskiej")
add_mention("Pielaszkiewicz", "Maciej", "Kraśnik", "Burmistrz / Submittent", 463, "Submittent", "Submisja dla Jana Zdankowica na św. Michał 1684 r. z dekretu z 16 I 1682 r.", wariant="Pilaszkowic, Pilaszkowicz")
add_mention("Chmielowski", "Wojciech", "Kraśnik / Chmielów", "Sławetny / Burmistrz / Plenipotent", 463, "Plenipotent", "Plenipotent Jana Zdankowica przy submisji Pilaszkowica")
add_mention("Zdankowic", "Jan", "Chmielów", "Uczciwy / Mieszczanin chmielowski / Wierzyciel", 463, "Wierzyciel", "Odbiorca submisji Macieja Pilaszkowica")
add_mention("Grudniewic", "Jan", "Kraśnik", "Dłużnik główny", 463, "Wzmiankowany", "Za niego Pilaszkowic przyjął sumę na siebie", wariant="Grudniewicz")

# Skan 464
add_mention("Pielaszkiewicz", "Maciej", "Kraśnik", "Prokonsul / Pozwany", 464, "Wzmiankowany / Strona", "Zeznanie o znoszeniu drzewa z domu; prolongata sprawy z Nawrockim (24 III 1684)", wariant="Pilaszkowic, Pilaszkowicz")
add_mention("Nawrocki", "Stanisław", "Kraśnik", "Stary burmistrz", 464, "Strona", "Prolongata dylacji w sprawie z Maciejem Pilaszkowicem")
add_mention("Biernatek", "Maciej", "Kraśnik", "Uczciwy / Powód", 464, "Powód", "Skarga na Tomasza Starybracika o zabranie drzewa na stodołę", wariant="Biernatok")
add_mention("Starybracik", "Tomasz", "Kraśnik", "Pozwany", 464, "Pozwany", "Oskarżony o zabranie drzewa Maciejowi Biernatokowi")

# Skan 465
add_mention("Biernatek", "Maciej", "Kraśnik", "Powód", 465, "Powód", "Dylacja na dowód przeciw Tomaszowi Starybracikowi", wariant="Biernatok")
add_mention("Starybracik", "Tomasz", "Kraśnik", "Pozwany", 465, "Pozwany", "Zaprzeczenie skardze Biernatoka")
add_mention("Piotrowczyk", "Wawrzyniec", "Kraśnik", "Uczciwy / Powód", 465, "Powód", "Skarga na Jana Jasiowica o 42 złp za woły (14 IV 1684)")
add_mention("Jasiowic", "Jan", "Kraśnik", "Uczciwy / Pozwany", 465, "Pozwany", "Dług 42 złp za kupione woły")

# Skan 466
add_mention("Paczanowski", "Łukasz", "Kraśnik", "Zmarły", 466, "Wzmiankowany (zmarły)", "Deklaracja o braku pokrewieństwa i prawa do cesji", wariant="Pęczanowski [?]")
add_mention("Gurski", "Grzegorz", "Kraśnik", "Sławetny / Mieszczanin / Powód", 466, "Powód (1)", "Skarga z Janem Pękajem na Macieja Pilaszkowica o szkody z poręczenia (15 III 1684)", wariant="Surski [?]")
add_mention("Pękaj", "Jan", "Chmielów", "Sławetny / Mieszczanin chmielowski / Powód", 466, "Powód (2)", "Skarga z Grzegorzem Gurskim na Macieja Pilaszkowica", wariant="Pekay, Zękaj [?]")
add_mention("Pielaszkiewicz", "Maciej", "Kraśnik", "Sławetny / Rajca / Pozwany", 466, "Pozwany", "Spór z poręczycielami o areszt i grabież w Chmielowie", wariant="Pilaszkowic, Pilaszkowicz")
add_mention("Zdankowic", "Maciej", "Chmielów", "Uczciwy / Mieszczanin chmielowski", 466, "Wzmiankowany", "Aresztował Pilaszkowica i pograbił rękojemców w Chmielowie", wariant="Zdankowicz")

# Skan 467
add_mention("Pielaszkiewicz", "Maciej", "Kraśnik", "Pozwany", 467, "Pozwany (Obrona)", "Obrona przed zarzutami Gurskiego i Pękaja", wariant="Pilaszkowic, Pilaszkowicz")
add_mention("Zdankowic", "Jan", "Chmielów", "Wzmiankowany", 467, "Wzmiankowany", "Dokonał aresztu w Chmielowie")
add_mention("Grudniewic", "Jan", "Kraśnik", "Pryncypał", 467, "Wzmiankowany", "Pryncypał, którego miał stawić Pilaszkowic do 12 niedziel", wariant="Gniewicz [?], Grudniewicz")
add_mention("Gurski", "Grzegorz", "Kraśnik", "Powód", 467, "Powód", "Poręczyciel w Chmielowie", wariant="Surski [?]")
add_mention("Pękaj", "Jan", "Chmielów", "Powód", 467, "Powód", "Poręczyciel w Chmielowie", wariant="Pekay, Zękaj [?]")

# Skan 468
add_mention("Pielaszkiewicz", "Maciej", "Kraśnik", "Pozwany", 468, "Pozwany", "Zarzut bezprawnych represaliów przeciw Zdankowicowi", wariant="Pilaszkowic, Pilaszkowicz")
add_mention("Zdankowic", "Jan", "Chmielów", "Wzmiankowany", 468, "Wzmiankowany", "Miał odebrać 30 złp w Lublinie i dokonać bezprawnej grabieży")
add_mention("Grudniewic", "Jan", "Kraśnik", "Wzmiankowany", 468, "Wzmiankowany", "Wzmianka w kontrowersji prawnej", wariant="Grudniewicz")

# Skan 469
add_mention("Pielaszkiewicz", "Maciej", "Kraśnik", "Rajca / Osiadły mieszczanin / Pozwany", 469, "Pozwany", "Zagrabiony na osobie, koniach, wozie i zamknięty w łańcuch w Chmielowie", wariant="Pilaszkowic, Pilaszkowicz")
add_mention("Zdankowic", "Maciej", "Chmielów", "Wzmiankowany", 469, "Wzmiankowany", "Złamanie zasady Actor debet sequi forum Rei i represalia", wariant="Matthiasz Zdankowicz")
add_mention("Gurski", "Grzegorz", "Kraśnik", "Powód", 469, "Powód", "Poręczyciel z 23 IX 1683 r.", wariant="Surski [?]")
add_mention("Pękaj", "Jan", "Chmielów", "Powód", 469, "Powód", "Poręczyciel z 23 IX 1683 r.", wariant="Pekay, Zękaj [?]")

# Skan 470
add_mention("Pielaszkiewicz", "Maciej", "Kraśnik", "Pozwany (Uwolniony)", 470, "Pozwany (Uwolniony)", "Uwolniony od impetycji Gurskiego i Pękaja", wariant="Pilaszkowic, Pilaszkowicz")
add_mention("Grudniewic", "Jan", "Kraśnik", "Pryncypał", 470, "Wzmiankowany", "Dylacja z 1 IX 1683 r. na jego stawienie", wariant="Gniewicz [?], Grudniewicz")
add_mention("Gurski", "Grzegorz", "Kraśnik", "Powód", 470, "Powód", "Uwolnienie Pilaszkowica od jego impetycji", wariant="Surski [?]")
add_mention("Pękaj", "Jan", "Chmielów", "Powód", 470, "Powód", "Uwolnienie Pilaszkowica od jego impetycji", wariant="Pekay, Zękaj [?]")
add_mention("Zdankowic", "Jan", "Chmielów", "Wzmiankowany", 470, "Wzmiankowany", "Uznanie jego represaliów za nieważne (cyt. Justus Lipsius)")

# Skan 471
add_mention("Zdankowic", "Jan", "Chmielów", "Wzmiankowany", 471, "Wzmiankowany", "Nakaz zwrotu grabieży i szkód oraz odesłanie do sądu kraśnickiego")
add_mention("Pielaszkiewicz", "Maciej", "Kraśnik", "Pozwany (Uwolniony)", 471, "Pozwany (Uwolniony)", "Sentencja uwalniająca (liber pronunciatur)", wariant="Pilaszkowic, Pilaszkowicz")
add_mention("Gurski", "Grzegorz", "Kraśnik", "Powód", 471, "Powód", "Przyznana droga dochodzenia szkód na Zdankowicu", wariant="Surski [?]")
add_mention("Pękaj", "Jan", "Chmielów", "Powód", 471, "Powód", "Przyznana droga dochodzenia szkód na Zdankowicu", wariant="Pekay, Zękaj [?]")

# Skan 472
add_mention("Gurski", "Grzegorz", "Kraśnik", "Sławetny / Współmieszczanin", 472, "Poszkodowany", "Zastrzeżenie protestacji do Trybunału Koronnego w jego obronie", wariant="Surski [?]")
add_mention("Zdankowic", "Jan", "Chmielów", "Wzmiankowany", 472, "Pozwany w proteście", "Protestacja do Trybunału Koronnego z asystencją instygatora")
add_mention("Mauckrowicz", "Mikołaj", "Kraśnik", "Uczciwy / Mularz / Mieszczanin / Powód", 472, "Powód", "Skarga na Jana Cieślę o 9 złp długu", wariant="Manckrowicz [?]")
add_mention("Cieśla", "Jan", "Kraśnik", "Pozwany (zięć Kłopotowej)", 472, "Pozwany", "Spór z Mikołajem Mauckrowiczem o 9 złp")
add_mention("Krakowczyk", "Wojciech Antoni", "Modliborzyce", "Mularz", 472, "Wzmiankowany", "Mularz z Modliborzyc, który miał odrobić 9 złp długu")

# Skan 473
add_mention("Mauckrowicz", "Mikołaj", "Kraśnik", "Mularz / Powód", 473, "Powód (Przysięgający)", "Nakaz przysięgi za 2 tygodnie w sprawie 9 złp", wariant="Manckrowicz [?]")
add_mention("Cieśla", "Jan", "Kraśnik", "Pozwany", 473, "Pozwany", "Nakaz zapłaty 9 złp po przysiędze powoda")
add_mention("Krakowczyk", "Wojciech Antoni", "Modliborzyce", "Mularz", 473, "Wzmiankowany", "Wzmiankowany w dekrecie")
add_mention("Pielaszkiewicz", "Maciej", "Kraśnik", "Burmistrz / Powód", 473, "Powód", "Reasumpcja sprawy przeciw rękojemcom Jana Grudniewicza", wariant="Pilaszkowic, Pilaszkowicz")
add_mention("Konkowski", "Paweł", "Kraśnik", "Sławetny / Podwójci / Pozwany", 473, "Pozwany (Rękojemca)", "Rękojemca Jana Grudniewicza")
add_mention("Nawrocki", "Stanisław", "Kraśnik", "Sławetny / Pozwany", 473, "Pozwany (Rękojemca)", "Rękojemca Jana Grudniewicza")
add_mention("Grudniewic", "Jan", "Kraśnik", "Dłużnik główny", 473, "Wzmiankowany", "W sprawie o rękojemstwo", wariant="Grudniewicz")

# Skan 474
add_mention("Nawrocki", "Stanisław", "Kraśnik", "Rajca dawny / Pozwany", 474, "Pozwany (Rękojemca)", "Odpowiedź rękojemców i skarga Pilaszkowica o zniewagę")
add_mention("Pielaszkiewicz", "Maciej", "Kraśnik", "Burmistrz / Powód", 474, "Powód", "Skarga na Stanisława Nawrockiego o zniewagi", wariant="Pilaszkowic, Pilaszkowicz")
add_mention("Grudniewic", "Jan", "Kraśnik", "Dłużnik główny", 474, "Wzmiankowany", "Nakaz stawienia ojca Jana Grudniewicza w 4 niedziele", wariant="Grudniewicz")

# Skan 475
add_mention("Pielaszkiewicz", "Maciej", "Kraśnik", "Burmistrz / Powód", 475, "Powód", "Spór ze Stanisławem Nawrockim o zniewagi i zarzut zdrady (1200 złp)", wariant="Pilaszkowic, Pilaszkowicz")
add_mention("Nawrocki", "Stanisław", "Kraśnik", "Rajca / Pozwany", 475, "Pozwany", "Wzajemne zarzuty w sporze z Pilaszkowicem")
add_mention("Grudniewic", "Jan", "Kraśnik", "Wzmiankowany", 475, "Wzmiankowany", "Dług z Chmielowa", wariant="Grudniewicz")
add_mention("Grymuza", "Jan", "Kraśnik", "Sławetny / Ławnik przysięgły", 475, "Asekurujący", "Asekuracja dla Niewiernego Herszka Wigdora Żyda")
add_mention("Wigdor", "Herszko", "Kraśnik", "Niewierny / Żyd kraśnicki", 475, "Odbiorca asekuracji", "Asekuracja od Jana Grymuzy")

# Rekoncyliacja i Wariant 2 (0 duplikatów tożsamości)
seen = {}
reconciled = []
for p in gen_data:
    key = (p["nazwisko"].strip().lower(), p["imie"].strip().lower(), p["miejsce"].strip().lower())
    if key in seen:
        existing = seen[key]
        for s in p["skany_list"]:
            if s not in existing["skany_list"]:
                existing["skany_list"].append(s)
        for w in p["wystapienia"]:
            if w not in existing["wystapienia"]:
                existing["wystapienia"].append(w)
        if p.get("wariant_nazwiska"):
            ev = [v.strip() for v in (existing.get("wariant_nazwiska") or "").split(",") if v.strip()]
            for v in [x.strip() for x in p["wariant_nazwiska"].split(",") if x.strip()]:
                if v not in ev:
                    ev.append(v)
            existing["wariant_nazwiska"] = ", ".join(ev)
        if p.get("funkcja"):
            for fn in [x.strip() for x in p["funkcja"].split(";") if x.strip()]:
                if fn not in existing["funkcja"]:
                    existing["funkcja"] = f"{existing['funkcja']}; {fn}" if existing["funkcja"] else fn
    else:
        seen[key] = p
        reconciled.append(p)

for idx, p in enumerate(reconciled, 1):
    p["lp"] = idx
    p["skany_list"] = sorted(list(set(p["skany_list"])))
    p["skany_roboczo"] = ", ".join(f"#{s}" for s in p["skany_list"])
    years = sorted(list(set(int(str(w["rok"])[:4]) for w in p["wystapienia"] if str(w.get("rok", ""))[:4].isdigit())))
    if years:
        p["min_rok"] = years[0]
        p["zakres_lat"] = str(years[0]) if years[0] == years[-1] else f"{years[0]}–{years[-1]}"
    p["liczba_wystapien"] = len(p["wystapienia"])
    for w in p["wystapienia"]:
        if not w.get("rola") or not w["rola"].strip():
            w["rola"] = "Wzmiankowany"
    if not p.get("funkcja") or not p["funkcja"].strip():
        p["funkcja"] = "Mieszkaniec / Strona"
    roles_summary = ", ".join(dict.fromkeys(w["rola"] for w in p["wystapienia"]))
    p["notatka_biograficzna"] = f"{p['imie']} {p['nazwisko']} ({p['miejsce']}) — {p['funkcja']}. Występuje w księdze wójtowsko-radzieckiej w latach {p['zakres_lat']} ({roles_summary}) na skanach {p['skany_roboczo']}."
    if "[" in p["nazwisko"] and not p.get("wariant_nazwiska"):
        p["wariant_nazwiska"] = p["nazwisko"]

with open("gen_data_j21_part19.json", "w", encoding="utf-8") as f:
    json.dump(reconciled, f, ensure_ascii=False, indent=2)

with open("krasnik_j21_slownik_genealogiczny.csv", "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.writer(f, delimiter=";")
    writer.writerow(['Lp', 'Nazwisko', 'Imię', 'Miejsce', 'Funkcja społeczna / zawód', 'Skany źródłowe', 'Zakres lat', 'Liczba wzmianek', 'Warianty nazwiska'])
    for p in reconciled:
        writer.writerow([
            p["lp"],
            p["nazwisko"],
            p["imie"],
            p["miejsce"],
            p["funkcja"],
            p["skany_roboczo"],
            p["zakres_lat"],
            p["liczba_wystapien"],
            p.get("wariant_nazwiska", "")
        ])

print(f"Zapisano gen_data_j21_part19.json: {len(reconciled)} unikalnych profili.")
print(f"Suma wystąpień: {sum(p['liczba_wystapien'] for p in reconciled)}")
