import csv
import json
import re

with open('gen_data_j22_part5.json', 'r', encoding='utf-8') as f:
    gen_data = json.load(f)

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
        existing_vars = [v.strip() for v in p['wariant_nazwiska'].split(',') if v.strip()]
        for v in [w.strip() for w in wariant.split(',') if w.strip()]:
            if v not in existing_vars:
                existing_vars.append(v)
        p['wariant_nazwiska'] = ', '.join(existing_vars)
        if funkcja and funkcja not in p['funkcja']:
            p['funkcja'] = f"{p['funkcja']} / {funkcja}"
        p['wystapienia'].append({
            'skan': skan,
            'rok': str(rok),
            'zapis_oryginalny': zapis_oryg,
            'rola': rola,
            'kwota_ctx': ctx
        })
        p['liczba_wystapien'] = len(p['wystapienia'])
        years = [int(m) for w in p['wystapienia'] for m in re.findall(r'\d{4}', str(w['rok']))]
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
        min_rok = min(yr_nums) if yr_nums else 1793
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


# === Istniejące osoby w Partii 6 (#126–#143) ===
for sk in [126, 134, 136, 137, 139]:
    add_occ('Franciszek', 'Franowski', 'Kraśnik', 'Ekonom / Opiekun sukcesorów', '', sk, 1793 if sk == 126 else 1806,
            'Fr. Franowski', 'Opiekun / Ekonom', f'Rozliczenie masy Szubartowskiego (skan #{sk})')

for sk in [126, 127, 128, 131, 134, 140, 141]:
    rok = 1771 if sk in [127, 128] else (1806 if sk == 134 else 1793)
    rola = 'Wójt MK (1771)' if sk in [127, 128] else 'Spadkodawca'
    add_occ('Sebastian', 'Szubartowski', 'Kraśnik', 'Wójt MK (1771) / Spadkodawca', '', sk, rok,
            'Sebestyan Szubartowski', rola, f'Akta z 1771 r. lub masa spadkowa (skan #{sk})')

for sk in [126, 131, 132, 140, 141]:
    add_occ('Jan', 'Frankiewicz', 'Kraśnik', 'Mąż 2° v. Barbary z Busiów', '', sk, 1793,
            'Jan Frankiewicz', 'Spadkodawca / Strona', f'Masa i wymiana kotła (skan #{sk})')

for sk in [127, 128, 132]:
    add_occ('Józef', 'Paszkiewicz', 'Kraśnik', 'Prezydent Kraśnicki (1771) / Wierzyciel', '', sk, 1771 if sk in [127, 128] else 1793,
            'Józef Paszkiewicz', 'Prezydent MK / Wierzyciel', f'Akt z 1771 r. lub ekspensa 12 złp (skan #{sk})')

for sk in [127, 128, 130, 131, 132, 134, 135, 139]:
    rok = 1771 if sk in [127, 128] else (1790 if sk == 130 else (1806 if sk in [134, 135, 139] else 1793))
    add_occ('Jakób', 'Gąska', 'Kraśnik', 'Ławnik przysięgły (1771, 1790) / Nabywca domostwa', '', sk, rok,
            'Jakób Gąska', 'Ławnik / Rozliczany', f'Urzędnik lub rozliczenie 1607 złp (skan #{sk})')

for sk in [128, 132]:
    add_occ('Wojciech', 'Latosiewicz', 'Kraśnik', 'Ławnik przysięgły (1771) / Wierzyciel', '', sk, 1771 if sk == 128 else 1793,
            'Wojciech Latosiewicz', 'Ławnik / Wierzyciel', f'Ławnik w 1771 r., wierzyciel 20 złp (skan #{sk})')

for sk in [130, 132, 133, 134, 139]:
    rok = 1790 if sk == 130 else (1806 if sk in [134, 139] else 1793)
    add_occ('Błażej', 'Chruścielewski', 'Kraśnik', 'Wójt MK (1790) / Rozliczany opiekun', '', sk, rok,
            'Błażej Chruścielewski', 'Wójt / Opiekun', f'Rozliczenie masy i prowizji (skan #{sk})')

for sk in [130, 140, 141]:
    add_occ('Paweł', 'Pielaszkiewicz', 'Kraśnik', 'Ławnik przysięgły (1790, 1793)', 'Paweł Pilaszkiewicz', sk, 1790 if sk == 130 else 1793,
            'Paweł Pielaszkiewicz', 'Ławnik przysięgły', f'Obecny przy intromisji/ważeniu kotła (skan #{sk})')

add_occ('Walenty', 'Pielaszkiewicz', 'Kraśnik', 'Prezydent Kraśnika (1790)', '', 130, 1790, 'Walenty Pielaszkiewicz', 'Prezydent MK', 'Obecny przy sprzedaży 15 IV 1790 r.')
add_occ('Stanisław', 'Sadowski', 'Kraśnik', 'Ławnik przysięgły (1790)', '', 130, 1790, 'Stanisław Sadowski', 'Ławnik przysięgły', 'Obecny przy sprzedaży 15 IV 1790 r.')
add_occ('Marcin', 'Wilczyński', 'Kraśnik', 'Prezydent / Ławnik (1790)', '', 130, 1790, 'Marcin Wilczyński', 'Urzędnik miejski', 'Obecny przy sprzedaży 15 IV 1790 r.')
add_occ('Kasper', 'Kotłan', 'Kraśnik', 'Ławnik przysięgły (1790)', '', 130, 1790, 'Kasper Kotłan', 'Ławnik przysięgły', 'Obecny przy sprzedaży 15 IV 1790 r.')

for sk in [131, 132]:
    add_occ('Barbara', 'Frankiewiczowa', 'Kraśnik', 'Żona 1° v. Sebastiana Szubartowskiego, 2° v. Jana Frankiewicza', '', sk, 1793,
            'Barbara z Busiów', 'Strona', f'Rozliczenie masy (skan #{sk})')

for sk in [132, 133, 135, 139]:
    rok = 1805 if sk in [135, 139] else 1793
    add_occ('Maryanna z Bańków', 'Szubartowska', 'Kraśnik', 'Wdowa po Janie Szubartowskim (zm. 1805)', '', sk, rok,
            'Janowa Szubartowska', 'Wierzycielka / Zmarła (1805)', f'Pogrzeb w 1805 r. za 145 złp (skan #{sk})')

add_occ('Tomasz', 'Bańka', 'Kraśnik', 'Wierzyciel masy', '', 132, 1793, 'Tomasz Bańka', 'Wierzyciel', '171 złp')
add_occ('Wojciech', 'Kępa', 'Kraśnik', 'Wierzyciel masy', '', 132, 1793, 'Wojciech Kępa', 'Wierzyciel', '205 złp 22 gr')
add_occ('Wojciech', 'Nowak', 'Kraśnik', 'Wierzyciel masy', '', 132, 1793, 'Wojciech Nowak', 'Wierzyciel', '769 złp')
add_occ('[Żydówka]', 'Symchowa', 'Kraśnik', 'Wierzycielka masy', 'Dworka Symchowa', 132, 1793, 'Symchowa Dworka', 'Wierzycielka', '8 złp')
add_occ('Herszko', 'Pawłowicz', 'Kraśnik', 'Wierzyciel masy', '', 132, 1793, 'Herszko Pawłowicz', 'Wierzyciel', '48 złp')
add_occ('Rywka', 'Szmuklerka', 'Kraśnik', 'Wierzycielka masy', '', 132, 1793, 'Rywka Szmuklerka', 'Wierzycielka', '12 złp')
for sk in [132, 133]:
    add_occ('Berko', 'Judkowicz', 'Kraśnik', 'Wierzyciel masy', '', sk, 1793, 'Berko Judkowicz', 'Wierzyciel', f'Wypłata 10/15 złp (skan #{sk})')
add_occ('Abram', 'Herszkowicz', 'Kraśnik', 'Wierzyciel masy', '', 132, 1793, 'Abram Herszkowicz', 'Wierzyciel', '263 złp')
add_occ('Izrael', 'Łyskowicz', 'Kraśnik', 'Wierzyciel masy', 'Izrael Czapnik', 132, 1793, 'Izrael Czapnik', 'Wierzyciel', 'Oddalony / 2 złp')
add_occ('Berko', 'Krawiec', 'Kraśnik', 'Wierzyciel masy', '', 132, 1793, 'Berko Krawiec', 'Wierzyciel', '3 złp 16 gr')
add_occ('Dawid', 'Beniusiewicz', 'Kraśnik', 'Wierzyciel masy', '', 132, 1793, 'Dawid Beniusiewicz', 'Wierzyciel', '50 złp')
add_occ('Herszko', 'Krawiec', 'Kraśnik', 'Wierzyciel masy', '', 132, 1793, 'Herszko Krawiec', 'Wierzyciel', '50 złp')
add_occ('Abram', 'Kosymowicz', 'Kraśnik', 'Wierzyciel masy', '', 132, 1793, 'Abram Kosymowicz', 'Wierzyciel', '40 złp')
add_occ('Moszek', 'Naftulewicz', 'Kraśnik', 'Wierzyciel masy', '', 132, 1793, 'Moszek Naftulewicz', 'Wierzyciel', '6 złp')
add_occ('Rywka', 'Dziewka', 'Kraśnik', 'Wierzycielka masy', '', 132, 1793, 'Rywka Dziewka', 'Wierzycielka', '34 złp')
add_occ('[Instytucja]', 'Konwent Kraśnicki', 'Kraśnik', 'Wierzyciel kościelny', '', 132, 1793, 'Konwent Kraśnicki', 'Wierzyciel instytucjonalny', '210 złp')
add_occ('Berek', 'Leyzerowicz', 'Kraśnik', 'Wierzyciel masy', '', 132, 1793, 'Berek Leyzerowicz', 'Wierzyciel', '5 złp')
add_occ('Szmul', 'Żydowicz', 'Kraśnik', 'Wierzyciel masy', 'Szmul Łyskowicz', 132, 1793, 'Szmul Łyskowicz', 'Wierzyciel', '45 złp')

add_occ('[Żydówka]', 'Leybusiowa Wdowa', 'Kraśnik', 'Wierzycielka masy', '', 133, 1793, 'Leybusiowa Wdowa', 'Wierzycielka', '4 złp')
add_occ('Icek', 'Lewkowicz', 'Kraśnik', 'Wierzyciel masy', '', 133, 1793, 'Icek Lewkowicz', 'Wierzyciel', '20 + 8 złp')
add_occ('Leyba', 'Arendarz Gorzeladowski', 'Kraśnik / Gorzeladów', 'Wierzyciel masy', '', 133, 1793, 'Leyba Gorzeladowski', 'Wierzyciel', '15 złp')
add_occ('Henryk', 'Leyzor', 'Kraśnik', 'Wierzyciel masy', 'Hercykowa Leyzorowiczowa', 133, 1793, 'Hercykowa Leyzorowiczowa', 'Wierzycielka', '4 złp')
add_occ('Ela', 'Rzeźnik', 'Kraśnik', 'Wierzyciel masy', 'Ela Baran', 133, 1793, 'Ela Baran Rzeźnik', 'Wierzyciel', '2 złp 15 gr')
add_occ('Icek', 'Rabinowicz', 'Kraśnik', 'Wierzyciel masy', '', 133, 1793, 'Icek Rabinowicz', 'Wierzyciel', '9 złp')
add_occ('[Mieszkaniec]', 'Zaręba z Potoka', 'Potok', 'Wierzyciel masy', '', 133, 1793, 'Wojciech Zaręba z Potoka', 'Wierzyciel', '90 złp')
add_occ('Henryk', 'Ziemski', 'Kraśnik', 'Wierzyciel masy', 'Hercyk Ziemski', 133, 1793, 'Hercyk Ziemski', 'Wierzyciel', '1 złp 15 gr')
add_occ('Tomasz', 'Grądka z Suchyni', 'Suchynia', 'Wierzyciel masy', '', 133, 1793, 'Tomasz Grądka z Suchyni', 'Wierzyciel', '72 złp')
add_occ('Józef', 'Ryzikowski', 'Kraśnik', 'Wierzyciel masy', '', 133, 1793, 'Józef Ryzikowski', 'Wierzyciel', '10 złp')
add_occ('[Wielmożny]', 'Słupski', 'Kraśnik', 'Wierzyciel masy', '', 133, 1793, 'W. Słupski', 'Wierzyciel', '32 złp')
add_occ('Maryanna', 'Siekanówna', 'Kraśnik', 'Żona Mielcarza (za żniwo)', 'Maryanna żona Mielcarza', 133, 1793, 'Maryanna żona Mielcarza', 'Wierzycielka', '5 złp za żniwo')
add_occ('Piotr', 'Szydłowski', 'Kraśnik', 'Wierzyciel masy', '', 133, 1793, 'Piotr Szydłowski', 'Wierzyciel', '25 złp')
add_occ('Tomasz', 'Kędziora', 'Kraśnik', 'Wierzyciel masy', '', 133, 1793, 'Tomasz Kędziora', 'Wierzyciel', '8 złp 15 gr')

for sk in [133, 135, 138]:
    add_occ('Antoni', 'Koza', 'Kraśnik', 'Wierzyciel / Ojciec 2 córek i syna', '', sk, 1794 if sk == 135 else 1806,
            'Antoni Koza', 'Wierzyciel / Odbiorca', f'Wypłaty z masy i dla dzieci (skan #{sk})')

for sk in [133, 135]:
    add_occ('Łukasz', 'Koza', 'Kraśnik', 'Wierzyciel masy', '', sk, 1794 if sk == 135 else 1793,
            'Łukasz Koza', 'Wierzyciel', f'Wypłata 100–220 złp (skan #{sk})')

for sk in [133, 134, 135]:
    add_occ('Jakób', 'Biegaj', 'Kraśnik', 'Wierzyciel / Opiekun dzieci Wiatka', '', sk, 1794 if sk == 135 else 1793,
            'Jakób Biegaj', 'Wierzyciel / Opiekun', f'131 złp 10 gr lub 100 złp na dzieci Wiatka (skan #{sk})')

add_occ('[Mieszczanin]', 'Wiatrek', 'Kraśnik', 'Ojciec dzieci (spadkobierców)', 'Wiatek', 135, 1794, 'Wiatek', 'Ojciec sukcesorów', '100 złp na dzieci przez Jakóba Biegaja')
add_occ('Franciszka', 'Drążanówna', 'Kraśnik', 'Córka Drążana, sukcesorka', '', 135, 1800, 'Franciszka Drążanówna', 'Sukcesorka', 'Wypłaty w 1797 i 1800 r. (40 + 140 + 52,5 złp)')
add_occ('Tomasz', 'Szubartowski', 'Kraśnik', 'Sukcesor Szubartowskich', '', 135, 1800, 'Tomasz Szubartowski', 'Sukcesor', 'Wypłaty 50 złp (1798) i 190 złp (1800)')

for sk in [135, 139]:
    add_occ('Walenty', 'Szubartowski', 'Kraśnik', 'Sukcesor Szubartowskich', '', sk, 1806, 'Walenty Szubartowski', 'Sukcesor', f'40 złp (skan #{sk})')

for sk in [136, 137]:
    add_occ('Antoni', 'Łazarz', 'Kraśnik', 'Wierzyciel wypłacony przez Franowskiego', '', sk, 1806, 'Antoni Łazarz', 'Wierzyciel', '200 złp 6,5 gr')
    add_occ('Józef', 'Szubartowski', 'Kraśnik', 'Sukcesor Szubartowskich', '', sk, 1806, 'Józef Szubartowski', 'Sukcesor', '240 złp 6,5 gr')
    add_occ('Kazimierz', 'Szubartowski', 'Kraśnik', 'Sukcesor Szubartowskich', '', sk, 1806, 'Kazimierz Szubartowski', 'Sukcesor', '320 złp 8,5 gr')
    add_occ('Jakób', 'Bańka', 'Kraśnik', 'Mąż sukcesorki', '', sk, 1806, 'Jakub Bańka (żona)', 'Mąż sukcesorki', '240 złp 6,5 gr dla żony')
    add_occ('Maciej', 'Szubartowski', 'Kraśnik', 'Ojciec córek-sukcesorek', '', sk, 1806, 'Maciej Szubartowski (córki)', 'Ojciec sukcesorek', '240 złp 1/3 gr na córki')

for sk in [136, 137, 138]:
    add_occ('Sebastian', 'Majewski', 'Kraśnik', 'Ojciec dzieci (Jana i Tekli)', '', sk, 1806, 'Sebestyan Majewski', 'Ojciec sukcesorów', f'Spadek dla Jana i Tekli (skan #{sk})')

for sk in [135, 136, 137, 138]:
    add_occ('[Mieszczanin]', 'Drążan', 'Kraśnik', 'Ojciec 3 córek (Agnieszki, Franciszki, Katarzyny)', '', sk, 1806,
            'Drążan', 'Ojciec sukcesorek', f'Dział córek Drążana (skan #{sk})')

# === Nowe osoby w Partii 6 (#126–#143) ===
for sk in [127, 128]:
    add_occ('Maciej', 'Rycyk', 'Kraśnik', 'Ławnik przysięgły kraśnicki (1771)', '', sk, 1771, 'Maciej Rycyk', 'Ławnik przysięgły', f'Akt z 1771 r. (skan #{sk})')
    add_occ('Franciszka', 'Zającowa', 'Kraśnik', 'Wdowa (zm. 1771 na Podwalu)', '', sk, 1771, 'Franciszka Zającowa', 'Zmarła', f'Chałupka na Podwalu sprzedana za 36 złp (skan #{sk})')
    add_occ('[Pisarz]', 'J. Śliwiński', 'Kraśnik', 'Pisarz miejski kraśnicki (1771)', '', sk, 1771, 'J. Śliwiński Pisarz Mieyski', 'Pisarz miejski', f'Wydał ekstrakt z protokołu (skan #{sk})')

for sk in [127, 128, 129]:
    add_occ('Łukasz', 'Zdybiel', 'Kraśnik', 'Mąż Teresy z Młynarczyków, nabywca chałupki (1771)', '', sk, 1771, 'Łukasz Zdybiel', 'Nabywca', f'Chałupka na Podwalu za 36 złp (skan #{sk})')
    add_occ('Teresa z Młynarczyków', 'Zdybielowa', 'Kraśnik', 'Żona Łukasza Zdybiela (1771)', '', sk, 1771, 'Teresa z Młynarczyków', 'Nabywczyni', f'Chałupka na Podwalu za 36 złp (skan #{sk})')

add_occ('Piotr', 'Potokiewicz', 'Kraśnik', 'Burmistrz kraśnicki (1771)', 'Potkiewicz [?]', 128, 1771, 'Piotr Potokiewicz Burmistrz', 'Burmistrz', 'Skład sądu w 1771 r.')
add_occ('Sebastian', 'Sienkiewicz', 'Kraśnik', 'Burmistrz kraśnicki (1771)', '', 128, 1771, 'Sebestyan Sienkiewicz Burmistrz', 'Burmistrz', 'Skład sądu w 1771 r.')

add_occ('Grzegorz', 'Żyb', 'Kraśnik (Podlesie)', 'Przedmieszczanin z Podlesia, sprzedawca chałupki (1790)', '', 130, 1790, 'Grzegorz Żyb', 'Sprzedawca', 'Chałupka na Podlesiu za 210 złp')
add_occ('Katarzyna', 'Żybowa', 'Kraśnik (Podlesie)', 'Żona Grzegorza Żyba (1790)', 'Małgorzata Kadeńska [?]', 130, 1790, 'Katarzyna Żybowa', 'Sprzedawczyni', 'Chałupka na Podlesiu za 210 złp')
add_occ('Agnieszka', 'Wilkowa', 'Kraśnik (Podlesie)', 'Wdowa, nabywczyni chałupki na Podlesiu (1790)', '', 130, 1790, 'Agnieszka Wilkowa Wdowa', 'Nabywczyni', 'Kupno chałupki za 210 złp')
add_occ('Grzegorz', 'Latusiewicz', 'Kraśnik', 'Ławnik przysięgły (1790)', '', 130, 1790, 'Grzegorz Latusiewicz', 'Ławnik przysięgły', 'Skład sądu 15 IV 1790 r.')
add_occ('Jan', 'Marczyński', 'Kraśnik', 'Ławnik przysięgły (1790)', '', 130, 1790, 'Jan Marczyński', 'Ławnik przysięgły', 'Skład sądu 15 IV 1790 r.')
add_occ('Wojciech', 'Lubliński', 'Kraśnik', 'Woźny miejski kraśnicki (1790)', '', 130, 1790, 'Wojciech Lubliński Woźny Mieyski', 'Woźny miejski', 'Dokonał intromisji 15 IV 1790 r.')

add_occ('Jakób', 'Ciesielski', 'Kraśnik', 'Odbiorca z masy na Agnieszkę Ciesielską', '', 133, 1793, 'Jakób Ciesielski', 'Opiekun / Odbiorca', '30 złp dla Agnieszki Ciesielskiej')
add_occ('Agnieszka', 'Ciesielska', 'Kraśnik', 'Sukcesorka / Odbiorczyni działu (1793)', '', 133, 1793, 'Agnieszka Ciesielska', 'Sukcesorka', '30 złp przez Jakóba Ciesielskiego')

for sk in [135, 136, 137]:
    add_occ('Agnieszka', 'Drążanówna', 'Kraśnik', 'Córka Drążana, sukcesorka (ślub ok. 1799)', '', sk, 1799 if sk == 135 else 1806,
            'Agnieszka Drążanówna', 'Sukcesorka', f'Wypłaty w 1799 i 1800 r. (skan #{sk})')

for sk in [136, 137]:
    add_occ('Katarzyna', 'Drążanówna', 'Kraśnik', 'Córka Drążana, sukcesorka', '', sk, 1806, 'Katarzyna Drążanówna', 'Sukcesorka', f'Wypłata z Franowskiego (skan #{sk})')
    add_occ('[Żona Palucha]', 'Paluchowa', 'Kraśnik', 'Odbiorczyni 200 złp od Franowskiego', '', sk, 1806, 'Paluchowa żona', 'Sukcesorka / Wierzycielka', f'200 złp (skan #{sk})')

for sk in [135, 138]:
    add_occ('Jan', 'Majewski', 'Kraśnik', 'Syn Sebastiana Majewskiego, sukcesor', '', sk, 1802 if sk == 135 else 1806,
            'Jan Majewski', 'Sukcesor', f'Wypłata 145 złp w 1802 r. (skan #{sk})')

add_occ('Tekla', 'Majewska', 'Kraśnik', 'Córka Sebastiana Majewskiego, sukcesorka', '', 138, 1806, 'Tekla Majewska', 'Sukcesorka', 'Należne 145 złp + prowizja')
add_occ('Wojciechowa', 'Łukasikowa', 'Kraśnik', 'Siostra Busiów, sukcesorka po Frankiewiczowej', '', 139, 1806, 'Wojciechowa Łukasikowa', 'Sukcesorka', 'Udział w reszcie po Barbarze z Busiów')
add_occ('Franciszek', 'Frankiewicz', 'Kraśnik', 'Sukcesor po Janie i Barbarze Frankiewiczach', '', 139, 1806, 'Franciszek Frankiewicz', 'Sukcesor', '100 złp z reszty masy')
add_occ('Andrzej', 'Zdybiel', 'Kraśnik', 'Ławnik miejski kraśnicki (1793)', '', 140, 1793, 'Andrzej Zdybiel Ławnik', 'Ławnik przysięgły', 'Ważenie kotła 24 V 1793 r.')
add_occ('Paweł', 'Herszkowicz', 'Kraśnik', 'Obywatel miasta Kraśnika (1793)', 'Herszko Lawelowicz [?]', 140, 1793, 'Paweł Herszkowicz', 'Świadek', 'Obecny przy ważeniu kotła 24 V 1793 r.')
add_occ('Feliks', 'Hierosz', 'Kraśnik', 'Pisarz kancelarii miejskiej kraśnickiej (1793)', 'Hierosz [?]', 140, 1793, 'Felix Hierosz M.K. Cancell.', 'Pisarz kancelarii', 'Adnotacja o ważeniu kotła 24 V 1793 r.')

with open('gen_data_j22_part6.json', 'w', encoding='utf-8') as f:
    json.dump(gen_data, f, ensure_ascii=False, indent=2)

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

print(f"Zapisano gen_data_j22_part6.json: {len(gen_data)} profili, {sum(p['liczba_wystapien'] for p in gen_data)} wystąpień.")
