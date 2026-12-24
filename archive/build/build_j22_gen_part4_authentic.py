import csv
import json
import re

with open('gen_data_j22_part3.json', 'r', encoding='utf-8') as f:
    gen_data = json.load(f)

with open('main_data_j22_part4.json', 'r', encoding='utf-8') as f:
    main_data = json.load(f)

# Indeks istniejących profili po (imie, nazwisko)
by_key = {}
for p in gen_data:
    by_key[(p['imie'], p['nazwisko'])] = p


def add_occ(imie, nazwisko, miejsce, funkcja, wariant, skan, rok, zapis_oryg, rola, ctx):
    key = (imie, nazwisko)
    if key in by_key:
        p = by_key[key]
        if skan not in p['skany_list']:
            p['skany_list'].append(skan)
            p['skany_list'].sort()
        # Dodaj wariant jeśli nowy
        existing_vars = [v.strip() for v in p['wariant_nazwiska'].split(',') if v.strip()]
        for v in [w.strip() for w in wariant.split(',') if w.strip()]:
            if v not in existing_vars:
                existing_vars.append(v)
        p['wariant_nazwiska'] = ', '.join(existing_vars)
        # Dodaj funkcję jeśli nowa
        if funkcja and funkcja not in p['funkcja']:
            p['funkcja'] = f"{p['funkcja']} / {funkcja}"
        # Dodaj wystąpienie
        p['wystapienia'].append({
            'skan': skan,
            'rok': str(rok),
            'zapis_oryginalny': zapis_oryg,
            'rola': rola,
            'kwota_ctx': ctx
        })
        p['liczba_wystapien'] = len(p['wystapienia'])
        # Zaktualizuj zakres lat
        years = []
        for w in p['wystapienia']:
            for m in re.findall(r'\d{4}', str(w['rok'])):
                years.append(int(m))
        if years:
            p['min_rok'] = min(years)
            mn, mx = min(years), max(years)
            p['zakres_lat'] = str(mn) if mn == mx else f"{mn}–{mx}"
        skany_str = ', '.join(f"#{s}" for s in p['skany_list'])
        p['skany_roboczo'] = skany_str
        role_uniq = ', '.join(dict.fromkeys(w['rola'] for w in p['wystapienia']))
        p['notatka_biograficzna'] = (
            f"{p['imie']} {p['nazwisko']} ({p['miejsce']}) — {p['funkcja']}. "
            f"Występuje w księdze w latach {p['zakres_lat']} ({role_uniq}) na skanach {skany_str}."
        )
    else:
        yr_nums = [int(m) for m in re.findall(r'\d{4}', str(rok))]
        min_rok = min(yr_nums) if yr_nums else 1802
        zakres = str(min_rok) if (not yr_nums or min(yr_nums) == max(yr_nums)) else f"{min(yr_nums)}–{max(yr_nums)}"
        p = {
            'lp': len(gen_data) + 1,
            'nazwisko': nazwisko,
            'imie': imie,
            'miejsce': miejsce,
            'funkcja': funkcja,
            'wariant_nazwiska': wariant,
            'skany_list': [skan],
            'skany_roboczo': f"#{skan}",
            'min_rok': min_rok,
            'zakres_lat': zakres,
            'liczba_wystapien': 1,
            'wystapienia': [{
                'skan': skan,
                'rok': str(rok),
                'zapis_oryginalny': zapis_oryg,
                'rola': rola,
                'kwota_ctx': ctx
            }],
            'notatka_biograficzna': (
                f"{imie} {nazwisko} ({miejsce}) — {funkcja}. "
                f"Występuje w księdze w latach {zakres} ({rola}) na skanach #{skan}."
            )
        }
        gen_data.append(p)
        by_key[key] = p


# === Rejestracja wystąpień z Partii 4 (skany #76–#100) ===

# 1. Istniejące osoby z Partii 1–3
for sk in [76, 77, 79, 80, 82, 83, 84, 85, 86, 87, 90, 92, 94, 95, 96, 97, 99]:
    rok = 1807 if sk in [76, 77, 79] else (1795 if sk == 94 else (1796 if sk == 96 else 1802))
    rola = 'Wójt MK / Autor supliki' if sk == 94 else 'Rozliczany wójt / Opiekun'
    add_occ('Błażej', 'Chruścielewski', 'Kraśnik', 'Wójt MK / Rozliczany opiekun masy', '', sk, rok,
            'Błażej Chruścielewski', rola, f'Obrachunek lub suplika w masie Szubartowskiego i Frankiewicza (skan #{sk})')

for sk in [76, 78, 80, 81, 85, 86, 87, 88, 89, 90, 91, 92, 97, 98]:
    rok = 1807 if sk in [76, 78] else 1802
    add_occ('Jakób', 'Gąska', 'Kraśnik', 'Nabywca domostwa i gruntów / Dłużnik masy', '', sk, rok,
            'Jakób Gąska', 'Nabywca / Rozliczany', f'Domostwo 4050 złp, stodoła 150 złp, ogród 265 złp (skan #{sk})')

for sk in [77, 81, 95, 98]:
    rok = 1807 if sk == 77 else 1802
    add_occ('Herszko', 'Krawiec', 'Kraśnik', 'Wierzyciel masy Szubartowskiego', '', sk, rok,
            'Herszko Krawiec', 'Wierzyciel', f'Wypłata 50 złp z masy (skan #{sk})')

for sk in [77, 81, 98]:
    rok = 1807 if sk == 77 else 1802
    add_occ('Mendel Abramowicz', 'Czapnik', 'Kraśnik', 'Wierzyciel masy (od sądzyny)', 'Czapnik [Mendel Abramowicz Czapnik?]', sk, rok,
            'Czapnik od Sądzyny', 'Wierzyciel', f'Poz. 16 ekspensy (skan #{sk})')

for sk in [78, 81, 92, 93, 98]:
    rok = 1807 if sk == 78 else 1802
    add_occ('Piotr', 'Szydłowski', 'Kraśnik', 'Wierzyciel i depozytariusz legatu kościelnego', '', sk, rok,
            'Piotr Szydłowski', 'Wierzyciel', f'Wypłata 25 złp oraz 3 złp 22 gr przez konia od Kozika (skan #{sk})')

for sk in [78, 81, 92, 95, 98]:
    rok = 1807 if sk == 78 else 1802
    add_occ('Henryk', 'Leyzor', 'Kraśnik', 'Wierzyciel masy', 'Henryk Leyzorowicz, Hersyk Leyzorowicz', sk, rok,
            'Henryk Leyzorowicz', 'Wierzyciel', f'Wypłata 4 złp (skan #{sk})')

for sk in [78, 81, 92, 98]:
    rok = 1807 if sk == 78 else 1802
    add_occ('Berek', 'Leyzerowicz', 'Kraśnik', 'Wierzyciel masy', 'Berek Leyzorowicz', sk, rok,
            'Berek Leyzorowicz', 'Wierzyciel', f'Wypłata 5 złp (skan #{sk})')

for sk in [77, 80, 92, 97]:
    rok = 1807 if sk == 77 else 1802
    add_occ('[Żydówka]', 'Symchowa', 'Kraśnik', 'Wierzycielka (zastaw koralików i ksiąg)', '', sk, rok,
            'Symchowa Żydówka', 'Wierzycielka', f'Wypłata 8 złp za zastaw koralików i ksiąg (skan #{sk})')

add_occ('[Urzędnik]', 'Krajkowski', 'Kraśnik', 'Autor rejestru pogrzebu Barbary Frankiewiczowej', 'Czaykowski [?]', 84, 1798,
        'Czaykowski', 'Autor rejestru', 'Rejestr pogrzebu Barbary Frankiewiczowej z 17 III 1798 (170 złp 6 gr)')

# 2. Nowe osoby z Partii 4 (spadkodawcy, rodzina Szubartowskich i Frankiewiczów, opiekunowie)
for sk in [76, 77, 80, 84, 86, 92, 96, 97, 100]:
    rok = 1807 if sk in [76, 77] else (1796 if sk == 96 else (1792 if sk == 100 else 1802))
    add_occ('Sebastian', 'Szubartowski', 'Kraśnik', 'Spadkodawca (syn Jana i Maryanny z Bańków)', '', sk, rok,
            'Sebestyan Szubartowski', 'Spadkodawca', f'Masa spadkowa po Sebestianie Szubartowskim (skan #{sk})')

for sk in [76, 77, 79, 80, 86, 90, 92, 97, 100]:
    rok = 1807 if sk in [76, 77, 79] else (1792 if sk == 100 else 1802)
    add_occ('Jan', 'Frankiewicz', 'Kraśnik', 'Spadkodawca / Pozwany w procesie z 1792 r.', '', sk, rok,
            'Jan Frankiewicz', 'Spadkodawca / Pozwany', f'Masa po Janie Frankiewiczu; w 1792 r. pozwany przez Maryannę Szubartowską (skan #{sk})')

for sk in [79, 82, 84, 98, 100]:
    rok = 1807 if sk == 79 else (1792 if sk == 100 else 1802)
    add_occ('Barbara', 'Frankiewiczowa', 'Kraśnik', 'Żona Jana Frankiewicza / Zmarła w 1798 r.', '', sk, rok,
            'Barbara Frankiewiczowa', 'Pozwana / Spadkodawczyni', f'Pozwana w 1792 r., pogrzeb 17 III 1798 r. (skan #{sk})')

for sk in [77, 79, 80, 82, 83, 92, 97, 98, 99, 100]:
    rok = 1807 if sk in [77, 79] else (1792 if sk == 100 else 1802)
    add_occ('Maryanna z Bańków', 'Szubartowska', 'Kraśnik', 'Wdowa po Janie Szubartowskim, matka Sebastiana / Powódka', 'Janowa Szubartowska', sk, rok,
            'Janowa Szubartowska / Maryanna z Bańków', 'Spadkobierczyni / Powódka', f'Wypłaty 185 złp i 120 złp, czynsz 16 złp 15 gr, powódka w 1792 r. (skan #{sk})')

add_occ('Jan', 'Szubartowski', 'Kraśnik', 'Zmarły mąż Maryanny z Bańków, ojciec Sebastiana', '', 100, 1792,
        'Jan Szubartowski', 'Zmarły spadkodawca', 'Wspomniany jako zmarły mąż Maryanny z Bańków i ojciec Sebastiana (skan #100)')

add_occ('Barbara z Musiów [?]', 'Szubartowska', 'Kraśnik', 'Żona Sebastiana Szubartowskiego (ślub 1787 r.)', 'Barbara z Musiów [?]', 100, 1787,
        'Barbara z Musiów [?] Panna', 'Małżonka', 'Poślubiona przez Sebastiana Szubartowskiego w 1787 r. (skan #100)')

for sk in [76, 79]:
    add_occ('Franciszek', 'Szwedzki', 'Kraśnik', 'Opiekun małoletnich sukcesorów (1807)', '', sk, 1807,
            'W. Pan Franciszek Szwedzki', 'Opiekun sądowy', f'Obecny przy obrachunku z 16 XI 1807 r. (skan #{sk})')

for sk in [82, 84, 85, 89, 90, 91, 96, 98]:
    rok = 1796 if sk == 96 else 1802
    add_occ('Franciszek', 'Franowski', 'Kraśnik', 'Opiekun sukcesorów Szubartowskiego i Frankiewicza', '', sk, rok,
            'Fr. Franowski', 'Opiekun', f'Opiekun rozliczający masę spadkową (skan #{sk})')

# 3. Pozostałe osoby z Partii 4
for sk in [76, 80]:
    add_occ('Herszko', 'Płemideł', 'Kraśnik', 'Nabywca winiarni i kotła gorzałczanego', 'Płomideł [?]', sk, 1807 if sk == 76 else 1802,
            'Herszko Płemideł', 'Nabywca', f'Kupił winiarnię za 405 złp i kocioł za 152 złp 25,5 gr (skan #{sk})')

for sk in [76, 77, 79, 80, 83, 92, 97, 99]:
    rok = 1807 if sk in [76, 77, 79] else 1802
    add_occ('Wojciech', 'Kępa', 'Kraśnik', 'Nabywca niwki Madejskiej / Wierzyciel / Czynszownik', '', sk, rok,
            'Wojciech Kępa', 'Nabywca / Wierzyciel', f'Niwka Madejska 370 złp, wypłata 205 złp 22,5 gr, czynsz 10 złp (skan #{sk})')

for sk in [76, 80]:
    add_occ('[Mieszczanin]', 'Pilaszkiewicz', 'Kraśnik', 'Nabywca niwek Słomkowskiej i Pankowskiej', 'Pielaszkiewicz [?]', sk, 1807 if sk == 76 else 1802,
            'Pilaszkiewicz', 'Nabywca', f'Niwka Słomkowska 500 złp, Niwka Pankowska 243 złp (skan #{sk})')

for sk in [76, 77, 79, 80, 83, 84, 92, 97, 99]:
    rok = 1807 if sk in [76, 77, 79] else 1802
    add_occ('Wojciech', 'Nowak', 'Kraśnik', 'Nabywca niwki Marszałkowskiej / Wierzyciel / Czynszownik', '', sk, rok,
            'Wojciech Nowak', 'Nabywca / Wierzyciel', f'Niwka Marszałkowska 733 złp, wypłata 769 złp, czynsz 27 złp 15 gr (skan #{sk})')

for sk in [77, 80, 92, 97]:
    add_occ('Tomasz', 'Bańka', 'Kraśnik', 'Wierzyciel masy Szubartowskiego', '', sk, 1807 if sk == 77 else 1802,
            'Tomasz Bańka', 'Wierzyciel', f'Wypłata 171 złp (skan #{sk})')

for sk in [77, 80, 92, 97]:
    add_occ('Wojciech', 'Latosiewicz', 'Kraśnik', 'Wierzyciel masy', '', sk, 1807 if sk == 77 else 1802,
            'Wojciech Latosiewicz', 'Wierzyciel', f'Wypłata 20 złp (skan #{sk})')

for sk in [77, 80, 92, 94, 97]:
    rok = 1807 if sk == 77 else (1795 if sk == 94 else 1802)
    add_occ('Józef', 'Paszkiewicz', 'Kraśnik', 'Prezydent Miasta Kraśnika / Wierzyciel masy', '', sk, rok,
            'Józef Paszkiewicz', 'Prezydent MK / Wierzyciel', f'Wierzyciel na 12 złp; w 1795 r. Prezydent MK (skan #{sk})')

for sk in [77, 80, 84, 92, 95, 97]:
    add_occ('Herszko', 'Pawłowicz', 'Kraśnik', 'Wierzyciel masy Szubartowskiego', '', sk, 1807 if sk == 77 else 1802,
            'Herszko Pawłowicz', 'Wierzyciel', f'Wypłata 48 złp + 26 złp (skan #{sk})')

for sk in [77, 80, 92, 97]:
    add_occ('Rywka', 'Szmuklerka', 'Kraśnik', 'Wierzycielka masy', '', sk, 1807 if sk == 77 else 1802,
            'Rywka Szmuklerka', 'Wierzycielka', f'Wypłata 12 złp (skan #{sk})')

for sk in [77, 78, 80, 81, 84, 92, 93, 95, 97, 98]:
    add_occ('Berko', 'Judkowicz', 'Kraśnik', 'Wierzyciel masy Szubartowskiego', '', sk, 1807 if sk in [77, 78] else 1802,
            'Berko Judkowicz', 'Wierzyciel', f'Wypłaty 10 złp i 15 złp (skan #{sk})')

for sk in [77, 80, 92, 96, 97]:
    rok = 1807 if sk == 77 else (1796 if sk == 96 else 1802)
    add_occ('Abram', 'Herszkowicz', 'Kraśnik', 'Wierzyciel masy Szubartowskiego', '', sk, rok,
            'Abram Herszkowicz', 'Wierzyciel', f'Wypłata 263 złp 15 gr za kwitem skarbowym (skan #{sk})')

for sk in [77, 81, 84, 92, 95, 98]:
    add_occ('Berko', 'Krawiec', 'Kraśnik', 'Wierzyciel (zastaw gorsetu i czapki)', '', sk, 1807 if sk == 77 else 1802,
            'Berko Krawiec', 'Wierzyciel', f'Wypłata 3 złp 16 gr za zastaw gorsetu i czapki (skan #{sk})')

for sk in [77, 81, 92, 95, 98]:
    add_occ('Dawid', 'Beniusiewicz', 'Kraśnik', 'Wierzyciel masy', 'Benias [?]', sk, 1807 if sk == 77 else 1802,
            'Dawid Beniusiewicz', 'Wierzyciel', f'Wypłata 50 złp (skan #{sk})')

for sk in [77, 81, 92, 95, 98]:
    add_occ('Abram', 'Kosymowicz', 'Kraśnik', 'Wierzyciel masy', 'Abala [?]', sk, 1807 if sk == 77 else 1802,
            'Abram Kosymowicz', 'Wierzyciel', f'Wypłata 40 złp (skan #{sk})')

for sk in [77, 81, 92, 95, 98]:
    add_occ('Moszek', 'Naftulewicz', 'Kraśnik', 'Wierzyciel masy', '', sk, 1807 if sk == 77 else 1802,
            'Moszek Naftulewicz', 'Wierzyciel', f'Wypłata 6 złp (skan #{sk})')

for sk in [78, 81, 92, 98]:
    add_occ('Rywka', 'Dziewka', 'Kraśnik', 'Wierzycielka (służba / należność)', '', sk, 1807 if sk == 78 else 1802,
            'Rywka Dziewka', 'Wierzycielka', f'Wypłata 34 złp (skan #{sk})')

for sk in [78, 81, 92, 98]:
    add_occ('[Instytucja]', 'Konwent Kraśnicki', 'Kraśnik', 'Wierzyciel kościelny masy', '', sk, 1807 if sk == 78 else 1802,
            'Konwent Kraśnicki', 'Wierzyciel instytucjonalny', f'Wypłata 210 złp (skan #{sk})')

for sk in [78, 81, 98]:
    add_occ('[Mieszczanin]', 'Leśniowski', 'Kraśnik', 'Depozytariusz legatu do Różańca', '', sk, 1807 if sk == 78 else 1802,
            'Leśniowski', 'Depozytariusz legatu', f'Legat do Różańca u Leśniowskiego i Piotra Szydłowskiego (skan #{sk})')

for sk in [78, 81, 92, 98]:
    add_occ('Szmul', 'Żydowicz', 'Kraśnik', 'Wierzyciel masy', 'Szmul Łyskowicz [?]', sk, 1807 if sk == 78 else 1802,
            'Szmul Żydowicz / Łyskowicz', 'Wierzyciel', f'Wypłata 45 złp (skan #{sk})')

for sk in [78, 81, 92, 95, 98]:
    add_occ('[Żydówka]', 'Leybusiowa Wdowa', 'Kraśnik', 'Wierzycielka masy', '', sk, 1807 if sk == 78 else 1802,
            'Leybusiowa Wdowa', 'Wierzycielka', f'Wypłata 4 złp 8 gr (skan #{sk})')

for sk in [78, 81, 92, 98]:
    add_occ('Icek', 'Lewkowicz', 'Kraśnik', 'Wierzyciel masy', '', sk, 1807 if sk == 78 else 1802,
            'Icek Lewkowicz', 'Wierzyciel', f'Wypłaty 20 złp i 8 złp (skan #{sk})')

for sk in [78, 81, 92, 98]:
    add_occ('Leyba', 'Arendarz Gorzeladowski', 'Kraśnik / Gorzeladów', 'Wierzyciel (zastaw kapoty)', '', sk, 1807 if sk == 78 else 1802,
            'Leyba Arendarz Gorzeladowski', 'Wierzyciel', f'Oddał kapotę za 15 złp (skan #{sk})')

for sk in [78, 81, 92, 98]:
    add_occ('Ela', 'Rzeźnik', 'Kraśnik', 'Wierzyciel masy', '', sk, 1807 if sk == 78 else 1802,
            'Ela Rzeźnik', 'Wierzyciel', f'Wypłata 2 złp 15 gr (skan #{sk})')

for sk in [78, 81, 92, 95, 98]:
    add_occ('Icek', 'Rabinowicz', 'Kraśnik', 'Wierzyciel masy', '', sk, 1807 if sk == 78 else 1802,
            'Icek Rabinowicz', 'Wierzyciel', f'Wypłata 9 złp (skan #{sk})')

for sk in [78, 81, 92, 98]:
    add_occ('[Mieszkaniec]', 'Zaręba z Potoka', 'Potok', 'Wierzyciel masy', '', sk, 1807 if sk == 78 else 1802,
            'Zaręba z Potoka', 'Wierzyciel', f'Wypłata 90 złp (skan #{sk})')

for sk in [78, 81, 92, 95, 98]:
    add_occ('Henryk', 'Ziemski', 'Kraśnik', 'Wierzyciel masy', '', sk, 1807 if sk == 78 else 1802,
            'Henryk Ziemski', 'Wierzyciel', f'Wypłata 1 złp 15 gr (skan #{sk})')

for sk in [78, 81, 92, 98]:
    add_occ('Tomasz', 'Grądka z Suchyni', 'Suchynia', 'Wierzyciel masy', '', sk, 1807 if sk == 78 else 1802,
            'Tomasz Grądka z Suchyni', 'Wierzyciel', f'Wypłata 72 złp (skan #{sk})')

for sk in [78, 81, 92, 98]:
    add_occ('Józef', 'Ryzikowski', 'Kraśnik', 'Wierzyciel masy', '', sk, 1807 if sk == 78 else 1802,
            'Józef Ryzikowski', 'Wierzyciel', f'Wypłata 10 złp (skan #{sk})')

for sk in [78, 81, 93, 98]:
    add_occ('[Wielmożny]', 'Słupski', 'Kraśnik', 'Wierzyciel masy', '', sk, 1807 if sk == 78 else 1802,
            'W. Słupski', 'Wierzyciel', f'Wypłata 32 złp (skan #{sk})')

for sk in [78, 81, 93, 98]:
    add_occ('Maryanna', 'Siekanówna', 'Kraśnik', 'Dziewka (wynagrodzenie za żniwo)', 'Piekarówna [?]', sk, 1807 if sk == 78 else 1802,
            'Maryanna za żniwo / Siekanówna', 'Wierzycielka', f'Wypłata 5 złp za żniwo (skan #{sk})')

for sk in [78, 81, 93, 95, 98]:
    add_occ('Izrael', 'Łyskowicz', 'Kraśnik', 'Wierzyciel masy', 'Izrael Czapnik', sk, 1807 if sk == 78 else 1802,
            'Izrael Łyskowicz', 'Wierzyciel', f'Wypłata 2 złp (skan #{sk})')

for sk in [78, 81, 84, 93, 98]:
    add_occ('Tomasz', 'Kędziora', 'Kraśnik', 'Wierzyciel masy', '', sk, 1807 if sk == 78 else 1802,
            'Tomasz Kędziora', 'Wierzyciel', f'Wypłata 8 złp 15 gr oraz 24 złp (skan #{sk})')

for sk in [79, 82, 98]:
    add_occ('Mikołaj', 'Ziemba', 'Kraśnik', 'Przechowujący obrazy do licytacji', 'Zięba', sk, 1807 if sk == 79 else 1802,
            'Mikołaj Ziemba / Zięba', 'Depozytariusz', f'Obrazy do licytowania (skan #{sk})')

for sk in [79, 82, 98]:
    add_occ('Michał', 'Bańka', 'Kraśnik', 'Wierzyciel / Krewny Szubartowskich', '', sk, 1807 if sk == 79 else 1802,
            'Michał Bańka', 'Wierzyciel / Krewny', f'Wypłata 180 złp wspólnie z Józefem Bańką (skan #{sk})')

for sk in [79, 82, 98]:
    add_occ('Józef', 'Bańka', 'Kraśnik', 'Wierzyciel / Krewny Szubartowskich', '', sk, 1807 if sk == 79 else 1802,
            'Józef Bańka', 'Wierzyciel / Krewny', f'Wypłata 180 złp wspólnie z Michałem Bańką (skan #{sk})')

for sk in [79, 82, 84, 88, 89, 90, 98]:
    add_occ('Antoni', 'Koza', 'Kraśnik', 'Wierzyciel / Odbiorca wypłat z masy', '', sk, 1807 if sk == 79 else 1802,
            'Antoni Koza', 'Wierzyciel', f'Wypłaty 90 złp, 190 złp, 210 złp 8 gr (skan #{sk})')

for sk in [79, 84, 88]:
    add_occ('Łukasz', 'Koza', 'Kraśnik', 'Wierzyciel masy', '', sk, 1807 if sk == 79 else 1802,
            'Łukasz Koza', 'Wierzyciel', f'Wypłaty 220 złp i 110 złp (skan #{sk})')

for sk in [79, 84]:
    add_occ('Jakób', 'Biegaj', 'Kraśnik', 'Wierzyciel masy (z żoną)', '', sk, 1807 if sk == 79 else 1802,
            'Jakób Biegaj', 'Wierzyciel', f'Wypłata 131 złp 8 gr i 288 złp 20 gr (skan #{sk})')

for sk in [79, 84]:
    add_occ('Jakób', 'Ćwika', 'Kraśnik', 'Wierzyciel masy', '', sk, 1807 if sk == 79 else 1802,
            'Jakób Ćwika', 'Wierzyciel', f'Ćwierć z 131 złp 8 gr oraz 60 złp (skan #{sk})')

for sk in [79, 84]:
    add_occ('[Żona Wojciecha]', 'Wojciechowa Nowakowa', 'Kraśnik', 'Wierzycielka masy', '', sk, 1807 if sk == 79 else 1802,
            'Wojciechowa Nowakowa', 'Wierzycielka', f'Wypłata 36 złp (skan #{sk})')

for sk in [79, 84]:
    add_occ('Maryanna', 'Szubartowska', 'Kraśnik', 'Sukcesorka (wypłata za futro)', '', sk, 1807 if sk == 79 else 1802,
            'Maryanna Szubartowska', 'Sukcesorka', f'Wypłata 108 złp za futro i 155 złp (skan #{sk})')

add_occ('Fajda', 'Berkowicz', 'Kraśnik', 'Wierzyciel masy', '', 84, 1802, 'Fajda Berkowicz', 'Wierzyciel', 'Wypłata 25 złp')
add_occ('Rywka', 'Berkowicz', 'Kraśnik', 'Wierzycielka masy', '', 84, 1802, 'Rywka Berkowicz', 'Wierzycielka', 'Wypłata 12 złp')
add_occ('Chwala', 'Beniusiewicz', 'Kraśnik', 'Wierzyciel masy', '', 84, 1802, 'Chwala Beniusiewicz', 'Wierzyciel', 'Wypłata 40 złp')
add_occ('[Żyd]', 'Buba', 'Kraśnik', 'Wierzyciel masy', '', 84, 1802, 'Buba', 'Wierzyciel', 'Wypłata 32 złp')
add_occ('[Żyd]', 'Buba', 'Kraśnik', 'Wierzyciel masy', '', 95, 1802, 'Buba', 'Wierzyciel', 'Pozycja 32 złp w rejestrze hebrajskim')
add_occ('[Żyd]', 'Chaskiel', 'Kraśnik', 'Wierzyciel masy', '', 84, 1802, 'Chaskiel', 'Wierzyciel', 'Wypłata 8 złp')
add_occ('Berko', 'Baran', 'Kraśnik', 'Wierzyciel masy', '', 84, 1802, 'Berko Baran', 'Wierzyciel', 'Wypłata 15 gr')
add_occ('Franciszek', 'Dymek', 'Kraśnik', 'Wierzyciel masy', '', 84, 1802, 'Franciszek Dymek', 'Wierzyciel', 'Wypłata 25 złp')
add_occ('Lipa', 'Hercykowicz', 'Kraśnik', 'Wierzyciel masy', '', 84, 1802, 'Lipa Hercykowicz', 'Wierzyciel', 'Wypłata 105 złp z Berkiem Judkowiczem')
add_occ('Stanisław', 'Kędziora', 'Kraśnik', 'Wierzyciel / Sukcesor', '', 84, 1802, 'Stanisław Kędziora', 'Wierzyciel', 'Wypłata 240 złp')

for sk in [86, 87, 88, 91]:
    add_occ('Tomasz', 'Szubartowski', 'Kraśnik', 'Sukcesor, autor supliki z 31 III 1802 r.', '', sk, 1802,
            'Tomasz Szubartowski', 'Sukcesor / Autor supliki', f'Reprezentant sukcesorów w suplice i obrachunku (skan #{sk})')

add_occ('Walenty', 'Szubartowski', 'Kraśnik', 'Sukcesor Szubartowskich', '', 88, 1802, 'Walenty Szubartowski', 'Sukcesor', 'Rozchód z masy u Gąski')
add_occ('[Mieszczanin]', 'Wiatrek', 'Kraśnik', 'Odbiorca z masy u Gąski', '', 88, 1802, 'Wiatrek', 'Wierzyciel', 'Rozchód z masy u Gąski')

for sk in [88, 89, 91]:
    add_occ('[Mieszczanin]', 'Drążan', 'Kraśnik', 'Ojciec trzech córek (sukcesorów)', '', sk, 1802,
            'Drążan', 'Ojciec sukcesorek', f'Wypłaty dla córek Drążana 51 złp i 560 złp 25 gr (skan #{sk})')

add_occ('Franciszka', 'Drążanówna', 'Kraśnik', 'Córka Drążana, sukcesorka', '', 89, 1802, 'Córka Franciszka Drążana', 'Sukcesorka', 'Wypłata 51 złp')
add_occ('Antoni', 'Łazarz', 'Kraśnik', 'Wierzyciel wypłacony przez Franowskiego', '', 89, 1802, 'Antoni Łazarz', 'Wierzyciel', 'Wypłata 200 złp')
add_occ('Jakób', 'Młynarz', 'Kraśnik', 'Wierzyciel wypłacony przez Franowskiego', '', 89, 1802, 'Jakub Młynarz', 'Wierzyciel', 'Wypłata 200 złp')
add_occ('Józef', 'Szubartowski', 'Kraśnik', 'Sukcesor Szubartowskich', '', 89, 1802, 'Józef Szubartowski', 'Sukcesor', 'Wypłata 240 złp 6 gr')
add_occ('Kazimierz', 'Szubartowski', 'Kraśnik', 'Sukcesor Szubartowskich', '', 89, 1802, 'Kazimierz Szubartowski', 'Sukcesor', 'Wypłata 320 złp 8 gr')
add_occ('Jakób', 'Bańka', 'Kraśnik', 'Sukcesor / Odbiorca wypłaty', 'Bańczyn', sk if False else 89, 1802, 'Jakub Bańczyn [Bańka]', 'Sukcesor', 'Wypłata 240 złp 7 gr')
add_occ('Stach', 'Łazenek', 'Kraśnik', 'Pełnomocnik B. Jaworzy [?]', '', 89, 1802, 'Stach Łazenek', 'Pełnomocnik', 'Wypłata 240 złp 7 gr dla B. Jaworzy [?]')
add_occ('B.', 'Jaworza', 'Kraśnik', 'Sukcesor / Odbiorca przez Stacha Łazenka', 'Jaworza [?]', 89, 1802, 'B. Jaworza [?]', 'Sukcesor', 'Kwota 240 złp 7 gr przez Stacha Łazenka')

for sk in [89, 91]:
    add_occ('Sebastian', 'Majewski', 'Kraśnik', 'Ojciec dzieci-sukcesorów', '', sk, 1802,
            'Sebestyan Majewski', 'Opiekun dzieci', f'Spadek dla dzieci 320 złp, wypłaty i prowizja (skan #{sk})')

add_occ('[Mieszczanin]', 'Kozik', 'Kraśnik', 'Płatnik należności za konia', '', 93, 1802, 'Kozik', 'Płatnik', '3 złp 22 gr dla Piotra Szydłowskiego od Kozika')
add_occ('Judka', 'Bas', 'Kraśnik', 'Wierzyciel w rejestrze hebrajskim', '', 95, 1802, 'Judka Bas', 'Wierzyciel', 'Pozycja 12 złp w rejestrze hebrajskim')
add_occ('Zijo', 'Herszkowicz', 'Kraśnik', 'Wierzyciel w rejestrze hebrajskim', 'Zysk [?]', 95, 1802, 'Zijo Herszkowicz', 'Wierzyciel', 'Pozycja 8 złp w rejestrze hebrajskim')
add_occ('Maciej', 'Gąska', 'Kraśnik', 'Zaprzysięgający taksację rzeczy Szubartowskich', '', 97, 1802, 'Maciej Gąska', 'Świadek / Taksujący', 'Zaprzysiężenie rzeczy po Sebestianie Szubartowskim (336 złp 25,5 gr)')
add_occ('[Żyd]', 'Nachma', 'Kraśnik', 'Nabywca winiarni', '', 97, 1802, 'Żyd Nachma', 'Nabywca', 'Winiarnia za 405 złp')
add_occ('Franciszek', 'Baraniewicz', 'Kraśnik', 'Opiekun mieszczan kraśnickich, asystent powódki', 'Barankiewicz [?]', 100, 1792, 'Franciszek Baraniewicz', 'Opiekun prawny', 'Asystent Maryanny z Bańków Szubartowskiej w 1792 r.')

with open('gen_data_j22_part4.json', 'w', encoding='utf-8') as f:
    json.dump(gen_data, f, ensure_ascii=False, indent=2)

# Eksport CSV (9 kolumn, średnik, UTF-8-SIG, zgodnie ze SKILL.md)
with open('krasnik_j22_slownik_genealogiczny.csv', 'w', encoding='utf-8-sig', newline='') as f:
    writer = csv.writer(f, delimiter=';')
    writer.writerow([
        'Lp', 'Nazwisko', 'Imię', 'Miejsce', 'Funkcja / Rola',
        'Warianty nazwiska', 'Skany', 'Zakres lat', 'Liczba wystąpień'
    ])
    for p in gen_data:
        writer.writerow([
            p['lp'],
            p['nazwisko'],
            p['imie'],
            p['miejsce'],
            p['funkcja'].replace(']; ', '], '),
            p['wariant_nazwiska'],
            p['skany_roboczo'],
            p['zakres_lat'],
            p['liczba_wystapien']
        ])

print(f"Zapisano gen_data_j22_part4.json: {len(gen_data)} profili, {sum(p['liczba_wystapien'] for p in gen_data)} wystąpień.")
