#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 19 (skany #451-#475) — Generator bazy genealogicznej J26:
tworzy gen_data_j26_part19.json oraz krasnik_j26_slownik_genealogiczny.csv
na bazie gen_data_j26_part18.json i main_data_j26_part19.json.
"""

import csv
import json
import re

with open("gen_data_j26_part18.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("main_data_j26_part19.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

by_key = {(p["imie"], p["nazwisko"]): p for p in gen_data}
by_name_loose = {}
for p in gen_data:
    by_name_loose.setdefault((p["imie"].lower(), p["nazwisko"].lower()), p)


def merge_or_add(imie, nazwisko, wariant, miejsce, funkcja, wystapienia_nowe):
    key = (imie, nazwisko)
    target = by_key.get(key) or by_name_loose.get((imie.lower(), nazwisko.lower()))
    if target is not None:
        p = target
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
        min_rok = years[0] if years else 1726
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
        by_name_loose[(imie.lower(), nazwisko.lower())] = rec


def w(skan, rok, zapis, rola, kontekst):
    return {"skan": skan, "rok": rok, "zapis_zrodlowy": zapis, "rola": rola, "kontekst": kontekst}


# --- Aktualizacje i nowe profile z Partii 19 (skany #451-#475, rok 1726) ---

merge_or_add("Stanisław", "Relianek", "Relianek", "Kraśnik", "mieszczanin", [
    w(451, 1726, "Relianek", "powód (dublet)", "wzmiankowany na dublecie fol. 221v"),
    w(454, 1726, "Relianek", "pozwany", "skazany na przeprosiny i 3 zł w sprawie Matyjasza Pawłowskiego"),
    w(455, 1726, "Relianek", "pozwany w protestacji", "przedmiot protestacji Łukasza Wójcika w dzień Rozesłania Apostołów 1726"),
    w(456, 1726, "Relianek", "pozwany", "dylacja w sprawie Łukasza Wójcika"),
    w(469, 1726, "Relianek", "pozwany", "dylacja w sprawie Marcina Kępy"),
    w(470, 1726, "Relianek", "pozwany", "skazany na oddanie 3 zł 20 gr Zofii Kępkowej i uderzenie się w piersi przed Krucyfiksem"),
    w(471, 1726, "Relianek", "skazany", "skazany na 2 zł za pobicie chłopca Marcina Kępy"),
])

merge_or_add("Jan", "Skrzypek", "Skrzypek", "Rzeczyca Księża", "mieszkaniec Rzeczycy Księżej, świadek", [
    w(451, 1726, "Skrzypek", "świadek (dublet)", "wzmiankowany na dublecie fol. 221v"),
])

merge_or_add("Stanisław", "Mędałka", "Mędałka", "Kraśnik", "mieszczanin", [
    w(451, 1726, "Mędałka", "uczestnik (dublet)", "wzmiankowany na dublecie fol. 221v"),
])

merge_or_add("Wojciech", "Jardzyk", "Jardzyk", "Kraśnik", "mieszczanin", [
    w(451, 1726, "Jardzyk", "uczestnik (dublet)", "wzmiankowany na dublecie fol. 221v"),
    w(454, 1726, "Jardzyk", "pozwany", "skazany wraz ze Stanisławem Reliankiem i Michałem Grządką w sprawie Pawłowskiego"),
    w(455, 1726, "Jardzyk", "świadek / urzędnik", "wysłuchuje zeznania żyda Jankiela Gorayskiego"),
    w(456, 1726, "Jardzyk", "świadek", "ma zostać stawiony przez Relianka w sprawie Wójcika"),
])

merge_or_add("(nieznany z imienia)", "Pawłowski", "Pawłowski", "Kraśnik / okolica", "szlachcic / uczestnik zwady", [
    w(451, 1726, "Pawłowski", "uczestnik (dublet)", "wzmiankowany na dublecie fol. 221v"),
])

merge_or_add("Maryasz", "Kidacz", "Kidacz", "Kraśnik", "mieszczanin", [
    w(451, 1726, "Kidacz", "sprzedawca (dublet)", "wzmiankowany na dublecie fol. 221v"),
])

merge_or_add("Błażej", "Jasiński", "Jasiński?", "Kraśnik", "mieszczanin", [
    w(451, 1726, "Jasiński?", "nabywca (dublet)", "wzmiankowany na dublecie fol. 221v"),
])

merge_or_add("Katarzyna", "Jardzykowa", "Jardzykowa", "Kraśnik", "mieszczka", [
    w(451, 1726, "Jardzykowa", "nabywca (dublet)", "wzmiankowana na dublecie fol. 221v"),
])

merge_or_add("Bartosz", "Zdyb", "Zdyb", "Kraśnik", "mieszczanin", [
    w(451, 1726, "Zdyb", "poszkodowany (dublet)", "wzmiankowany na dublecie fol. 221v"),
    w(453, 1726, "Zdyb", "pozwany", "dylacja w sprawie z Marcinem Ryssakiem"),
    w(456, 1726, "Zdyb", "powód", "uzyskuje dekret przeciw Marcinowi Ryssakowi (6 grzywien, 3 dni więzienia)"),
])

merge_or_add("Marcin", "Ryssak", "Ryssak?", "Kraśnik", "mieszczanin", [
    w(451, 1726, "Ryssak?", "obwiniony (dublet)", "wzmiankowany na dublecie fol. 221v"),
    w(453, 1726, "Ryssak?", "powód", "dylacja w sprawie z Bartoszem Zdybem"),
    w(456, 1726, "Ryssak?", "skazany", "skazany na 6 grzywien i 3 dni więzienia w sprawie Bartosza Zdyba o kłodę"),
])

merge_or_add("J.M. Pan", "Trybalski", "Trybalski?", "Kraśnik / okolica", "szlachcic", [
    w(452, 1726, "Trybalski?", "właściciel zastawionych rzeczy", "właściciel depozytu 3 czerwonych złotych, 92 tynfów, szabli i sukni karmazynowej"),
])

merge_or_add("Jędrzejowa", "Bogacina", "Bogacina", "Kraśnik", "mieszczka", [
    w(453, 1726, "Bogacina", "manifestująca", "manifestuje przeciw Łukaszowi Cymbale o niestawiennictwo do sądu"),
])

merge_or_add("Łukasz", "Cymbała", "Cymbała?", "Kraśnik", "mieszczanin", [
    w(453, 1726, "Cymbała?", "pozwany", "przedmiot manifestacji Jędrzejowej Bogaciny za niestawiennictwo"),
])

merge_or_add("Marcin", "Zdyb", "Zdyb", "Kraśnik", "mieszczanin", [
    w(453, 1726, "Zdyb", "zwolniony z podatku", "zwolniony od podatku na 1 rok na budowę domu na ojcowiźnie (10 VII 1726)"),
])

merge_or_add("Augustyn", "Piotrowczyk", "Piotrowczyk", "Kraśnik", "mieszczanin", [
    w(453, 1726, "Piotrowczyk", "poszkodowany", "wizja szkody w zbożu na niwie Reliankowskiej"),
])

merge_or_add("Wojciech", "Tokarz", "Tokarz", "Kraśnik", "mieszczanin, ławnik / deputat", [
    w(453, 1726, "Tokarz", "ławnik / deputat", "przeprowadza wizję zboża Augustyna Piotrowczyka"),
    w(468, 1726, "Tokarz", "protestujący / ławnik", "protestuje przeciw Agnieszce Zdybowej i jej synowi"),
    w(473, 1726, "Tokarz", "ławnik / deputat", "przeprowadza wizję szkody w tatarce Marcina Cwoki"),
])

merge_or_add("Jakub", "Zysk", "Zysk", "Kraśnik", "mieszczanin, ławnik / deputat", [
    w(453, 1726, "Zysk", "ławnik / deputat", "przeprowadza wizję zboża Augustyna Piotrowczyka"),
    w(473, 1726, "Zysk", "ławnik / deputat", "przeprowadza wizję szkody w tatarce Marcina Cwoki"),
])

merge_or_add("Andrzej", "Sadowski", "Sadowski", "Kraśnik", "mieszczanin, pisarz miejski", [
    w(453, 1726, "Sadowski", "pisarz miejski", "spisuje wizję zboża Augustyna Piotrowczyka"),
    w(473, 1726, "Sadowski", "pisarz miejski", "spisuje wizję szkody w tatarce Marcina Cwoki"),
])

merge_or_add("Stanisław", "Biegaj", "Biegaj", "Kraśnik", "mieszczanin", [
    w(454, 1726, "Biegaj", "powód", "prowadzi inkwizycję przed św. Małgorzatą 1726 (świadek Antoni Zając)"),
    w(463, 1726, "Biegaj", "wzmiankowany", "wzmiankowany na k. 227v"),
    w(472, 1726, "Biegaj", "pozwany w protestacji", "oskarżony przez Andrzeja Trojczaka o zatrzymanie 14 zł ze spadku"),
])

merge_or_add("Antoni", "Zając", "Zając", "Kraśnik", "mieszczanin, świadek", [
    w(454, 1726, "Zając", "świadek", "zeznaje w inkwizycji Stanisława Biegaja o Adamie Tokarczyku i obrogu"),
])

merge_or_add("Adam", "Tokarczyk", "Tokarczyk", "Kraśnik", "mieszczanin", [
    w(454, 1726, "Tokarczyk", "oskarżony", "wskazany w zeznaniu Antoniego Zająca o wzięcie obroku Biegajowi"),
    w(470, 1726, "Tokarczyk", "pozwany / dłużnik", "zobowiązuje się oddać 3 zł Zofii Kępkowej"),
])

merge_or_add("Matyjasz", "Pawłowski", "Pawłowski", "Kraśnik", "dworski", [
    w(454, 1726, "Pawłowski", "powód", "uzyskuje dekret przeciw Reliankowi, Jardzykowi i Grządce o pobicie i szablę"),
])

merge_or_add("Michał", "Grządka", "Grządka", "Kraśnik", "mieszczanin", [
    w(454, 1726, "Grządka", "skazany", "skazany wraz z Reliankiem i Jardzykiem w sprawie Matyjasza Pawłowskiego"),
])

merge_or_add("Wojciech", "Michotek", "Michotek", "Kraśnik", "mieszczanin", [
    w(454, 1726, "Michotek", "poszkodowany", "wizja szkód w jego warzywie na k. 223r"),
])

merge_or_add("Andrzej", "Słowik", "Słowik?", "Kraśnik", "mieszczanin", [
    w(454, 1726, "Słowik?", "poszkodowany", "zgłasza szkodę wyrządzoną przez świnie dworskie"),
])

merge_or_add("Łukasz", "Wójcik", "Wójcik", "Kraśnik", "mieszczanin, ławnik", [
    w(455, 1726, "Wójcik", "protestujący / świadek", "protestuje przeciw Reliankowi i słucha zeznania Jankiela Gorayskiego"),
    w(456, 1726, "Wójcik", "powód", "dylacja w sprawie przeciw Stanisławowi Reliankowi"),
])

merge_or_add("Stanisław", "Kidacz", "Kidacz", "Kraśnik", "mieszczanin", [
    w(455, 1726, "Kidacz", "protestujący", "protestuje przeciw Stanisławowi Balasie o zadanie złodziejstwa"),
    w(456, 1726, "Kidacz", "powód", "pozywa Stanisława Balasę o zadanie złodziejstwa"),
    w(457, 1726, "Kidacz", "powód", "dylacja w sprawie przeciw Stanisławowi Balasie"),
    w(469, 1726, "Kidacz", "ukarany za niestawiennictwo", "uznany za nieposłusznego (contumax) wraz z Bartoszem Kładkowskim"),
])

merge_or_add("Stanisław", "Balasa", "Balasa", "Kraśnik", "mieszczanin", [
    w(455, 1726, "Balasa", "pozwany w protestacji", "oskarżony przez Stanisława Kidacza o zadanie złodziejstwa"),
    w(456, 1726, "Balasa", "pozwany", "w procesie ze Stanisławem Kidaczem"),
    w(457, 1726, "Balasa", "pozwany", "dylacja w sprawie Kidacza"),
    w(468, 1726, "Balasa", "pozwany", "pozwany przez Ichima Dawidowicza o skradzione żyto"),
    w(469, 1726, "Balasa", "skazany", "skazany na zwrot żyta i stanie w kunie z workiem zawieszonym nad nim w sprawie Dawidowicza"),
    w(473, 1726, "Balasa", "dłużnik / taksowany", "szczegółowa taksacja jego ruchomości (kontusz, żupan, kocioł, chałupka) na dług 93 zł 15 gr"),
])

merge_or_add("Kazimierz", "Pilaszkiewicz", "Pilaszkiewicz", "Kraśnik", "mieszczanin (pasierb Matyjasza Rudkowskiego)", [
    w(455, 1726, "Pilaszkiewicz", "manifestujący", "manifestuje przeciw ojczymowi Matyjaszowi Rudkowskiemu o cudzołóstwo z żoną"),
    w(457, 1726, "Pilaszkiewicz", "powód", "dalszy ciąg manifestacji z żoną przeciw Rudkowskiemu"),
    w(458, 1726, "Pilaszkiewicz", "powód", "konfrontacja zeznań małżonki i Rudkowskiego"),
    w(459, 1726, "Pilaszkiewicz", "powód", "dylacja do kompletu sądowego w sprawie Rudkowskiego"),
    w(460, 1726, "Pilaszkiewicz", "powód", "uzyskuje nakaz ustąpienia Rudkowskiego z domu i gruntu"),
    w(461, 1726, "Pilaszkiewicz", "powód", "zakończenie dekretu przeciw Matyjaszowi Rudkowskiemu"),
    w(462, 1726, "Pilaszkiewicz", "przejmujący dobytek", "odbiera inwentarz (woły, krowy, pług, brony, chlew) od Matyjasza Rudkowskiego"),
])

merge_or_add("Matyjasz", "Rudkowski", "Rudkowski", "Kraśnik", "mieszczanin", [
    w(455, 1726, "Rudkowski", "oskarżony w manifestacji", "oskarżony przez pasierba Kazimierza Pilaszkiewicza"),
    w(457, 1726, "Rudkowski", "pozwany", "przedmiot zeznań pasierbicy"),
    w(458, 1726, "Rudkowski", "pozwany", "broni się przed sądem przed zarzutami pasierbicy"),
    w(459, 1726, "Rudkowski", "pozwany", "dylacja w sprawie z Pilaszkiewiczem"),
    w(460, 1726, "Rudkowski", "pozwany / ustępujący", "nakazany do ustąpienia z gruntu i domu w ciągu roku"),
    w(461, 1726, "Rudkowski", "skazany", "zobowiązany do oddania 6 funtów wosku do kaplicy NMP Różańcowej"),
    w(462, 1726, "Rudkowski", "ustępujący z dożywocia", "przekazuje inwentarz i zabudowania Kazimierzowi Pilaszkiewiczowi"),
])

merge_or_add("Jankiel", "Gorayski", "Jankiel Gorayski", "Kraśnik", "żyd kraśnicki", [
    w(455, 1726, "Jankiel Gorayski", "zeznający", "składa dobrowolne zeznanie przed Wojciechem Jardzykiem i Łukaszem Wójcikiem"),
])

merge_or_add("N.", "Pilaszkiewiczowa", "Pilaszkiewiczowa", "Kraśnik", "mieszczka, żona Kazimierza Pilaszkiewicza", [
    w(457, 1726, "Pilaszkiewiczowa", "zeznająca", "zeznaje przeciw ojczymowi męża Matyjaszowi Rudkowskiemu"),
    w(458, 1726, "Pilaszkiewiczowa", "zeznająca", "relacjonuje napaści Rudkowskiego w polu i przy drodze"),
])

merge_or_add("Krzysztof", "Zdrodowski", "Zdrodowski?", "Kraśnik", "mieszczanin", [
    w(459, 1726, "Zdrodowski?", "poszkodowany", "składa obdukcję ran głowy i ręki od siekiery i łopaty przeciw Grzegorzowi Pilaszkiewiczowi"),
])

merge_or_add("Grzegorz", "Pilaszkiewicz", "Pilaszkiewicz", "Kraśnik", "mieszczanin", [
    w(459, 1726, "Pilaszkiewicz", "obwiniony", "obwiniony w obdukcji Krzysztofa Zdrodowskiego"),
    w(463, 1726, "Pilaszkiewicz", "skazany", "skazany na 6 grzywien i 3 dni więzienia za pobicie córki Matyjasza Kidacza na weselu"),
])

merge_or_add("Adam", "Potokowicz", "Adam Potokowicz", "Kraśnik", "mieszczanin, ławnik / deputat", [
    w(460, 1726, "Adam Potokowicz", "powód", "uzyskuje dekret przeciw Matyjaszowi Kidaczowi na 8 zł i rozliczenie komornego"),
    w(467, 1726, "Adam Potokowicz", "deputat z urzędu", "przeprowadza wizję szkody w owsie u Antoniego Nowackiego"),
])

merge_or_add("Matyjasz", "Kidacz", "Kidacz", "Kraśnik", "mieszczanin", [
    w(460, 1726, "Kidacz", "pozwany", "skazany na zapłatę 8 zł Adamowi Potokowiczowi"),
    w(463, 1726, "Kidacz", "powód", "pozywa Grzegorza Pilaszkiewicza o pobicie swojej córki na weselu"),
])

merge_or_add("Jan", "Więckowski", "Więckowski?", "Kraśnik", "mieszczanin", [
    w(461, 1726, "Więckowski?", "protestujący", "protestuje przeciw Janowi Chordejowskiemu o publiczne obelgi na sądzie"),
])

merge_or_add("Jan", "Chordejowski", "Chordejowski", "Kraśnik", "mieszczanin, pisarz", [
    w(461, 1726, "Chordejowski", "pozwany w protestacji", "przedmiot protestacji Jana Więckowskiego i Jana Barankowicza"),
    w(467, 1726, "Chordejowski", "pozwany w protestacji", "przedmiot protestacji Antoniego Nowackiego i jego żony"),
    w(474, 1726, "Chordejowski", "pozwany w protestacji", "przedmiot protestacji Kazimierza Barankowicza o wyzwanie od złodziei"),
    w(475, 1726, "Chordejowski", "pozwany / manifestujący", "przedmiot inkwizycji Nowackiego o postronek żydowski i manifestant przeciw Barankowiczowi"),
])

merge_or_add("Jan", "Barankowicz", "Barankowicz", "Kraśnik", "mieszczanin", [
    w(461, 1726, "Barankowicz", "protestujący", "protestuje przeciw Janowi Chordejowskiemu o wjechanie na pole"),
    w(474, 1726, "Barankowicz", "współoskarżony o kradzież", "wspomniany w protestacji brata Kazimierza przeciw Chordejowskiemu"),
    w(475, 1726, "Barankowicz", "pozwany w manifestacji", "przedmiot manifestacji Jana Chordejowskiego"),
])

merge_or_add("Jan", "Wiącek", "Wiącek", "Kraśnik", "mieszczanin", [
    w(461, 1726, "Wiącek", "powód", "prowadzi inkwizycję w sprawie ogródka po ojcu i Janie Grymuzie"),
    w(462, 1726, "Wiącek", "nabywca ogródka", "odkupuje ogródek od Soleckich"),
])

merge_or_add("Szymon", "Wiatr", "Wiatr", "Kraśnik", "mieszczanin, świadek", [
    w(461, 1726, "Wiatr", "świadek", "zeznaje w sprawie Jana Wiącka o ogródku i Janie Grymuzie"),
])

merge_or_add("Jan", "Grymuza", "Grymuza", "Kraśnik", "mieszczanin", [
    w(461, 1726, "Grymuza", "poprzedni posiadacz", "wzmiankowany w zeznaniu Szymona Wiatrka o ogródku"),
])

merge_or_add("Szymon", "Solecki", "Solecki", "Kraśnik", "mieszczanin", [
    w(462, 1726, "Solecki", "kupiec / poprzedni posiadacz", "kupił ogródek po Wiącku, od jego rodziny odkupił go Jan Wiącek"),
])

merge_or_add("Jan", "Boguta", "Boguta", "Kraśnik", "mieszczanin", [
    w(463, 1726, "Boguta", "protestujący", "protestuje przeciw Janowi Jardzykowi o pobicie w dzień św. Ignacego 1726"),
])

merge_or_add("Jan", "Jardzyk", "Jardzyk", "Kraśnik", "mieszczanin", [
    w(463, 1726, "Jardzyk", "oskarżony", "oskarżony przez Jana Bogutę o uderzenie w gębę i piersi"),
])

merge_or_add("Wojciech", "Dubay", "Dubay", "Kraśnik", "mieszczanin, świadek", [
    w(463, 1726, "Dubay", "świadek", "zeznaje w inkwizycji Jana Boguty przeciw Janowi Jardzykowi"),
])

merge_or_add("Antoniowa", "Kowalczykowa", "Kowalczykowa?", "Kraśnik", "mieszczka", [
    w(464, 1726, "Kowalczykowa?", "poszkodowana", "składa obdukcję ran oka przeciw Marcinowej Kozie"),
])

merge_or_add("Marcinowa", "Koza", "Koza", "Kraśnik", "mieszczka", [
    w(464, 1726, "Koza", "obwiniona", "obwiniona w obdukcji Antoniowej Kowalczykowej"),
])

merge_or_add("Michał", "Tkaczyk", "Tkaczyk", "Wilkołaz", "pracowity (mieszkaniec Wilkołaza)", [
    w(464, 1726, "Tkaczyk", "poszkodowany", "składa obszerną obdukcję ran po pobiciu w Stróży przez Tomasza Pająkowskiego"),
    w(465, 1726, "Tkaczyk", "obwiniony / uczestnik", "wzmiankowany w zeznaniu Dronki i obdukcji Wojciecha Pydki"),
])

merge_or_add("Tomasz", "Pająkowski", "Pająkowski?", "Stróża", "mieszkaniec Stróży", [
    w(464, 1726, "Pająkowski?", "obwiniony", "obwiniony przez Michała Tkaczyka o pobicie w Stróży"),
])

merge_or_add("Matyjasz", "Charay", "Charay?", "Wilkołaz", "pracowity (mieszkaniec Wilkołaza)", [
    w(464, 1726, "Charay?", "uczestnik bójki", "uczestniczy w bójce w komorze z Jędrzejem Chmielem"),
    w(465, 1726, "Charay?", "obwiniony", "obwiniony przez Wojciecha Pydkę ze wsi Stróży"),
])

merge_or_add("Jędrzej", "Chmiel", "Chmiel", "Wilkołaz / okolica", "pracowity", [
    w(464, 1726, "Chmiel", "uczestnik bójki", "w komorze z Matyjaszem Charajem"),
    w(465, 1726, "Chmiel", "obwiniony", "obwiniony w obdukcji Wojciecha Pydki"),
])

merge_or_add("Tomasz", "Wólkowski", "Wólkowski?", "Stróża / okolica", "mieszkaniec okolicy", [
    w(464, 1726, "Wólkowski?", "wzmiankowany", "wzmiankowany w relacji o bójce na k. 228r"),
])

merge_or_add("Stanisław", "Dronka", "Dronka?", "Wilkołaz", "pracowity, świadek", [
    w(464, 1726, "Dronka?", "świadek", "zeznaje o bójce Michała Tkaczyka z Wilkołaza"),
])

merge_or_add("Wojciech", "Pydka", "Pydka?", "Stróża", "pracowity (mieszkaniec Stróży)", [
    w(465, 1726, "Pydka?", "poszkodowany", "składa obdukcję ran przeciw Wilkołazanom (Charajowi, Chmielowi, Tkaczykowi)"),
])

merge_or_add("N.", "Szymkowa Wdowa", "Szymkowa Wdowa?", "Kraśnik", "mieszczka, wdowa", [
    w(465, 1726, "Szymkowa Wdowa?", "skazana", "skazana na grzywny za obelgi wobec rotmistrza i rzucanie kamieniami w strażników"),
    w(466, 1726, "Szymkowa Wdowa?", "skazana", "skazana na więzienie i przeprosiny rotmistrza"),
])

merge_or_add("N.", "Radaczowa", "Radaczowa?", "Kraśnik", "mieszczka", [
    w(465, 1726, "Radaczowa?", "skazana", "skazana wraz z Szymkową Wdową za obelgi na rotmistrza i opór strażnikom"),
    w(466, 1726, "Radaczowa?", "skazana", "dalszy ciąg wyroku w sprawie rotmistrza"),
])

merge_or_add("(nieznany z imienia)", "Rotmistrz", "Rotmistrz", "Kraśnik / wojsko", "rotmistrz polny skarbu", [
    w(465, 1726, "Rotmistrz", "poszkodowany / zwierzchnik", "w jego sprawie i kompanii osądzono kobiety miejskie"),
])

merge_or_add("Walenty", "Salamon", "Salamon", "Kraśnik", "mieszczanin", [
    w(466, 1726, "Salamon", "powód", "w sporze z Kazimierzem Kępą o stłuczenie (dylacja)"),
])

merge_or_add("Kazimierz", "Kępa", "Kępa", "Kraśnik", "mieszczanin", [
    w(466, 1726, "Kępa", "pozwany", "pozwany przez Walentego Salamona o stłuczenie"),
])

merge_or_add("Kazimierz", "Tokarczyk", "Tokarczyk", "Kraśnik", "mieszczanin", [
    w(466, 1726, "Tokarczyk", "powód", "pozywa Mikołaja Nowaczka o wyciągnięcie poduszki spod chorej żony"),
    w(467, 1726, "Tokarczyk", "powód", "uzyskuje wyrok przeciw Mikołajowi Nowaczkowi"),
])

merge_or_add("Mikołaj", "Nowaczek", "Nowaczek", "Kraśnik", "mieszczanin", [
    w(466, 1726, "Nowaczek", "pozwany", "pozwany przez Kazimierza Tokarczyka o zabranie zastawu i poduszki spod chorej żony"),
    w(467, 1726, "Nowaczek", "skazany", "skazany na 3 dni więzienia i zwrot płótna"),
])

merge_or_add("Antoni", "Nowacki", "Nowacki", "Kraśnik", "mieszczanin", [
    w(467, 1726, "Nowacki", "poszkodowany / protestujący", "zgłasza wizję szkody w owsie i protestuje przeciw Janowi Chordejowskiemu"),
    w(468, 1726, "Nowacki", "powód", "dylacja w sprawie przeciw Marcinowi Kozie"),
    w(475, 1726, "Nowacki", "powód / protestujący", "prowadzi inkwizycję i protestuje przeciw Janowi Chordejowskiemu o mięso i postronek"),
])

merge_or_add("Andrzej", "Zdyb", "Zdyb", "Kraśnik", "mieszczanin, ławnik / deputat", [
    w(467, 1726, "Zdyb", "ławnik / deputat", "przeprowadza wizję szkody w owsie Antoniego Nowackiego"),
])

merge_or_add("Jędrzej", "Jankowicz", "Jankowicz", "Kraśnik", "mieszczanin, podcechmistrz", [
    w(467, 1726, "Jankowicz", "protestujący / podcechmistrz", "protestuje przeciw cechmistrzowi Mikołajowi Okoniowi o nieodbywanie sądów cechowych"),
])

merge_or_add("Mikołaj", "Okoń", "Okoń", "Kraśnik", "mieszczanin, cechmistrz", [
    w(467, 1726, "Okoń", "cechmistrz / pozwany", "oskarżony przez Jędrzeja Jankowicza o niestawiennictwo w cechu"),
])

merge_or_add("Marcin", "Koza", "Marcin Koza", "Kraśnik", "mieszczanin", [
    w(468, 1726, "Marcin Koza", "pozwany", "dylacja w sprawie z Antonim Nowackim"),
])

merge_or_add("Agnieszka", "Zdybowa", "Zdybowa?", "Kraśnik", "mieszczka", [
    w(468, 1726, "Zdybowa?", "pozwana w protestacji", "przedmiot protestacji ławnika Wojciecha Tokarza"),
])

merge_or_add("Marcin", "Kępa", "Kępa", "Zarzecze (Kraśnik)", "mieszczanin", [
    w(468, 1726, "Kępa", "ojciec poszkodowanego", "zgłasza obdukcję syna pobitego przez Stanisława Zyska"),
    w(469, 1726, "Kępa", "powód", "dylacja w sprawie przeciw Stanisławowi Reliankowi"),
    w(471, 1726, "Kępa", "powód", "uzyskuje dekret przeciw Stanisławowi Reliankowi za pobicie chłopca"),
])

merge_or_add("Stanisław", "Zysk", "Zysk", "Kraśnik", "mieszczanin", [
    w(468, 1726, "Zysk", "obwiniony", "obwiniony w obdukcji syna Marcina Kępy"),
])

merge_or_add("Ichim", "Dawidowicz", "Ichim Dawidowicz", "Kraśnik", "żyd kraśnicki", [
    w(468, 1726, "Ichim Dawidowicz", "powód", "pozywa Stanisława Balasę o skradzione żyto"),
    w(469, 1726, "Ichim Dawidowicz", "powód", "uzyskuje wyrok przeciw Stanisławowi Balasie (zwrot żyta i kara kuny dla winnego)"),
])

merge_or_add("Bartosz", "Kładkowski", "Kładkowski", "Kraśnik", "mieszczanin", [
    w(469, 1726, "Kładkowski", "ukarany za niestawiennictwo", "uznany za nieposłusznego (contumax) w sądzie"),
])

merge_or_add("Zofia", "Kępkowa", "Kępkowa?", "Kraśnik", "mieszczka (niewiasta)", [
    w(470, 1726, "Kępkowa?", "powódka", "uzyskuje wyrok przeciw Stanisławowi Reliankowi na 3 zł 20 gr oraz przeciw Adamowi Tokarczykowi na 3 zł"),
])

merge_or_add("Michał", "Żminda", "Żminda", "Kraśnik", "mieszczanin", [
    w(470, 1726, "Żminda", "protestujący", "protestuje po Narodzeniu NMP 1726 przeciw Laybusiowi Dawidowiczowi o zajechanie ulicy"),
    w(471, 1726, "Żminda", "protestujący", "dalszy ciąg protestacji o pogoń aż do drugiego browaru"),
    w(474, 1726, "Żminda", "pozwany", "w sporze z Elżbietą Macałową o ogródek Ruciński (zapis dziada Grzegorza Guckiego sprzed 32 lat)"),
])

merge_or_add("Laybuś", "Dawidowicz", "Laybuś Dawidowicz", "Kraśnik", "żyd kraśnicki, obywatel", [
    w(470, 1726, "Laybuś Dawidowicz", "oskarżony w protestacji", "oskarżony przez Michała Żmindę o pobicie i wyzwiska w nocy"),
    w(471, 1726, "Laybuś Dawidowicz", "oskarżony", "dalszy ciąg protestacji Michała Żmindy"),
])

merge_or_add("Józef", "Olchowski", "Olchowski", "Kraśnik", "mieszczanin, świadek", [
    w(471, 1726, "Olchowski", "świadek", "zeznaje w inkwizycji Marcina Kępy o pobiciu chłopca przez Stanisława Relianka"),
])

merge_or_add("Wojciech", "Zdyb", "Zdyb", "Kraśnik", "mieszczanin", [
    w(471, 1726, "Zdyb", "wzmiankowany", "wzmiankowany przy dekrecie Marcina Kępy z Reliankiem"),
])

merge_or_add("Szmul", "Jakubowicz", "Szmul Jakubowicz?", "Kraśnik", "żyd kraśnicki", [
    w(472, 1726, "Szmul Jakubowicz?", "protestujący", "protestuje przed Podwyższeniem Krzyża Św. 1726 o rozbicie domu przez Abrama i Mandla"),
])

merge_or_add("Herszko", "Jakubowicz", "Herszko Jakubowicz?", "Kraśnik", "żyd kraśnicki", [
    w(472, 1726, "Herszko Jakubowicz?", "protestujący", "współprotestujący w sprawie napaści na dom żydowski"),
])

merge_or_add("Abram", "Stary", "Abram", "Kraśnik", "żyd kraśnicki", [
    w(472, 1726, "Abram", "oskarżony", "oskarżony wraz z synem Mandlem o wybicie okien i pobicie"),
])

merge_or_add("Niewierny", "Mandel", "Mandel", "Kraśnik", "żyd kraśnicki (syn Abrama)", [
    w(472, 1726, "Mandel", "oskarżony", "oskarżony wraz z ojcem Abramem o napaść na dom żydowski"),
])

merge_or_add("J.M. Pan", "Stanowski", "Stanowski", "Kraśnik / wojsko", "rotmistrz", [
    w(472, 1726, "Stanowski", "rotmistrz / interweniujący", "przybiegł i ocalił pobitych żydów przed dalszym biciem"),
])

merge_or_add("Andrzej", "Trojczak", "Trojczak", "Kraśnik", "mieszczanin (dawny obywatel kraśnicki)", [
    w(472, 1726, "Trojczak", "protestujący", "protestuje przeciw Stanisławowi Biegajowi o 14 zł ze spadku po ojcu i 30 zł kosztów pogrzebu"),
])

merge_or_add("Marcin", "Cwoka", "Cwoka", "Kraśnik", "mieszczanin", [
    w(473, 1726, "Cwoka", "poszkodowany", "zgłasza wizję szkody w tatarce (6 kop snopów)"),
])

merge_or_add("Wojciech", "Grzankowicz", "Grzankowicz?", "Kraśnik", "mieszczanin", [
    w(473, 1726, "Grzankowicz?", "obwiniony", "obwiniony o szkodę w tatarce Marcina Cwoki"),
])

merge_or_add("Jędrzej", "Borowski", "Borowski", "Kraśnik", "czeladnik / brat cechu szewskiego", [
    w(473, 1726, "Borowski", "protestujący", "protestuje z konsensu szewskiego przeciw cechmistrzowi"),
])

merge_or_add("Elżbieta", "Macałowa", "Macałowa", "Kraśnik", "mieszczka, wdowa", [
    w(474, 1726, "Macałowa", "powódka", "wygrywa spór z Michałem Żmindą o ogródek Ruciński"),
])

merge_or_add("Grzegorz", "Gucki", "Gucki", "Kraśnik", "mieszczanin (zm. przed 1726, dziad Michała Żmindy)", [
    w(474, 1726, "Gucki", "dziad pozwanego", "przed 32 laty zapisał 40 zł na ogródek Ruciński"),
])

merge_or_add("Kazimierz", "Barankowicz", "Barankowicz", "Kraśnik", "mieszczanin", [
    w(474, 1726, "Barankowicz", "protestujący", "protestuje przeciw Janowi Chordejowskiemu o publiczne wyzwanie od złodziei"),
])

merge_or_add("Zofia", "Kępina", "Kępina", "Kraśnik", "mieszczka, świadek", [
    w(475, 1726, "Kępina", "świadek", "zeznaje w inkwizycji Antoniego Nowackiego o zakupie mięsa u Józefowej Słominy"),
])

merge_or_add("Józefowa", "Słomina", "Słomina?", "Kraśnik / okolica", "handlarka mięsem na jarmarku", [
    w(475, 1726, "Słomina?", "sprzedawczyni", "u niej na jarmarku Zofia Kępina i Chordejowski kupowali mięso"),
])


# Renumeracja lp i walidacja 100% pokrycia tokenów [...] dla Partii 19 (skany >= 451)
for idx, p in enumerate(gen_data, start=1):
    p["lp"] = idx

known_vocab = set()
for p in gen_data:
    for w_item in p.get("wystapienia", []):
        z = (w_item.get("zapis_zrodlowy") or "").strip()
        if z:
            known_vocab.add(z)
            known_vocab.add(z.rstrip("?"))
    if p.get("nazwisko"):
        known_vocab.add(p["nazwisko"].strip())
    if p.get("imie"):
        known_vocab.add(p["imie"].strip())
    for v in p.get("wariant_nazwiska", "").split(","):
        v = v.strip()
        if v:
            known_vocab.add(v)
            known_vocab.add(v.rstrip("?"))

missing = set()
total_tokens = 0
for rec in main_data:
    if int(rec["nr_skanu"]) < 451:
        continue
    for bracket in re.findall(r"\[([^\]]+)\]", rec.get("osoby_i_podmioty", "")):
        for part in [x.strip() for x in bracket.split("/") if x.strip()]:
            total_tokens += 1
            clean = part.rstrip("?")
            last_word = clean.split()[-1] if clean.split() else clean
            if (
                part not in known_vocab
                and clean not in known_vocab
                and f"{clean}?" not in known_vocab
                and last_word not in known_vocab
            ):
                missing.add(part)

if missing:
    raise AssertionError(f"Brakujące tokeny w gen_data_j26_part19.json ({len(missing)}): {sorted(missing)}")

with open("gen_data_j26_part19.json", "w", encoding="utf-8") as f:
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

print(f"Wygenerowano gen_data_j26_part19.json ({len(gen_data)} profili) i CSV. Pokrycie tokenów Partii 19: {total_tokens}/{total_tokens} (100%).")
