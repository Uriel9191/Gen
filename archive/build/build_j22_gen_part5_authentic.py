import csv
import json
import re

with open('gen_data_j22_part4.json', 'r', encoding='utf-8') as f:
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


# === Aktualizacja profilu Barbary z Busiów (w Partii 4 była jako "Barbara z Musiów [?]") ===
if ('Barbara z Musiów [?]', 'Szubartowska') in by_key:
    bp = by_key[('Barbara z Musiów [?]', 'Szubartowska')]
    bp['imie'] = 'Barbara z Busiów'
    bp['wariant_nazwiska'] = 'Barbara z Musiów [?], Barbara Frankiewiczowa'
    by_key[('Barbara z Busiów', 'Szubartowska')] = bp
    del by_key[('Barbara z Musiów [?]', 'Szubartowska')]

# === Istniejące osoby występujące w Partii 5 (#101–#125) ===
for sk in [101, 107, 114, 115, 117]:
    add_occ('Sebastian', 'Szubartowski', 'Kraśnik', 'Wójt kraśnicki / Spadkodawca (zm. 16 VI 1792)', '', sk, 1792 if sk == 101 else 1793,
            'Sebestyan Szubartowski', 'Spadkodawca', f'Likwidacja majątku i proces spadkowy (skan #{sk})')

for sk in [101, 103, 105, 106, 107, 114, 115, 116, 117]:
    add_occ('Jan', 'Frankiewicz', 'Kraśnik', 'Mąż 2° voto Barbary z Busiów / Dłużnik', '', sk, 1792 if sk in [101, 103] else 1793,
            'Jan Frankiewicz', 'Spadkodawca / Dłużnik', f'Majątek i długi Frankiewicza (skan #{sk})')

for sk in [101, 103, 106, 108, 109, 110, 111, 112, 113, 114, 115, 116, 118, 119, 120, 121, 122]:
    add_occ('Barbara', 'Frankiewiczowa', 'Kraśnik', 'Żona 1° v. Sebastiana Szubartowskiego, 2° v. Jana Frankiewicza', 'Barbara z Busiów', sk, 1793,
            'Barbara Frankiewiczowa', 'Pozwana / Strona', f'Rozliczenia ruchomości i długów (skan #{sk})')

for sk in [101, 102, 103, 116, 123, 124]:
    add_occ('Maryanna z Bańków', 'Szubartowska', 'Kraśnik', 'Wdowa po Janie Szubartowskim, matka Sebastiana', '', sk, 1793,
            'Janowa Szubartowska', 'Spadkobierczyni / Wierzycielka', f'Wypłaty i nabycie niwki Bańkowskiej (skan #{sk})')

for sk in [102, 103, 107, 115, 117, 123, 124]:
    add_occ('Błażej', 'Chruścielewski', 'Kraśnik', 'Wójt kraśnicki / Nabywca niwki Wolakowskiej i stodoły', '', sk, 1793,
            'Błażej Chruścielewski', 'Wójt / Nabywca', f'Nabywca gruntów i fantów, wierzyciel na 664 złp (skan #{sk})')

for sk in [102, 107, 108, 109, 111, 112, 113, 114, 116, 117, 118, 119, 120, 121, 124]:
    add_occ('Jakób', 'Gąska', 'Kraśnik', 'Opiekun masy / Nabywca domostwa za 4000 złp', '', sk, 1793,
            'Jakób Gąska', 'Opiekun / Nabywca', f'Licytacja domostwa i rozliczenie masy (skan #{sk})')

for sk in [102, 115, 116, 123]:
    add_occ('Wojciech', 'Nowak', 'Kraśnik', 'Wierzyciel na 769 złp / Nabywca niwki Marszałkowskiej', '', sk, 1793,
            'Wojciech Nowak', 'Wierzyciel / Nabywca', f'Wierzyciel z karty z 1791 r. na 769 złp (skan #{sk})')

for sk in [108, 109, 112, 118, 121, 123, 124]:
    add_occ('Wojciech', 'Kępa', 'Kraśnik', 'Nabywca niwki Madejskiej / Przechowujący ruchomości', '', sk, 1793,
            'Wojciech Kępa', 'Nabywca / Depozytariusz', f'Niwka Madejska 370 złp, ruchomości gospodarskie (skan #{sk})')

for sk in [107, 108, 117, 123, 124]:
    add_occ('Józef', 'Paszkiewicz', 'Kraśnik', 'Nabywca niwki Słomkowskiej i stodoły', '', sk, 1793,
            'Józef Paszkiewicz', 'Nabywca', f'Niwka Słomkowska 500 złp, stodoła 415 złp (skan #{sk})')

for sk in [102, 115, 123, 124]:
    add_occ('Herszko', 'Pawłowicz', 'Kraśnik', 'Wierzyciel / Nabywca winiarni za 405 złp', 'Moszek Pawłowicz [?]', sk, 1793,
            'Herszko Pawłowicz', 'Wierzyciel / Nabywca', f'Winiarnia 405 złp, pretensja 48 złp 26 gr (skan #{sk})')

for sk in [102, 104, 123]:
    add_occ('Rywka', 'Szmuklerka', 'Kraśnik', 'Wierzycielka (zastaw kapoty)', 'Szmuklerka Żydówka', sk, 1793,
            'Rywka Szmuklerka', 'Wierzycielka', f'Wypłata 12–29 złp 12 gr (skan #{sk})')

for sk in [102, 115, 123]:
    add_occ('Berko', 'Judkowicz', 'Kraśnik', 'Wierzyciel masy', '', sk, 1793,
            'Berko Judkowicz', 'Wierzyciel', f'Wypłata 15–32 złp 10 gr (skan #{sk})')

for sk in [102, 115, 123]:
    add_occ('Abram', 'Herszkowicz', 'Kraśnik', 'Wierzyciel ze skryptu na 263 złp 15 gr', '', sk, 1793,
            'Abram Herszkowicz', 'Wierzyciel', f'Zasądzone 263 złp 15 gr (skan #{sk})')

for sk in [102, 115, 123]:
    add_occ('Berko', 'Krawiec', 'Kraśnik', 'Wierzyciel (zastaw)', '', sk, 1793,
            'Berko Krawiec', 'Wierzyciel', f'Wypłata 3 złp 16 gr (skan #{sk})')

for sk in [102, 104, 115, 123]:
    add_occ('Dawid', 'Beniusiewicz', 'Kraśnik', 'Wierzyciel (zastawy)', 'Dawidowa Beniusiewiczowa', sk, 1793,
            'Dawid Beniusiewicz', 'Wierzyciel', f'Zasądzone 50 złp (skan #{sk})')

for sk in [102, 104, 115, 123]:
    add_occ('Herszko', 'Krawiec', 'Kraśnik', 'Wierzyciel (zastawy)', '', sk, 1793,
            'Herszko Krawiec', 'Wierzyciel', f'Zasądzone 50 złp (skan #{sk})')

for sk in [102, 104, 115, 123]:
    add_occ('Abram', 'Kosymowicz', 'Kraśnik', 'Wierzyciel (zastawy)', '', sk, 1793,
            'Abram Kosymowicz', 'Wierzyciel', f'Zasądzone 40 złp (skan #{sk})')

for sk in [102, 116, 123]:
    add_occ('Moszek', 'Naftulewicz', 'Kraśnik', 'Wierzyciel masy', '', sk, 1793,
            'Moszek Naftulewicz', 'Wierzyciel', f'Wypłata 6 złp (skan #{sk})')

for sk in [102, 104, 123]:
    add_occ('Rywka', 'Dziewka', 'Kraśnik', 'Wierzycielka (zastaw kontusza)', '', sk, 1793,
            'Rywka Dziewka', 'Wierzycielka', f'Wypłata 34–36 złp (skan #{sk})')

for sk in [102, 123]:
    add_occ('[Instytucja]', 'Konwent Kraśnicki', 'Kraśnik', 'Wierzyciel kościelny', 'Klasztor Kraśnicki', sk, 1793,
            'Klasztor', 'Wierzyciel instytucjonalny', f'20 talarów bitych = 210 złp (skan #{sk})')

for sk in [102, 123]:
    add_occ('Berek', 'Leyzerowicz', 'Kraśnik', 'Wierzyciel masy', '', sk, 1793,
            'Berek Leyzerowicz', 'Wierzyciel', f'Wypłata 5–19 złp 3 gr (skan #{sk})')

for sk in [102, 104, 116, 123]:
    add_occ('Szmul', 'Żydowicz', 'Kraśnik', 'Wierzyciel masy', 'Szmul Łyskowicz', sk, 1793,
            'Szmul Łyskowicz / Żydowicz', 'Wierzyciel', f'Zasądzone 45 złp (skan #{sk})')

for sk in [102, 123]:
    add_occ('[Żydówka]', 'Leybusiowa Wdowa', 'Kraśnik', 'Wierzycielka masy', '', sk, 1793,
            'Leybusiowa Żydówka', 'Wierzycielka', f'Wypłata 4 złp 8 gr (skan #{sk})')

for sk in [102, 104, 115, 116, 123]:
    add_occ('Icek', 'Lewkowicz', 'Kraśnik', 'Wierzyciel masy', '', sk, 1793,
            'Icek Lewkowicz', 'Wierzyciel', f'Wypłaty 20 i 8 złp (skan #{sk})')

for sk in [102, 111, 116, 120, 123]:
    add_occ('Leyba', 'Arendarz Gorzeladowski', 'Kraśnik / Gorzeladów', 'Wierzyciel (zastaw bekiesy/kapoty)', 'Leyba Gorzeladowski', sk, 1793,
            'Leyba Gorzeladowski', 'Wierzyciel', f'Wypłata 15 złp (skan #{sk})')

for sk in [102, 116, 123]:
    add_occ('Ela', 'Rzeźnik', 'Kraśnik', 'Wierzyciel (za mięso)', 'Ela Baran', sk, 1793,
            'Ela Baran Rzeźnik', 'Wierzyciel', f'Wypłata 2 złp 15 gr (skan #{sk})')

for sk in [102, 116, 123]:
    add_occ('Icek', 'Rabinowicz', 'Kraśnik', 'Wierzyciel masy', '', sk, 1793,
            'Icek Rabinowicz', 'Wierzyciel', f'Wypłata 9–14 złp (skan #{sk})')

for sk in [102, 116, 123]:
    add_occ('[Mieszkaniec]', 'Zaręba z Potoka', 'Potok', 'Wierzyciel masy', 'Wojciech Zaręba', sk, 1793,
            'Wojciech Zaręba z Potoka', 'Wierzyciel', f'Wypłata 51–90 złp (skan #{sk})')

for sk in [102, 116, 123]:
    add_occ('Henryk', 'Ziemski', 'Kraśnik', 'Wierzyciel masy', 'Abrych Ziemski, Herszko Ziemski', sk, 1793,
            'Abrych / Henryk Ziemski', 'Wierzyciel', f'Wypłata 1 złp 15 gr (skan #{sk})')

for sk in [102, 116, 123]:
    add_occ('Tomasz', 'Grądka z Suchyni', 'Suchynia', 'Wierzyciel masy', '', sk, 1793,
            'Tomasz Grądka z Suchyni', 'Wierzyciel', f'Wypłata 72 złp (skan #{sk})')

for sk in [102, 115]:
    add_occ('Izrael', 'Łyskowicz', 'Kraśnik', 'Wierzyciel (robota kożucha i czapki)', '', sk, 1793,
            'Izrael Łyskowicz', 'Wierzyciel', f'Wypłata 2–4 złp 15 gr (skan #{sk})')

for sk in [102, 104]:
    add_occ('Mendel Abramowicz', 'Czapnik', 'Kraśnik', 'Wierzyciel masy', 'Judka Czapnik [?]', sk, 1793,
            'Judka Czapnik', 'Wierzyciel', f'Wypłata 2 złp 15 gr (skan #{sk})')

for sk in [102, 123]:
    add_occ('[Żydówka]', 'Symchowa', 'Kraśnik', 'Wierzycielka masy', 'Dworka Symchowa', sk, 1793,
            'Dworka Symchowa', 'Wierzycielka', f'Wypłata 12 złp (skan #{sk})')

for sk in [107, 111, 117, 118, 120, 123]:
    add_occ('Piotr', 'Szydłowski', 'Kraśnik', 'Nabywca niwki Wolakowskiej za 540 złp', '', sk, 1793,
            'Szydłowski', 'Nabywca / Wierzyciel', f'Niwka Wolakowska 540 złp, wypłata 25 złp (skan #{sk})')

for sk in [107, 109, 117, 119]:
    add_occ('Walenty', 'Pielaszkiewicz', 'Kraśnik', 'Nabywca niwki Bańkowskiej za 243 złp', '', sk, 1793,
            'Walenty Pielaszkiewicz', 'Nabywca', f'Niwka Bańkowska 243 złp, obcęgi 6 złp (skan #{sk})')

for sk in [107, 111, 117, 120]:
    add_occ('Paweł', 'Pielach', 'Kraśnik', 'Nabywca kontusza zielonego za 45 złp 15 gr', '', sk, 1793,
            'Paweł Pielach', 'Nabywca', f'Kontusz zielony za 45 złp 15 gr (skan #{sk})')

for sk in [101, 123]:
    add_occ('Franciszek', 'Dymek', 'Kraśnik', 'Parobek (zasługi 26 złp 15 gr)', '', sk, 1792 if sk == 101 else 1793,
            'Franciszek Dymek', 'Parobek / Wierzyciel', f'Zasługi 26 złp 15 gr (skan #{sk})')

for sk in [102, 123]:
    add_occ('Wojciech', 'Latosiewicz', 'Kraśnik', 'Wierzyciel masy', '', sk, 1793,
            'Wojciech Latosiewicz', 'Wierzyciel', f'Wypłata 20 złp (skan #{sk})')

for sk in [102, 123]:
    add_occ('Tomasz', 'Bańka', 'Kraśnik', 'Wierzyciel z testamentu Sebastiana Szubartowskiego', '', sk, 1793,
            'Tomasz Bańka', 'Wierzyciel', f'Wypłata 171 złp (skan #{sk})')

add_occ('Wojciechowa', 'Nowakowa', 'Kraśnik', 'Nabywczyni gorsetu za 4 złp 15 gr', 'Agnieszka Nowakowa', 108, 1793,
        'Wojciechowa Nowakowa', 'Nabywczyni', 'Gorset za 4 złp 15 gr')
add_occ('Agnieszka', 'Nowakowa', 'Kraśnik', 'Żona Wojciecha Nowaka (karta dłużna 1791 r.)', 'Wojciechowa Nowakowa', 116, 1793,
        'Agnieszka Nowakowa', 'Wierzycielka', 'Karta z 14 VII 1791 r. na 710 + 59 = 769 złp')

# === Nowe osoby z Partii 5 (#101–#125) ===
for sk in [101, 115, 123]:
    add_occ('Tomasz', 'Dziadziak', 'Kraśnik', 'Parobek (zasługi 24–26 złp 15 gr)', 'Dziadek [?]', sk, 1792 if sk == 101 else 1793,
            'Tomasz Dziadziak [Dziadek?]', 'Parobek / Wierzyciel', f'Zasługi 26 złp 15 gr (skan #{sk})')

add_occ('Rubin', 'Lewkowicz', 'Kraśnik', 'Wierzyciel masy (za zboże)', '', 102, 1793, 'Rubin Lewkowicz', 'Wierzyciel', '5 złp za zboże')
add_occ('Icek', 'Łyskowicz', 'Kraśnik', 'Wierzyciel masy (czapki)', '', 102, 1793, 'Icek Łyskowicz', 'Wierzyciel', '1 złp 22,5 gr')
add_occ('Abram', 'Aronowicz', 'Kraśnik', 'Wierzyciel masy', '', 102, 1793, 'Abram Aronowicz', 'Wierzyciel', '34 złp wspólnie z Rywką Dziewką')
add_occ('Moszek', 'Abramowicz', 'Kraśnik', 'Wierzyciel masy (tytoń)', '', 102, 1793, 'Moszek Abramowicz', 'Wierzyciel', '1 złp 2 gr za funt tytoniu')
add_occ('Ela', 'Pielaszkiewicz', 'Kraśnik', 'Wierzyciel (za trunek)', '', 102, 1793, 'Ela Pielaszkiewicz', 'Wierzyciel', '1 złp 15 gr')
add_occ('[Żyd]', 'Oszyja Koniuszowicz', 'Kraśnik', 'Wierzyciel masy', 'Oszyja Rymarz [?]', 102, 1793, 'Oszyja Koniuszowicz [?]', 'Wierzyciel', '9 złp 12 gr')
add_occ('Józef', 'Florczuk', 'Kraśnik', 'Wierzyciel masy', 'Florek [?]', 102, 1793, 'Józef Florczuk [Florek?]', 'Wierzyciel', '20 złp')
add_occ('Ela', 'Żydkowicz', 'Kraśnik', 'Wierzyciel masy', 'Zydkowicz [?]', 102, 1793, 'Ela Żydkowicz [Zydkowicz?]', 'Wierzyciel', '4 złp 5 gr')
add_occ('[Żydówka]', 'Szymonka', 'Kraśnik', 'Wierzycielka (zastaw koralików)', '', 104, 1793, 'Szymonka Żydówka', 'Wierzycielka', 'Koraliki taksowane 25 złp')
add_occ('[Żydówka]', 'Żydówka Opatowska', 'Opatów / Kraśnik', 'Wierzycielka (zastaw czapki)', '', 104, 1793, 'Żydówka Opatowska', 'Wierzycielka', 'Czapka aksamitna 1 złp')
add_occ('Wojciech', 'Kowalik', 'Kraśnik', 'Szwagier Błażeja Chruścielewskiego', '', 103, 1792, 'Wojciech Kowalik', 'Nabywca / Szwagier wójta', 'Wspomniany w dekrecie z 1792 r. przy kupnie niwek')

for sk in [107, 117]:
    add_occ('Paweł', 'Ostryński', 'Kraśnik', 'Taksator miejski przysięgły (1793)', 'Ostrzyński [?]', sk, 1793, 'Paweł Ostryński', 'Taksator miejski', f'Taksa domostwa Szubartowskiego (skan #{sk})')
    add_occ('Andrzej', 'Potębski', 'Kraśnik', 'Taksator miejski przysięgły (1793)', 'Potrębski [?]', sk, 1793, 'Andrzej Potębski', 'Taksator miejski', f'Taksa domostwa Szubartowskiego (skan #{sk})')
    add_occ('Jakób', 'Bożek', 'Kraśnik', 'Malarz, taksator miejski przysięgły (1793)', '', sk, 1793, 'Jakób Bożek Malarz', 'Malarz / Taksator miejski', f'Taksa domostwa Szubartowskiego (skan #{sk})')
    add_occ('Jakób', 'Wiśniewski', 'Kraśnik', 'Ślusarz, taksator miejski przysięgły (1793)', 'Wiśniewski [?]', sk, 1793, 'Jakób Wiśniewski [?] Ślusarz', 'Ślusarz / Taksator miejski', f'Taksa domostwa Szubartowskiego (skan #{sk})')
    add_occ('Andrzej', 'Baraniewicz', 'Kraśnik', 'Kowal, taksator miejski przysięgły (1793)', '', sk, 1793, 'Andrzej Baraniewicz Kowal', 'Kowal / Taksator miejski', f'Taksa domostwa Szubartowskiego (skan #{sk})')
    add_occ('Michał', 'Tokarski', 'Kraśnik', 'Stolarz, taksator miejski przysięgły (1793)', '', sk, 1793, 'Michał Tokarski Stolarz', 'Stolarz / Taksator miejski', f'Taksa domostwa Szubartowskiego (skan #{sk})')
    add_occ('Antoni', 'Gąska', 'Kraśnik', 'Cieśla, taksator miejski przysięgły (1793)', '', sk, 1793, 'Antoni Gąska Cieśla', 'Cieśla / Taksator miejski', f'Taksa domostwa Szubartowskiego (skan #{sk})')
    add_occ('[Żyd]', 'Rabin Kraśnicki', 'Kraśnik', 'Licytant domostwa Szubartowskiego (4050 złp)', '', sk, 1793, 'Rabin', 'Licytant', f'Oferta 4050 złp za domostwo (skan #{sk})')
    add_occ('Jakób', 'Baraniewicz', 'Kraśnik', 'Nabywca koralików za 35 złp', 'Jakób Baran', sk, 1793, 'Jakób Baraniewicz / Baran', 'Nabywca', f'Koraliki za 35 złp (skan #{sk})')
    add_occ('[Żydówka]', 'Ela Bliźniowa', 'Kraśnik', 'Nabywczyni spódnicy partyzowej za 24 złp', 'Bliźniowa [?]', sk, 1793, 'Ela Bliźniowa [?] Żydówka', 'Nabywczyni', f'Spódnica za 24 złp (skan #{sk})')
    add_occ('Józef', 'Chruścielewski', 'Kraśnik', 'Nabywca kapoty seledynowej za 36 złp', '', sk, 1793, 'Józef Chruścielewski', 'Nabywca', f'Kapota seledynowa za 36 złp (skan #{sk})')

for sk in [107, 117]:
    add_occ('Szymon', 'Brudkowski', 'Kraśnik', 'Taksator miejski przysięgły (1793)', '', sk, 1793, 'Szymon Brudkowski', 'Taksator miejski', f'Taksa domostwa Szubartowskiego (skan #{sk})')

for sk in [108, 111, 118, 120]:
    add_occ('[Urzędnik]', 'P. Ruciński', 'Kraśnik', 'Urzędnik / Komisarz spisujący inwentarz (1793)', '', sk, 1793, 'P. Ruciński', 'Urzędnik / Komisarz', f'Podpis pod inwentarzem z 9 VI 1793 r. (skan #{sk})')

for sk in [109, 112, 118, 121]:
    add_occ('Wojciech', 'Buś', 'Kraśnik', 'Brat Barbary z Busiów Szubartowskiej-Frankiewiczowej', '', sk, 1793, 'Wojciech Buś Brat', 'Krewny / Depozytariusz', f'Rzeczy u Wojciecha Busia Brata (skan #{sk})')

add_occ('Wincenty', 'Paszkiewicz', 'Kraśnik', 'Nabywca zameczka miedzianego za 8 złp', '', 109, 1793, 'Wincenty Paszkiewicz', 'Nabywca', 'Zameczek za 8 złp')

for sk in [113, 114, 122]:
    add_occ('[Mieszkanka]', 'Babka Ołsyna', 'Kraśnik', 'Wierzycielka (wypłata za żniwo 20 złp)', 'Ołsyna [?]', sk, 1793, 'Ołsyna [?] baba', 'Wierzycielka', f'Wypłata 20 złp za żniwo (skan #{sk})')

for sk in [113, 122]:
    add_occ('[Mieszczanin]', 'Pan Boguta', 'Kraśnik', 'Przechowujący poprzeczki żelazne od pługa', '', sk, 1793, 'Pan Boguta', 'Depozytariusz', f'3 poprzeczki żelazne (skan #{sk})')

add_occ('J.', 'Przyłuski', 'Kraśnik', 'Delegat sądowy (1793)', '', 114, 1793, 'J. Przyłuski mpp qua Delegatus', 'Delegat sądowy', 'Podpis klauzuli sądowej z 9 VI 1793 r.')
add_occ('Józef', 'Frankiewicz', 'Kraśnik', 'Odbiorca z inwentarza (1793)', '', 118, 1793, 'Józef Frankiewicz', 'Strona / Odbiorca', 'Pozycja 12 złp w inwentarzu')
add_occ('Franciszek', 'Załaszowski', 'Kraśnik', 'Sukcesor (scheda 640 złp 17 gr)', 'Załaszowski [?]', 125, 1793, 'Franciszek Załaszowski [?]', 'Sukcesor', 'Scheda 640 złp 17 gr')
add_occ('Agnieszka', 'Szubartowska', 'Kraśnik', 'Sukcesorka (scheda 427 złp 5 gr)', '', 125, 1793, 'Agnieszka', 'Sukcesorka', 'Scheda 427 złp 5 gr')
add_occ('Maciej', 'Szubartowski', 'Kraśnik', 'Sukcesor (scheda 427 złp 5 gr)', '', 125, 1793, 'Maciej', 'Sukcesor', 'Scheda 427 złp 5 gr')
add_occ('Apolonia', 'Bańczyna', 'Kraśnik', 'Sukcesorka (scheda 640 złp 17 gr)', 'Bańkowa [?]', 125, 1793, 'Apolonia Bańczyna', 'Sukcesorka', 'Scheda 640 złp 17 gr')
add_occ('Petronella', '[NN]', 'Kraśnik', 'Świadek / Podpisana krzyżykiem pod podziałem sched', '', 125, 1793, 'Petronella †', 'Świadek / Sukcesorka', 'Podpis pod podziałem sched')

with open('gen_data_j22_part5.json', 'w', encoding='utf-8') as f:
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

print(f"Zapisano gen_data_j22_part5.json: {len(gen_data)} profili, {sum(p['liczba_wystapien'] for p in gen_data)} wystąpień.")
