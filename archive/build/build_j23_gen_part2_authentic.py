import csv
import json
import re

with open('gen_data_j23_part1.json', 'r', encoding='utf-8') as f:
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
        min_rok = min(yr_nums) if yr_nums else 1682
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


# Skan #26
add_occ('Marcin', 'Sitarski', 'Kraśnik', 'Prokonsul kraśnicki (1682) / Pozwany w procesach', '', 26, 1670, 'Martinus Sitarski', 'Pozwany', 'Spór z Żydem Haimem o poduszkę')
add_occ('[Żyd]', 'Haim', 'Kraśnik', 'Powód w sprawie przeciwko Marcinowi Sitarskiemu', 'Chain [?]', 26, 1670, 'Infidus Judaeus Haim', 'Powód', 'Dekret o poduszkę')
add_occ('[Żyd]', 'Kacper Pinkwas', 'Kraśnik', 'Świadek', '', 26, 1670, 'Kacper Żyd Pinkwas', 'Świadek', 'Zeznanie o koniu')
add_occ('Krystyna', 'Ćwiklina', 'Kraśnik', 'Protestująca w imieniu zięcia Pawła (1670)', '', 26, 1670, 'Christina Ćwiklina', 'Protestująca', 'Sprawa przeciwko Zofii Pankowej')
add_occ('Paweł', 'Swozey', 'Kraśnik', 'Zięć Krystyny Ćwikliny (1670)', 'Swozey [?]', 26, 1670, 'Paweł Swozey [?]', 'Zięć powódki', 'Wzmianka w protestacji z 1670 r.')
add_occ('Zofia', 'Pankowa', 'Kraśnik', 'Pozwana o wyzwiska (1670)', '', 26, 1670, 'Zophia Pankowa', 'Pozwana', 'Protestacja K. Ćwikliny')
add_occ('Wojciech', 'Piasecki', 'Kraśnik', 'Powód', '', 26, 1670, 'Albertus Piasecki', 'Powód', 'Sprawa z Jakubem Lisem')
add_occ('Jakub', 'Lisek', 'Kraśnik', 'Pozwany', 'Lis', 26, 1670, 'Jacobus Lis', 'Pozwany', 'Dylacja na świadków')

# Skan #27
for sk in [27, 28, 35, 38, 40, 42, 43, 46, 48]:
    add_occ('Jakub', 'Lisek', 'Kraśnik', 'Pozwany / Strona w procesach (1682)', 'Lis', sk, 1682, 'Jacobus Lis', 'Pozwany / Powód', f'Proces z Piaseckim i Maślarczykami (skan #{sk})')

for sk in [27, 28, 31, 41, 46]:
    add_occ('Wojciech', 'Piasecki', 'Kraśnik', 'Powód / Świadek', '', sk, 1682, 'Albertus Piasecki', 'Powód / Świadek', f'Sprawy z Lisem i Maślarczykami (skan #{sk})')

for sk in [27, 29, 33, 40, 41, 45, 46, 47]:
    add_occ('Jan', 'Grudniewicz', 'Kraśnik', 'Prokonsul / Plenipotent Katarzyny Parsiny', '', sk, 1682, 'Joannes Grudniewicz', 'Prokonsul / Plenipotent', f'Proces przeciwko Marcinowi Sitarskiemu (skan #{sk})')

for sk in [27, 29, 32, 39, 44, 45, 47, 48]:
    add_occ('Katarzyna', 'Parsina', 'Kraśnik', 'Wdowa, powódka przeciwko Marcinowi Sitarskiemu', '', sk, 1682, 'Catharina Parsina', 'Powódka', f'Spór o sukcesję z Sitarskim (skan #{sk})')

for sk in [27, 33, 37, 39, 40, 41, 44, 45, 46, 47, 48]:
    add_occ('Marcin', 'Sitarski', 'Kraśnik', 'Prokonsul kraśnicki / Pozwany (banicja 1682)', '', sk, 1682, 'Martinus Sitarski', 'Pozwany / Prokonsul', f'Proces z Katarzyną Parsiną i J. Grudniewiczem (skan #{sk})')

add_occ('Wojciech', 'Kominkowic', 'Kraśnik', 'Pozwany', '', 27, 1682, 'Albertus Kominkowic', 'Pozwany', 'Kontumacja na instancję W. Krogaja')
add_occ('Wojciech', 'Krogaj', 'Kraśnik', 'Powód', '', 27, 1682, 'Wojciech Krogaj', 'Powód', 'Sprawa przeciwko W. Kominkowicowi')
for sk in [27, 30, 33, 40]:
    add_occ('Jakub', 'Kowalik', 'Kraśnik', 'Sługa miejski (woźny)', '', sk, 1682, 'Jakub Kowalik sługa mieyski', 'Sługa miejski', f'Relacja sądowa (skan #{sk})')

add_occ('Krystyna', 'Ćwiklina', 'Kraśnik', 'Powódka', '', 27, 1682, 'Christina Ćwiklina', 'Powódka', 'Dylacja ze Zuzanną Pankową')
add_occ('Zuzanna', 'Pankowa', 'Kraśnik', 'Pozwana', '', 27, 1682, 'Susanna Pankowa', 'Pozwana', 'Sprawa z K. Ćwikliną')
for sk in [27, 30]:
    add_occ('[Żyd]', 'Lemek', 'Kraśnik', 'Powód o stargowanie żelaza', 'Lewek [?]', sk, 1682, 'Judaeus Lemek [Lewek?]', 'Powód', f'Spór o żelazo z G. Gueką (skan #{sk})')
    add_occ('Grzegorz', 'Gueka', 'Kraśnik', 'Pozwany o żelazo', 'Gniewek [?], Żebro [?]', sk, 1682, 'Gregorius Gueka', 'Pozwany', f'Nakaz zapłaty za żelazo (skan #{sk})')

# Skan #28
add_occ('Andrzej', 'Skora', 'Kraśnik', 'Świadek w sprawie Piaseckiego', '', 28, 1682, 'Andrzej Skora', 'Świadek', 'Zeznanie o wyzwiskach Lisa')
add_occ('Tomasz', 'Parobek', 'Olzyniki [?]', 'Świadek w sprawie Piaseckiego', 'Tomasz Kobus [?]', 28, 1682, 'Thomas Parobek', 'Świadek', 'Zeznanie o wyzwiskach Lisa')
for sk in [28, 30]:
    add_occ('[Żyd]', 'Jakub Josefowic', 'Kraśnik', 'Wierzyciel, powód', 'Josefowic', sk, 1682, 'Jacobus Josefowic', 'Powód', f'Sprawa przeciwko T. Koczanowskiemu (skan #{sk})')
    add_occ('Tomasz', 'Koczanowski', 'Kraśnik', 'Pozwany', '', sk, 1682, 'Thomas Koczanowski', 'Pozwany', f'Spór z Żydem Josefowicem (skan #{sk})')

add_occ('Marcin', 'Rymarczyk', 'Kraśnik', 'Powód o ćwierć roli (5 złp)', '', 28, 1682, 'Martinus Rymarczyk', 'Powód', 'Areszt roli przeciwko K. Świeckiemu')
add_occ('Kacper', 'Świecki', 'Kraśnik', 'Pozwany o ćwierć roli (5 złp)', '', 28, 1682, 'Gaspar Świecki', 'Pozwany', 'Spór z M. Rymarczykiem')
for sk in [28, 29, 43]:
    add_occ('Paweł', 'Madej', 'Kraśnik (Budzyń)', 'Wójt gromadzki (1682)', '', sk, 1682, 'Paweł Madej Wóyt gromadzki', 'Wójt gromadzki / Świadek', f'Dekret polowy / świadek (skan #{sk})')
add_occ('Tomasz', 'Jagiełko', 'Kraśnik', 'Ławnik / Przysięgły w sprawie polowej (1682)', '', 28, 1682, 'Tomasz Jagiełko', 'Urzędnik / Świadek', 'Dekret o szkodach polowych')

# Skan #29
add_occ('Ludwik', 'Petek Paluszek', 'Kraśnik', 'Pozwany o wypasienie zboża', 'Paluszek [?]', 29, 1682, 'Ludvikus Petek Paluszek', 'Pozwany', 'Sprawa J. Grudniewicza')
add_occ('Marcin', 'Kamiński', 'Kraśnik', 'Powód', '', 29, 1682, 'Martinus Kamiński', 'Powód', 'Spór z Pawłem Madejem')
add_occ('Jan', 'Nowak', 'Kraśnik (Podlesie)', 'Świadek z Podlesia', '', 29, 1682, 'Jan Nowak z Podlesia', 'Świadek', 'Zeznanie o spotkaniu na jarmarku')
for sk in [29, 34]:
    add_occ('Stanisław', 'Szymanowski', 'Kraśnik', 'Rajca kraśnicki (1682)', '', sk, 1682, 'Stanislaus Szymanowski Rayca', 'Rajca kraśnicki', f'Relacja sądowa / protestacja (skan #{sk})')
add_occ('Adam', 'Potocki', 'Kraśnik', 'Świadek w sprawie Krogaja', '', 29, 1682, 'Adam Potocki', 'Świadek', 'Zeznanie o zwadzie')
add_occ('Maciej', 'Lis', 'Kraśnik', 'Świadek w sprawie Krogaja', '', 29, 1682, 'Maciej Lis', 'Świadek', 'Zeznanie o zwadzie')

# Skan #30
add_occ('Aleksander', 'Zachorowski', 'Kraśnik', 'Pełnomocnik Proboszcza Konwentu Kraśnickiego', '', 30, 1682, 'Alexander Zachorowski', 'Pełnomocnik', 'Relacja w sprawie Rożyńskiego')
for sk in [30, 31, 32]:
    add_occ('Kazimierz', 'Rożyński', 'Kraśnik', 'Strona w sporze z S. Balusiewicem', '', sk, 1682, 'Casimirus Rożyński', 'Pozwany / Chory', f'Spór z Balusiewicem i pobyt w szpitalu (skan #{sk})')
for sk in [30, 31, 32, 36, 45]:
    add_occ('Sebastian', 'Balusiewic', 'Kraśnik', 'Powód / Opiekun Katarzyny Parsiny', '', sk, 1682, 'Sebastianus Balusiewic', 'Powód / Opiekun', f'Zeznania i plenipotencja (skan #{sk})')
add_occ('Stanisław', 'Nawrocki', 'Kraśnik', 'Składający relację sądową', '', 30, 1682, 'Stanislaus Nawrocki', 'Świadek / Relator', 'Relacja o żelazo')
add_occ('Zofia', 'Grochowa', 'Kraśnik', 'Pozwana przez Żyda Josefowica', '', 30, 1682, 'Sophia Grochowa', 'Pozwana', 'Dylacja na 12 niedziel')

# Skan #31
add_occ('Tomasz', 'Jaszek', 'Kraśnik', 'Pozwany o kulbakę / Świadek', 'Jasek', 31, 1682, 'Thomas Jaszek', 'Pozwany', 'Spór o kulbakę z W. Piaseckim')
add_occ('Andrzej', 'Krogaj', 'Kraśnik', 'Pozwany', '', 31, 1682, 'Andreas Krogaj', 'Pozwany', 'Sprawa z K. Parsiną')
add_occ('Błażej', 'Gołyszowic', 'Kraśnik', 'Młodzian tkacki, świadek', 'Gołębiowic [?]', 31, 1682, 'Błażej Gołyszowic [Gołębiowic?]', 'Tkacz / Świadek', 'Zeznanie o szpitalu')

# Skan #32
add_occ('Stanisław', 'Reszka', 'Kraśnik', 'Świadek', '', 32, 1682, 'Stanislaus Reszka', 'Świadek', 'Zeznanie w sprawie Balusiewica')
add_occ('Zofia', 'Słabyszówna', 'Kraśnik', 'Świadek', 'Słabyszkówna [?]', 32, 1682, 'Zophia Słabyszówna', 'Świadek', 'Zeznanie o szpitalu')
add_occ('Paweł', 'Kozoń', 'Kraśnik', 'Wzmiankowany w zeznaniu o szpitalu', '', 32, 1682, 'Paweł Kozoń', 'Wzmiankowany', 'Wspomniany w zeznaniu Z. Słabyszówny')
add_occ('Zofia', 'Dubikowa', 'Kraśnik', 'Strona w sprawie spadkowej po Sebastianie Dubiku', '', 32, 1682, 'Zophia Dubikowa', 'Strona', 'Sprawa spadkowa')
add_occ('Jan', 'Dubik', 'Kraśnik', 'Strona w sprawie spadkowej', '', 32, 1682, 'Joannes Dubik', 'Strona', 'Sprawa spadkowa')
add_occ('Sebastian', 'Dubik', 'Kraśnik', 'Zmarły spadkodawca', '', 32, 1682, 'Sebastianus Dubik', 'Zmarły spadkodawca', 'Spadek po Sebastianie Dubiku')

# Skan #33–#34
add_occ('Marianna', 'Grochowa', 'Kraśnik', 'Wdowa po Józefie Grochu, dłużniczka na 24 złp', '', 33, 1682, 'Marianna Grochowa', 'Dłużniczka', 'Submisja 24 złp dla S. Komięgi')
add_occ('Józef', 'Groch', 'Kraśnik', 'Zmarły mąż Marianny Grochowej', '', 33, 1682, 'Josephus Groch', 'Zmarły mąż', 'Wspomniany w submisji')
add_occ('Sebastian', 'Komięga', 'Kraśnik', 'Wierzyciel na 24 złp', '', 33, 1682, 'Sebastianus Komięga', 'Wierzyciel', 'Submisja M. Grochowej')
for sk in [33, 35, 38, 42, 43, 48]:
    add_occ('Sebastian', 'Maślarczyk', 'Kraśnik', 'Mąż, powód z żoną przeciwko J. Lisowi', 'Marcin Maślarczyk [?]', sk, 1682, 'Sebastianus / Martinus Maślarczyk', 'Powód', f'Proces o zniesławienie chorobą francuską (skan #{sk})')
add_occ('Zuzanna', 'Pankowa', 'Kraśnik', 'Wdowa, manifestująca przeciwko M. Sitarskiemu', '', 33, 1682, 'Zuzanna Pankowa Vidua', 'Manifestująca', 'Spór o dobra po Marcinie Dudzicu')
add_occ('Marcin', 'Dudzic', 'Kraśnik', 'Zmarły spadkodawca', 'Dudek [?]', 33, 1682, 'Marcin Dudzic [Dudek?]', 'Zmarły', 'Wspomniany w manifestacji Z. Pankowej')
add_occ('Wawrzyniec', 'Zydkowic', 'Kraśnik', 'Pozwany', '', 33, 1682, 'Laurentius Zydkowic', 'Pozwany', 'Kontumacja')
add_occ('Jakub', 'Kniek', 'Kraśnik', 'Powód', 'Kmieć [?]', 33, 1682, 'Jacobus Kniek [Kmieć?]', 'Powód', 'Kontumacja W. Zydkowica')
add_occ('Stanisław', 'Rzączkowski', 'Kraśnik', 'Pozwany', '', 33, 1682, 'Stanislaus Rzączkowski', 'Pozwany', 'Kontumacja')

for sk in [33, 34]:
    add_occ('Marcin', 'Zdeb', 'Stróża', 'Mieszkaniec wsi Stróża, sprzedawca roli za 26 złp', '', sk, 1682, 'Martinus Zdeb de Villa Stróża', 'Sprzedawca', f'Sprzedaż ćwierci roli za 26 złp (skan #{sk})')
    add_occ('Jan', 'Smołko', 'Kraśnik', 'Nabywca ćwierci roli za 26 złp', '', sk, 1682, 'Joannes Smołko', 'Nabywca', f'Kupno ćwierci roli (skan #{sk})')
    add_occ('Agnieszka', 'Smołkowa', 'Kraśnik', 'Żona Jana, nabywczyni', '', sk, 1682, 'Agnes Smołkowa', 'Nabywczyni', f'Kupno ćwierci roli (skan #{sk})')
add_occ('Marianna', 'Zdebowa', 'Stróża', 'Żona Marcina Zdeba, sprzedawczyni', '', 34, 1682, 'Marianna Zdebowa', 'Sprzedawczyni', 'Sprzedaż roli za 26 złp')
add_occ('Jadwiga', 'Kowalikowa', 'Kraśnik', 'Żona Tomasza Kowalika, świadek', '', 34, 1682, 'Jadwiga żona Tomasza Kowalika', 'Świadek', 'Zeznanie w sprawie dziecka Lisów')

# Skan #35
add_occ('Anna', 'Wrona', 'Kraśnik', 'Świadek', '', 35, 1682, 'Anna Wrona', 'Świadek', 'Zeznanie w sprawie Maślarczykowej')
add_occ('Marianna', 'Rymarczkowa', 'Kraśnik', 'Świadek', '', 35, 1682, 'Marianna Rymarczkowa', 'Świadek', 'Zeznanie w sprawie Maślarczykowej')
add_occ('Józef', 'Babka', 'Stróża', 'Mieszkaniec wsi Stróża, świadek', '', 35, 1682, 'Józef Babka ze wsi Stróża', 'Świadek', 'Zeznanie w sprawie Maślarczykowej')
add_occ('Jan', 'Szymanowski', 'Kraśnik', 'Pozwany o 2 złp z kontraktu', '', 35, 1682, 'Joannes Szymanowski', 'Pozwany', 'Sprawa Jakuba Lisa')
add_occ('Kacper', 'Świecki', 'Kraśnik', 'Powód o 1 złp', '', 35, 1682, 'Gaspar Świecki', 'Powód', 'Spór z Zofią Gryzową')
add_occ('Zofia', 'Gryzowa', 'Kraśnik', 'Pozwana o 1 złp', '', 35, 1682, 'Sophia Gryzowa', 'Pozwana', 'Spór z Kacprem Świeckim')

# Skan #36
add_occ('Szymon', 'Skura', 'Kraśnik', 'Gospodarz folwarku Ojców Bonifratrów (1682)', '', 36, 1682, 'Simon Skura Gospodarz Bonfratrum', 'Gospodarz folwarku', 'Spór o szkodę w pszenicy')
add_occ('Piotr', 'Zabielski', 'Lublin', 'Rajca lubelski, dawny posiadacz folwarku', '', 36, 1682, 'Piotr Zabielski Rayca Lubelski', 'Dawny właściciel', 'Folwark przekazany Bonifratrom')
add_occ('Tomasz', 'Surobiak', 'Kraśnik', 'Pozwany o szkodę w pszenicy', 'Surobiak [?]', 36, 1682, 'Tomasz Surobiak [?]', 'Pozwany', 'Spór z Szymonem Skurą')
add_occ('Paweł', 'Bąk', 'Kraśnik', 'Pozwany o szkodę w pszenicy', '', 36, 1682, 'Paweł Bąk', 'Pozwany', 'Spór z Szymonem Skurą')
for sk in [36, 43]:
    add_occ('Katarzyna', 'Kozababa', 'Kraśnik', 'Właścicielka ogrodu, powódka', '', sk, 1682, 'Catharina Kozababa', 'Poszkodowana / Powódka', f'Szkoda w ogrodzie i miedza (skan #{sk})')
    add_occ('Paweł', 'Chmarowic', 'Kraśnik', 'Rajca kraśnicki / Pozwany o szkodę', '', sk, 1682, 'Paweł Chmarowic', 'Pozwany', f'Szkoda w ogrodzie Kozababy (skan #{sk})')
add_occ('Jan', 'Grymuza', 'Kraśnik', 'Delegat sądowy / Ławnik', '', 36, 1682, 'Jan Grymuza', 'Delegat sądowy', 'Wizja w ogrodzie Kozababy')
add_occ('Jan', 'Okoń', 'Kraśnik', 'Poszkodowany (obdukcja ran)', 'Okun [?]', 36, 1682, 'Joannes Okun [Okoń?]', 'Poszkodowany', 'Obdukcja ran')
add_occ('Józef', 'Balwierzowski', 'Kraśnik', 'Pozwany o pobicie Jana Okonia', 'Balwierzowski [?]', 36, 1682, 'Józef Balwierzowski [?]', 'Pozwany', 'Pobicie Jana Okonia')
add_occ('[Mieszkaniec]', 'Raimund', 'Kraśnik', 'Współpozwany o pobicie Jana Okonia', '', 36, 1682, 'Raimund', 'Pozwany', 'Pobicie Jana Okonia')

# Skan #37
add_occ('Tomasz', 'Skalski', 'Kraśnik', 'Strażnik miejski kraśnicki (1682)', 'Skarbek [?]', 37, 1682, 'Tomasz Skalski Strażnik', 'Strażnik miejski', 'Śledztwo w sprawie nocnego pożaru')
add_occ('Andrzej', 'Truskawka', 'Kraśnik', 'Strażnik miejski kraśnicki (1682)', '', 37, 1682, 'Andrzej Truskawka Strażnik', 'Strażnik miejski', 'Zeznanie o pożarze')
add_occ('Andrzej', 'Franowski', 'Kraśnik', 'Świadek gaszenia pożaru (1682)', '', 37, 1682, 'Andrzej Franowski', 'Świadek', 'Zeznanie o pożarze')
add_occ('Mikołaj', 'Kuczmiański', 'Kraśnik', 'Mieszkaniec domu Kuchniańskiego, świadek', '', 37, 1682, 'Mikołaj Kuczmiański', 'Świadek', 'Zeznanie o pożarze')
add_occ('[Żyd]', 'Kacper', 'Kraśnik', 'Poszkodowany (obdukcja ran)', '', 37, 1682, 'Judaeus Kacper', 'Poszkodowany', 'Obdukcja przeciwko M. Sitarskiemu')

# Skan #38
add_occ('Marzena', 'Babiarzowa', 'Kraśnik', 'Świadek (mamka)', '', 38, 1682, 'Marzena Babiarzowa', 'Świadek', 'Zeznanie o karmieniu dziecka')
add_occ('Ewa', 'Szymkowa', 'Kraśnik', 'Żona Wojciecha Szymka, świadek', '', 38, 1682, 'Ewa Szymkowa', 'Świadek', 'Zeznanie o dziecku Lisowym')
for sk in [38, 42]:
    add_occ('Ewa', 'Starzyńska alias Szalicha', 'Kraśnik', 'Świadek', '', sk, 1682, 'Ewa Starzyńska alias Szalicha', 'Świadek', f'Zeznanie w procesie Lisów (skan #{sk})')
add_occ('Katarzyna', 'Złotowska Samuelowa Szalicha', 'Kraśnik', 'Świadek', '', 38, 1682, 'Katarzyna Złotowska Samuelowa Szalicha', 'Świadek', 'Zeznanie w procesie Lisów')

# Skan #39–#40
add_occ('Tomasz', 'Jajczyk', 'Kraśnik', 'Powód (Patronus Surobowic?)', '', 39, 1682, 'Thomas Jayczyk', 'Powód', 'Spór ze Stanisławem Kozłem')
add_occ('Stanisław', 'Kozieł', 'Kraśnik', 'Pozwany o arendę roli (15 złp + 5 złp)', '', 39, 1682, 'Stanislaus Kozieł', 'Pozwany', 'Spór z Tomaszem Jajczykiem')
add_occ('Stanisław', 'Dubikowic', 'Kraśnik', 'Pozwany o wybicie szyb podczas pożaru', '', 39, 1682, 'Stanislaus Dubikowic', 'Pozwany', 'Protestacja Żyda Jakuba Josefowica')
for sk in [40, 43]:
    add_occ('Tomasz', 'Jajczyk', 'Kraśnik', 'Powód', '', sk, 1682, 'Thomas Jayczyk', 'Powód', f'Spór ze Stanisławem Derbą (skan #{sk})')
    add_occ('Stanisław', 'Derba', 'Kraśnik', 'Pozwany o zniesławienie', '', sk, 1682, 'Stanislaus Derba', 'Pozwany', f'Spór z Tomaszem Jajczykiem (skan #{sk})')
add_occ('Jan', 'Kowalik', 'Kraśnik', 'Sługa miejski (1682)', '', 40, 1682, 'Jan Kowalik sługa mieyski', 'Sługa miejski', 'Relacja o pozwaniu M. Sitarskiego')
add_occ('Paweł', 'Rożyński', 'Kraśnik', 'Pozwany o niewykonanie dekretu', '', 40, 1682, 'Paweł Rożyński', 'Pozwany', 'Protestacja z 22 IV 1682 r.')

# Skan #41–#43
add_occ('Wawrzyniec', 'Rzeczycki', 'Kraśnik', 'Wzmiankowany w protestacji Grudniewicza', 'Rzeczycki [?]', 41, 1682, 'Wawrzyniec Rzeczycki [?]', 'Wzmiankowany', 'Sprawa Grudniewicza z Sitarskim')
add_occ('Tomasz', 'Jaszek', 'Kraśnik', 'Świadek', '', 41, 1682, 'Tomasz Jaszek', 'Świadek', 'Zeznanie w sprawie Maślarczykowej')
add_occ('Jakub', 'Młynarski', 'Kraśnik', 'Świadek', '', 41, 1682, 'Jakub Młynarski', 'Świadek', 'Zeznanie w sprawie Maślarczykowej')
for sk in [41, 42]:
    add_occ('Jan', 'Chaliński', 'Kraśnik', 'Cyrulik miejski kraśnicki (1682)', 'Chalibski [?]', sk, 1682, 'Jan Chaliński Cyrulik', 'Cyrulik / Biegły', f'Ekspertyza o chorobie francuskiej (skan #{sk})')
    add_occ('[Żyd]', 'Moszek Cyrulik', 'Kraśnik', 'Cyrulik (chirurgus), biegły (1682)', '', sk, 1682, 'Żyd Moszek Cyrulik', 'Cyrulik / Biegły', f'Ekspertyza o chorobie francuskiej (skan #{sk})')
add_occ('Tomasz', 'Jaszek', 'Kraśnik', 'Świadek', '', 43, 1682, 'Tomasz Jaszek', 'Świadek', 'Zeznanie w sprawie Jajczyka z Derbą')

# Skan #44
add_occ('[Żydówka]', 'Karmowa', 'Kraśnik', 'Chlebodawczyni powódki', 'Karmowa [?]', 44, 1682, 'Judaea Karmowa [?]', 'Chlebodawczyni', 'Sprawa służącej przeciwko M. Sitarskiemu')
add_occ('Krystyna', 'Mażurowa', 'Kraśnik', 'Powódka o sukcesję po Zuzannie', 'Mażurowa [?]', 44, 1682, 'Christina Mażurowa [?]', 'Powódka', 'Spór z Tomaszem Grabowskim')
add_occ('Tomasz', 'Grabowski', 'Kraśnik', 'Pozwany o sukcesję', '', 44, 1682, 'Thomas Grabowski', 'Pozwany', 'Spór z Krystyną Mażurową')
add_occ('Wojciech', 'Oleśko', 'Kraśnik', 'Powód o ogród w Biskupiem', 'Olesko [?]', 44, 1682, 'Albertus Oleśko [Olesko?]', 'Powód', 'Dekret na mocy rezygnacji z 1655 r.')
add_occ('Benedykt', 'Kowalski', 'Kraśnik', 'Pozwany o ogród w Biskupiem', '', 44, 1682, 'Benedictus Kowalski', 'Pozwany', 'Dekret w sprawie ogrodu')

# Skan #45
add_occ('Tomasz', 'Mażurek', 'Kraśnik (Podlesie)', 'Brat Bartłomieja i Krystyny, uczestnik działu (60 złp)', 'Mażurek [?]', 45, 1682, 'Thomas Mażurek [?]', 'Spadkobierca', 'Dział gruntu na Podlesiu (60 złp)')
add_occ('Bartłomiej', 'Mażurek', 'Kraśnik (Podlesie)', 'Brat Tomasza i Krystyny, uczestnik działu (60 złp)', 'Mażurek [?]', 45, 1682, 'Bartholomaeus Mażurek [?]', 'Spadkobierca', 'Dział gruntu na Podlesiu (60 złp)')
add_occ('Krystyna', 'Mażurkówna', 'Kraśnik (Podlesie)', 'Siostra Tomasza i Bartłomieja (12 złp)', 'Mażurkówna [?]', 45, 1682, 'Christina Mażurkówna [?]', 'Spadkobierczyni', 'Dział gruntu na Podlesiu (12 złp)')
add_occ('Ubald', 'Janaszkowic', 'Kraśnik', 'Wójt kraśnicki', '', 45, 1682, 'Ubaldus Janaszkowic', 'Wójt kraśnicki', 'Obecny przy dziale na Podlesiu')
add_occ('Marcin', 'Puchalski', 'Kraśnik', 'Urzędnik / Świadek działu (1682)', '', 45, 1682, 'Marcin Puchalski', 'Świadek', 'Dział gruntu na Podlesiu')
add_occ('Paweł', 'Chmarowic', 'Kraśnik', 'Rajca kraśnicki / Świadek działu', '', 45, 1682, 'Paweł Chmarowic', 'Świadek', 'Dział gruntu na Podlesiu')

# Skan #46
add_occ('[Żyd]', 'Erszko', 'Kraśnik', 'Obywatel kraśnicki, wierzyciel na 16 złp', '', 46, 1682, 'Judaeus Erszko incola Crasn.', 'Powód / Protestujący', 'Spór z Wojciechem Nogajem o 16 złp')
add_occ('Wojciech', 'Nogaj', 'Kraśnik', 'Pozwany o dług 16 złp i wyzwiska', '', 46, 1682, 'Albertus Nogaj', 'Pozwany', 'Spór z Żydem Erszkiem')
add_occ('Stanisław', 'Rzączkowski', 'Kraśnik', 'Powód o 2 złp', '', 46, 1682, 'Stanislaus Rzączkowski', 'Powód', 'Spór z Jakubem Wardęckim')
add_occ('Jakub', 'Wardęcki', 'Kraśnik', 'Pozwany o 2 złp', '', 46, 1682, 'Jacobus Wardęcki', 'Pozwany', 'Nakaz oddania 2 złp')
add_occ('Grzegorz', 'Sadzik', 'Kraśnik', 'Powód o 2 złp', '', 46, 1682, 'Gregorius Sadzik', 'Powód', 'Spór ze Stanisławem Mazurowskim')
add_occ('Stanisław', 'Mazurowski', 'Kraśnik', 'Pozwany o 2 złp', '', 46, 1682, 'Stanislaus Mazurowski', 'Pozwany', 'Nakaz oddania 2 złp')
add_occ('[Żyd]', 'Zachariasz', 'Kraśnik', 'Powód przeciwko M. Sitarskiemu', '', 46, 1682, 'Judaeus Zacharias', 'Powód', 'Kontumacja M. Sitarskiego')

# Skan #48
add_occ('Marianna', 'Sitarska', 'Kraśnik', 'Żona Marcina Sitarskiego, protestująca (1682)', '', 48, 1682, 'Marianna Sitarska', 'Protestująca', 'Protestacja przeciwko K. Parsinie')
add_occ('[Mieszkanka]', 'Błażejowa', 'Kraśnik', 'Świadek w śledztwie o pożar (4 V 1682)', '', 48, 1682, 'Błażejowa', 'Świadek', 'Zeznanie o pożarze w domu wójta')

# Skan #49–#50
for sk in [49, 50]:
    add_occ('Marianna', 'Homierowiczówna', 'Kraśnik', 'Sierota, powódka o rozliczenie opieki (1683)', 'Kornierowiczówna [?]', sk, 1683, 'Marianna Homierowiczówna', 'Powódka', f'Rozliczenie 181 złp percepty i 70 złp działu (skan #{sk})')
    add_occ('Paweł', 'Chmarowic', 'Kraśnik', 'Rajca kraśnicki, opiekun sierot (1677–1683)', '', sk, 1683, 'Paweł Chmarowic Rayca', 'Rajca / Opiekun', f'Rozliczenie rachunków opiekuńczych (skan #{sk})')
    add_occ('Wojciech', 'Dziwanowski', 'Kraśnik', 'Pisarz miejski kraśnicki, opiekun (1683)', '', sk, 1683, 'Wojciech Dziwanowski Pisarz', 'Pisarz miejski / Opiekun', f'Asystent Marianny Homierowiczówny (skan #{sk})')

add_occ('[Żyd]', 'Kożuchnik', 'Kraśnik', 'Dłużnik masy sierot na 80 złp (1683)', '', 50, 1683, 'Żyd Kożuchnik', 'Dłużnik', '80 złp do podziału po połowie')

with open('gen_data_j23_part2.json', 'w', encoding='utf-8') as f:
    json.dump(gen_data, f, ensure_ascii=False, indent=2)

with open('krasnik_j23_slownik_genealogiczny.csv', 'w', encoding='utf-8-sig', newline='') as f:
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

print(f"Zapisano gen_data_j23_part2.json: {len(gen_data)} profili, {sum(p['liczba_wystapien'] for p in gen_data)} wystąpień.")
