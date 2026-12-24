import csv
import json
import re

gen_data = []
by_key = {}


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


# Skan #5
add_occ('Stefan', 'Górecki', 'Kraśnik', 'Powód w sprawie o ogród', '', 5, 1682, 'Stephanus Gorecki', 'Powód', 'Spór o ogród z Szymonem Brzęczkiewicem')
add_occ('Szymon', 'Brzęczkiewic', 'Kraśnik', 'Pozwany (alias Bednarz)', 'Bednarz', 5, 1682, 'Simon Brzęczkiewic alias Bednarz', 'Pozwany', 'Spór o ogród i płot')
add_occ('Sebastian', 'Balusiewic', 'Kraśnik', 'Powód w sprawach o zamek i role', '', 5, 1682, 'Sebastianus Balusiewic', 'Powód', 'Spór o zamek (1 złp) i role w Łanie')
add_occ('Stanisław', 'Rzączkowski', 'Kraśnik', 'Pozwany / Powód w sprawach sądowych', 'Rządkowic [Rzączkowic?]', 5, 1682, 'Stanislaus Rządkowic', 'Pozwany', 'Spór o zamek za 1 złp')
add_occ('Kazimierz', 'Łożyński', 'Kraśnik', 'Pozwany w sprawie o role w Łanie', '', 5, 1682, 'Casimirus Łożyński', 'Pozwany', 'Spór o role w Łanie')
add_occ('Marcin', 'Dulski', 'Kraśnik', 'Powód w sprawie o kradzież', '', 5, 1682, 'Martinus Dulski', 'Powód', 'Sprawa przeciwko Maciejowi Pionikowi')
add_occ('Maciej', 'Pionik', 'Kraśnik', 'Pozwany / Strona w sporach', 'Pienik [?]', 5, 1682, 'Mathias Pionik', 'Pozwany', 'Sprawa o kradzież')
add_occ('Benedykt', 'Kowaczek', 'Kraśnik', 'Mieszczanin, protestujący przeciwko Kominkowicom', '', 5, 1682, 'Benedictus Kowaczek', 'Protestujący / Powód', 'Protestacja o znieważenie słowne na rynku')

# Skan #6
add_occ('Benedykt', 'Kowaczek', 'Kraśnik', 'Mieszczanin, protestujący przeciwko Kominkowicom', '', 6, 1682, 'Benedictus Kowaczek', 'Powód', 'Kontynuacja protestacji')
add_occ('Szymon', 'Pasierb', 'Kraśnik', 'Pasierb Kominkowiczów, pozwany', '', 6, 1682, 'Simon Pasierb', 'Pozwany', 'Sprawa przeciwko Benedyktowi Kowaczkowi')
add_occ('Anna', 'Gryzowa', 'Kraśnik', 'Powódka w sprawie o pobicie', '', 6, 1682, 'Anna Gryzowa', 'Powódka', 'Spór z Zuzanną Pankową')
add_occ('Zuzanna', 'Pankowa', 'Kraśnik', 'Pozwana o pobicie i wyzwiska', '', 6, 1682, 'Zuzanna Pankowa', 'Pozwana', 'Spór z Anną Gryzową')
add_occ('[Żyd]', 'Ablak', 'Kraśnik', 'Żyd, powód o pobicie nad Suchynią', 'Ablach [?]', 6, 1682, 'Infidus Judaeus Ablak', 'Powód', 'Pobicie nad groblą w Suchyni')
add_occ('Kasper', 'Kwiecień', 'Kraśnik', 'Pozwany o pobicie Żyda Ablaka', 'Kwietek [?]', 6, 1682, 'Casparus Kwiecień', 'Pozwany', 'Skazany na nawiązkę dla Ablaka')
add_occ('Stanisław', 'Mazurowski', 'Kraśnik', 'Świadek w sprawie Ablaka', '', 6, 1682, 'Stanislaus Mazurowski', 'Świadek', 'Zeznanie o pobiciu na grobli nad Suchynią')

# Skan #7
add_occ('Stanisław', 'Rzączkowski', 'Kraśnik', 'Powód przeciwko Wawrzyńcowi Filipkowi', '', 7, 1682, 'Stanislaus Rzączkowski', 'Powód', 'Dylacja na świadków')
add_occ('Wawrzyniec', 'Filipek', 'Kraśnik', 'Pozwany w sporze o szkody w grochu', '', 7, 1682, 'Laurentius Philipek', 'Pozwany', 'Dylacja na świadków')
add_occ('Benedykt', 'Kowaczek', 'Kraśnik', 'Powód', '', 7, 1682, 'Benedictus Kowaczek', 'Powód', 'Dylacja do poniedziałku')
add_occ('Wojciech', 'Kominkowic', 'Kraśnik', 'Pozwany w sprawie Kowaczka', '', 7, 1682, 'Albertus Kominkowic', 'Pozwany', 'Dylacja do poniedziałku')
add_occ('Szymon', 'Pasierb', 'Kraśnik', 'Pozwany w sprawie Kowaczka', '', 7, 1682, 'Simon Pasierb', 'Pozwany', 'Dylacja do poniedziałku')
add_occ('Wojciech', 'Piasecki', 'Kraśnik', 'Powód o pobicie', '', 7, 1682, 'Albertus Piasecki', 'Powód', 'Skarga na Jakuba Liska')
add_occ('Jakub', 'Lisek', 'Kraśnik', 'Pozwany (skazany zaocznie na wieżę)', 'Lasek [?]', 7, 1682, 'Jacobus Lisek', 'Pozwany', 'Kontumacja i nakaz nawiązki')

# Skan #8
add_occ('Wojciech', 'Wardęcki', 'Kraśnik', 'Protestujący z żoną przeciwko Jajczykom', '', 8, 1682, 'Albertus Wardęcki', 'Protestujący', 'Pobicie dziecka i obdukcja ran')
add_occ('Sebastian', 'Jajczyk', 'Kraśnik', 'Mąż Anny Jajczykowej', '', 8, 1682, 'Sebastianus Jayczyk', 'Strona', 'Spór sąsiedzki z Wardęckimi')
add_occ('Anna', 'Jajczykowa', 'Kraśnik', 'Żona Sebastiana, kontraprotestująca', '', 8, 1682, 'Anna Jayczykowa', 'Kontraprotestująca', 'Obdukcja ran w sporze z Wardęckimi')
add_occ('Sebastian', 'Jasiewicz', 'Kraśnik', 'Świadek przysięgły kraśnicki', '', 8, 1682, 'Sebastianus Jasiewicz', 'Świadek', 'Zeznanie w sporze Wardęckich i Jajczyków')
add_occ('Augustyn', 'Maraszek', 'Kraśnik', 'Powód w sprawie o krowy i pomówienie', '', 8, 1682, 'Augustinus Maraszek', 'Powód', 'Spór z Pawłem Dziubą')
add_occ('Frączek', 'Babiński', 'Wyżnica', 'Jałmużnik ze wsi Wyżnicy, świadek', '', 8, 1682, 'Frączek Babiński', 'Świadek', 'Zeznanie o zwadzie o krowy')
add_occ('Paweł', 'Dziuba', 'Kraśnik / Wyżnica', 'Pozwany w sprawie o krowy', 'Dziuba [?]', 8, 1682, 'Paweł Dziuba [?]', 'Pozwany', 'Spór z Augustynem Maraszkiem')

# Skan #9
add_occ('Augustyn', 'Maraszek', 'Kraśnik', 'Powód', '', 9, 1682, 'Augustinus Maraszek', 'Powód', 'Zeznanie Jakuba Młynarskiego')
add_occ('Jakub', 'Młynarski', 'Kraśnik', 'Świadek w sprawie Maraszka', '', 9, 1682, 'Jakub Młynarski', 'Świadek', 'Zeznanie o pomówieniu o czary')
add_occ('Wojciech', 'Biegaj', 'Kraśnik', 'Świadek w sprawie Filipka', '', 9, 1682, 'Woyciech Biegay', 'Świadek', 'Zeznanie o świniach w grochu')
add_occ('Jan', 'Grymuza', 'Kraśnik', 'Świadek i ławnik kraśnicki (1682)', '', 9, 1682, 'Joannes Grymuza', 'Świadek', 'Zeznanie w sprawie Rzączkowskiego')
add_occ('Stanisław', 'Rzączkowski', 'Kraśnik', 'Powód', '', 9, 1682, 'Stanislaus Rzączkowski', 'Powód', 'Dekret w sprawie o groch')
add_occ('Wawrzyniec', 'Filipek', 'Kraśnik', 'Pozwany', '', 9, 1682, 'Laurentius Philipek', 'Pozwany', 'Dekret w sprawie o groch')
add_occ('Wojciech', 'Wardęcki', 'Kraśnik', 'Powód', '', 9, 1682, 'Albertus Wardęcki', 'Powód', 'Sprawa z Jajczykową')
add_occ('Sebastian', 'Jajczyk', 'Kraśnik', 'Mąż pozwanej', '', 9, 1682, 'Sebastianus Jayczyk', 'Strona', 'Sprawa z Wardęckim')

# Skan #10
add_occ('Sebastian', 'Komięga', 'Kraśnik', 'Powód przeciwko Wojciechowi Foxowi', '', 10, 1682, 'Sebastianus Komięga', 'Powód', 'Inkwizycja na grobli')
add_occ('Wojciech', 'Fox', 'Kraśnik', 'Pozwany (Szlachetny / Ingenuus)', '', 10, 1682, 'Ingenuus Albertus Fox', 'Pozwany', 'Inkwizycja na grobli')
add_occ('Wojciech', 'Kominkowic', 'Kraśnik', 'Pozwany, skazany na wieżę', '', 10, 1682, 'Albertus Kominkowic', 'Pozwany', 'Kontumacja i dekret')
add_occ('Szymon', 'Pasierb', 'Kraśnik', 'Pozwany, skazany na wieżę', '', 10, 1682, 'Simon Pasierb', 'Pozwany', 'Kontumacja i dekret')
add_occ('Benedykt', 'Kowaczek', 'Kraśnik', 'Powód', '', 10, 1682, 'Benedictus Kowaczek', 'Powód', 'Wygrany dekret o pobicie')
add_occ('Wojciech', 'Kozaj', 'Kraśnik', 'Świadek w sprawie Kowaczka', 'Kozay [?]', 10, 1682, 'Albertus Kozay', 'Świadek', 'Zeznanie o zwadzie')
add_occ('Bartłomiej', 'Grudniewicz', 'Kraśnik', 'Świadek / Składający relację', '', 10, 1682, 'Bartholomaeus Grudniewic', 'Świadek', 'Relacja na instancję Balusiewica')
add_occ('Józef', 'Balusiewic', 'Kraśnik', 'Powód / Zlecający relację', 'Balusiewic [?]', 10, 1682, 'Josephus Balusiewic', 'Powód', 'Relacja B. Grudniewicza')

# Skan #11
add_occ('Elżbieta', 'Kuśnierzowa', 'Kraśnik', 'Wdowa, protestująca przeciwko Żydowi Leybie', '', 11, 1682, 'Elisabeth Kuśnierzowa', 'Protestująca', 'Spór o bezprawne zajęcie placu')
add_occ('[Żyd]', 'Leyba', 'Kraśnik', 'Pozwany o zajęcie placu', '', 11, 1682, 'Infidus Judaeus Leyba', 'Pozwany', 'Protestacja Elżbiety Kuśnierzowej')
add_occ('Benedykt', 'Kowaczek', 'Kraśnik', 'Powód', '', 11, 1682, 'Benedictus Kowaczek', 'Powód', 'Dekret ostateczny')
add_occ('Wojciech', 'Kominkowic', 'Kraśnik', 'Pozwany', '', 11, 1682, 'Albertus Kominkowic', 'Pozwany', 'Dekret ostateczny')
add_occ('Szymon', 'Pasierb', 'Kraśnik', 'Pozwany', '', 11, 1682, 'Simon Pasierb', 'Pozwany', 'Dekret ostateczny')
add_occ('Krzysztof', 'Troyczak', 'Kraśnik', 'Poszkodowany, składający obdukcję ran', '', 11, 1682, 'Christophorus Troyczak', 'Poszkodowany', 'Obdukcja ran zadanych przez Jakuba Plewnika')
add_occ('Jakub', 'Plewnik', 'Kraśnik', 'Pozwany o pobicie', '', 11, 1682, 'Jacobus Plewnik', 'Pozwany', 'Sprawa o pobicie Troyczaka')
add_occ('Jakub', 'Kowalik', 'Kraśnik', 'Sługa miejski (mieszczanin)', '', 11, 1682, 'Jacobus Kowalik', 'Właściciel domu', 'Pobicie pod domem Kowalika')

# Skan #12
add_occ('Krzysztof', 'Troyczak', 'Kraśnik', 'Poszkodowany', '', 12, 1682, 'Christophorus Troyczak', 'Poszkodowany', 'Opis ran')
add_occ('Maciej', 'Kępa', 'Kraśnik', 'Powód w sprawie o stodołę i drzewo', '', 12, 1682, 'Mathias Kempa', 'Powód', 'Spór z Sebastianem Maślarczykiem')
add_occ('Sebastian', 'Maślarczyk', 'Kraśnik', 'Pozwany', '', 12, 1682, 'Sebastianus Maślarczyk', 'Pozwany', 'Spór z Maciejem Kępą')
add_occ('[Żyd]', 'Sender', 'Kraśnik', 'Powód w sprawie o fałszywe srebro', '', 12, 1682, 'Infidus Judaeus Sender', 'Powód', 'Pozew przeciwko Janowi Cieśli')
add_occ('Jan', 'Cieśla', 'Kraśnik', 'Pozwany o sfałszowane srebro', '', 12, 1682, 'Joannes Lignifaber', 'Pozwany', 'Spór z Żydem Senderem')
add_occ('Wojciech', 'Kamiński', 'Kraśnik', 'Protestujący przeciwko Różkowi', 'Kamiński [?]', 12, 1682, 'Albertus Kamiński [?]', 'Protestujący', 'Zajście w niedzielę')
add_occ('[Mieszczanin]', 'Różek', 'Kraśnik', 'Pozwany o szukanie zwady', '', 12, 1682, 'Różek', 'Pozwany', 'Protestacja W. Kamińskiego')
add_occ('Sebastian', 'Balusiewic', 'Kraśnik', 'Protestujący o napaść na pogrzebie', '', 12, 1682, 'Sebastianus Balusiewic', 'Protestujący', 'Skarga przeciwko Rząckiemu i Plewnikowi')
add_occ('Paweł', 'Rzącki', 'Kraśnik', 'Pozwany o napaść na pogrzebie', '', 12, 1682, 'Paulus Rzącki', 'Pozwany', 'Protestacja Balusiewica')
add_occ('Kazimierz', 'Plewnik', 'Kraśnik', 'Pozwany o napaść na pogrzebie', '', 12, 1682, 'Casimirus Plewnik', 'Pozwany', 'Protestacja Balusiewica')
add_occ('[Żyd]', 'Mosiek Cyrulik', 'Kraśnik', 'Cyrulik (chirurgus), manifestujący', '', 12, 1682, 'Infidus Judaeus Mosiek Chirurgus', 'Manifestujący', 'Manifestacja o pobicie furmana')

# Skan #13
add_occ('Ubald', 'Janaszkowic', 'Kraśnik', 'Wójt i sędzia przysięgły kraśnicki (1682)', '', 13, 1682, 'Ubaldus Janaszkowic Wóyt', 'Wójt kraśnicki', 'Kontrakt w domu wójta')
add_occ('Stanisław', 'Kasowski', 'Kraśnik (Podlesie)', 'Sprzedawca gruntu na Podlesiu za 112 złp', 'Kasarski [?]', 13, 1682, 'Stanislaus Kasowski', 'Sprzedawca', 'Sprzedaż gruntu na Podlesiu')
add_occ('Sebastian', 'Pietrusiewic', 'Kraśnik (Podlesie)', 'Nabywca gruntu na Podlesiu za 112 złp', '', 13, 1682, 'Sebastianus Pietrusiewic', 'Nabywca', 'Kupno gruntu z żoną Jadwigą')
add_occ('Jadwiga', 'Pietrusiewicowa', 'Kraśnik (Podlesie)', 'Żona Sebastiana, nabywczyni', '', 13, 1682, 'Hedvigis Pietrusiewicowa', 'Nabywczyni', 'Kupno gruntu za 112 złp')
add_occ('Walenty', 'Dudzic', 'Kraśnik (Podlesie)', 'Poprzedni właściciel gruntu', 'Dudłowic [?]', 13, 1682, 'Walenty Dudzic [Dudłowic?]', 'Poprzedni właściciel', 'Wspomniany w granicach')
add_occ('Michał', 'Dubikowic', 'Kraśnik (Podlesie)', 'Sąsiad gruntu na Podlesiu', '', 13, 1682, 'Michał Dubikowic', 'Sąsiad', 'Sąsiedztwo na Podlesiu')

# Skan #14
add_occ('Sebastian', 'Maślarczyk', 'Kraśnik', 'Pozwany', '', 14, 1682, 'Sebastianus Maślarczyk', 'Pozwany', 'Spory z Lisem i Kępą')
add_occ('Jakub', 'Lis', 'Kraśnik', 'Pozwany w sprawie Maślarczyka', '', 14, 1682, 'Jacobus Lis', 'Pozwany', 'Sprawa o szkodę')
add_occ('Jakub', 'Plewnik', 'Kraśnik', 'Pozwany', '', 14, 1682, 'Jacobus Plewnik', 'Pozwany', 'Kontumacja')
add_occ('Krzysztof', 'Troyczak', 'Kraśnik', 'Powód', '', 14, 1682, 'Christophorus Troyczak', 'Powód', 'Kontumacja Plewnika')
add_occ('Maciej', 'Kępa', 'Kraśnik', 'Powód', '', 14, 1682, 'Mathias Kempa', 'Powód', 'Spory z Dulkową i Maślarczykiem')
add_occ('[Mieszczanka]', 'Dulkowa', 'Kraśnik', 'Pozwana o drzewo', '', 14, 1682, 'Uxor Dulkowa', 'Pozwana', 'Spór z Maciejem Kępą')
add_occ('Wojciech', 'Kmietec', 'Kraśnik', 'Pozwany przez instygatora o eksces', 'Kmieć [?]', 14, 1682, 'Albertus Kmietec [Kmieć?]', 'Pozwany', 'Sprawa z urzędu')

# Skan #15
add_occ('Ubald', 'Janaszkowic', 'Kraśnik', 'Wójt kraśnicki', '', 15, 1682, 'Ubaldus Janaszkowic', 'Wójt kraśnicki', 'Kontrakt na Podlesiu')
add_occ('Wojciech', 'Szafrankowic', 'Kraśnik (Podlesie)', 'Syn Stanisława, sprzedawca ogrodu za 50 złp', '', 15, 1682, 'Albertus Szafrankowic', 'Sprzedawca', 'Sprzedaż ogrodu na Podlesiu')
add_occ('Stanisław', 'Szafrankowic', 'Kraśnik (Podlesie)', 'Zmarły ojciec Wojciecha', '', 15, 1682, 'Stanislaus Szafrankowic', 'Zmarły ojciec', 'Wspomniany przy sprzedaży')
add_occ('Stanisław', 'Peszek', 'Kraśnik (Podlesie)', 'Nabywca ogrodu na Podlesiu za 50 złp', 'Leszek [?]', 15, 1682, 'Stanislaus Peszek [Leszek?]', 'Nabywca', 'Kupno ogrodu z żoną Mariną')
add_occ('Marina', 'Peszkowa', 'Kraśnik (Podlesie)', 'Żona Stanisława, nabywczyni', 'Leszkowa [?]', 15, 1682, 'Marina Peszkowa', 'Nabywczyni', 'Kupno ogrodu za 50 złp')
add_occ('Stanisław', 'Pisarski alias Dubikowic', 'Kraśnik (Podlesie)', 'Sąsiad ogrodu na Podlesiu', '', 15, 1682, 'Stanislaus Pisarski alias Dubikowic', 'Sąsiad', 'Sąsiedztwo na Podlesiu')
add_occ('Augustyn', 'Maraszek', 'Kraśnik', 'Powód', '', 15, 1682, 'Augustinus Maraszek', 'Powód', 'Spór z Kurzelową')
add_occ('[Wdowa po Szymonie]', 'Kurzelowa', 'Kraśnik', 'Wdowa po Szymonie Kurzelu, pozwana', 'Kurbielowa [?]', 15, 1682, 'Relicta Simonis Kurzel [Kurbiel?]', 'Pozwana', 'Spór o krowy na polu')

# Skan #16
add_occ('Stanisław', 'Nawrocki', 'Kraśnik', 'Powód / Zakładający areszt', '', 16, 1682, 'Stanislaus Nawrocki', 'Powód', 'Spór z Wardęckim i areszt roli')
add_occ('Jakub', 'Wardęcki', 'Kraśnik', 'Pozwany o konie i wóz', '', 16, 1682, 'Jacobus Wardęcki', 'Pozwany', 'Spór ze Stanisławem Nawrockim')
add_occ('Stanisław', 'Solecki', 'Kraśnik', 'Powód o zbiegłą córkę', '', 16, 1682, 'Stanislaus Solecki', 'Powód', 'Spór z Wojciechem Laskiem')
add_occ('Wojciech', 'Lasek', 'Kraśnik', 'Pozwany o zbiegłą córkę ze służby', '', 16, 1682, 'Albertus Lasek', 'Pozwany', 'Spór ze Stanisławem Soleckim')
add_occ('Wawrzyniec', 'Piwowarski', 'Kraśnik', 'Pozwany o dług (skazany zaocznie)', '', 16, 1682, 'Laurentius Piwowarski', 'Pozwany', 'Kontumacja na instancję Pinchasa')
add_occ('[Żyd]', 'Pinchas Muchowic', 'Kraśnik', 'Wierzyciel, powód', 'Pinchas Mucha', 16, 1682, 'Pinchas Muchowic', 'Powód', 'Sprawa o dług')
add_occ('Maciej', 'Kępa', 'Kraśnik', 'Powód', '', 16, 1682, 'Mathias Kempa', 'Powód', 'Spór z Maślarczykiem o 4 złp 15 gr')
add_occ('Wojciech', 'Kucha', 'Kraśnik', 'Świadek w sprawie Kępy', 'Kucha [?]', 16, 1682, 'Woyciech Kucha [?]', 'Świadek', 'Zeznanie w sporze o drzewo')
add_occ('Sebastian', 'Maślarczyk', 'Kraśnik', 'Pozwany', '', 16, 1682, 'Sebastianus Maślarczyk', 'Pozwany', 'Spór o 4 złp 15 gr')

# Skan #17
add_occ('Wawrzyniec', 'Zydkowic', 'Kraśnik', 'Pozwany przez Pinchasa Muchę', 'Łyskowic [?]', 17, 1682, 'Laurentius Zydkowic [Łyskowic?]', 'Pozwany', 'Kontumacja z 26 VI 1682 r.')
add_occ('[Żyd]', 'Pinchas Muchowic', 'Kraśnik', 'Powód', 'Pinchas Mucha', 17, 1682, 'Pinchas Mucha', 'Powód', 'Relacja sługi Radomeckiego')
add_occ('Grzegorz', 'Radomecki', 'Kraśnik', 'Sługa miejski (woźny)', '', 17, 1682, 'Grzegorz Radomecki', 'Sługa miejski', 'Relacja sądowa 26 VI 1682 r.')
add_occ('Stanisław', 'Nawrocki', 'Kraśnik', 'Mocodawca', '', 17, 1682, 'Stanislaus Nawrocki', 'Mocodawca', 'Plenipotencja dla Jana Grudniewicza')
add_occ('Jan', 'Grudniewicz', 'Kraśnik', 'Pełnomocnik / Prokonsul (1682)', '', 17, 1682, 'Joannes Grudniewicz', 'Pełnomocnik', 'Plenipotencja z 26 VI 1682 r.')
add_occ('Maciej', 'Sulik', 'Kraśnik', 'Protestujący przeciwko Pionikowi', 'Sujlik [?]', 17, 1682, 'Mathias Sulik [Sujlik?]', 'Protestujący', 'Protestacja z 3 VII 1682 r.')
add_occ('Maciej', 'Pionik', 'Kraśnik', 'Pozwany', '', 17, 1682, 'Mathias Pionik', 'Pozwany', 'Sprawa z 3 VII 1682 r.')
add_occ('Jadwiga', 'Kłopotowa', 'Kraśnik', 'Świadek w sprawie Pionika', '', 17, 1682, 'Jadwiga Kłopotowa', 'Świadek', 'Zeznanie o zwadzie w karczmie')

# Skan #18
add_occ('Wojciech', 'Wardęcki', 'Kraśnik', 'Powód', '', 18, 1682, 'Albertus Wardęcki', 'Powód', 'Spór z Tomaszem Koczanowskim')
add_occ('Tomasz', 'Koczanowski', 'Kraśnik', 'Pozwany (przysięga za 5 złp)', 'Kocianowski [?]', 18, 1682, 'Thomas Koczanowski', 'Pozwany', 'Dekret nakazujący przysięgę')
add_occ('Andrzej', 'Mucha', 'Kraśnik', 'Strona kontraktu na 50 złp (brat Mikołaja)', '', 18, 1682, 'Andreas Mucha', 'Strona kontraktu', 'Kontrakt ze Stanisławem Kozłem')
add_occ('Mikołaj', 'Mucha', 'Kraśnik', 'Strona kontraktu na 50 złp (brat Andrzeja)', '', 18, 1682, 'Nicolaus Mucha', 'Strona kontraktu', 'Kontrakt ze Stanisławem Kozłem')
add_occ('Stanisław', 'Kozieł', 'Kraśnik', 'Obywatel kraśnicki, strona kontraktu na 50 złp', '', 18, 1682, 'Stanislaus Kozieł', 'Strona kontraktu', 'Kontrakt z braćmi Muchami')

# Skan #19
add_occ('Wojciech', 'Wardęcki', 'Kraśnik', 'Powód', '', 19, 1682, 'Albertus Wardęcki', 'Powód', 'Nakaz zgody z Jajczykiem')
add_occ('Sebastian', 'Jajczyk', 'Kraśnik', 'Pozwany', '', 19, 1682, 'Sebastianus Jayczyk', 'Pozwany', 'Nakaz zgody z Wardęckim')
add_occ('Stanisław', 'Sadzik', 'Kraśnik', 'Właściciel ogrodu (wizja szkody)', '', 19, 1682, 'Stanislaus Sadzik', 'Poszkodowany', 'Wizja szkody w ogrodzie')
add_occ('Ubald', 'Janaszkowic', 'Kraśnik', 'Wójt kraśnicki', '', 19, 1682, 'Ubaldus Janaszkowic', 'Wójt kraśnicki', 'Zlecił wizję i przyjął kontrakt')
add_occ('Jan', 'Grymuza', 'Kraśnik', 'Delegat sądowy / Ławnik', '', 19, 1682, 'Jan Grymuza', 'Delegat sądowy', 'Wizja szkody w ogrodzie Sadzika')
add_occ('Wojciech', 'Roszkowic', 'Kraśnik', 'Sprzedawca domu za 60 złp', 'Roszhowic [?]', 19, 1682, 'Albertus Roszkowic', 'Sprzedawca', 'Sprzedaż domu z żoną Ewą')
add_occ('Ewa', 'Roszkowicowa', 'Kraśnik', 'Żona Wojciecha, sprzedawczyni', 'Roszhowicowa [?]', 19, 1682, 'Eva Roszkowicowa', 'Sprzedawczyni', 'Sprzedaż domu za 60 złp')
add_occ('Jan', 'Bronowski', 'Kraśnik', 'Nabywca domu za 60 złp', '', 19, 1682, 'Joannes Bronowski', 'Nabywca', 'Kupno domu z żoną Maryanną')
add_occ('Maryanna', 'Bronowska', 'Kraśnik', 'Żona Jana, nabywczyni', '', 19, 1682, 'Marianna Bronowska', 'Nabywczyni', 'Kupno domu za 60 złp')
add_occ('Marcin', 'Biernat', 'Kraśnik', 'Sąsiad domu Bronowskich', '', 19, 1682, 'Marcin Biernat', 'Sąsiad', 'Wspomniany w granicach')
add_occ('Piotr', 'Turbiński alias Tkacz', 'Kraśnik', 'Sąsiad placu Bronowskich', '', 19, 1682, 'Piotr Turbiński alias Tkacz', 'Sąsiad', 'Wspomniany w granicach')

# Skan #20
add_occ('Wojciech', 'Szymek', 'Kraśnik', 'Strona w sprawie o konie', '', 20, 1682, 'Albertus Szymek', 'Strona', 'Zeznanie Tomasza Jaska')
add_occ('Tomasz', 'Jasek', 'Kraśnik', 'Świadek', '', 20, 1682, 'Thomas Jasek', 'Świadek', 'Zeznanie o koniach na stawisku')
add_occ('[Żyd]', 'Heliasz Mołennik', 'Kraśnik', 'Powód o rzeczy z pożaru', 'Mołennik [?]', 20, 1682, 'Helias Mołennik [?]', 'Powód', 'Spór z żoną W. Lisowskiego')
add_occ('Wojciech', 'Lisowski', 'Kraśnik', 'Mąż pozwanej o rzeczy z pożaru', '', 20, 1682, 'Albertus Lisowski', 'Strona', 'Sprawa o rzeczy z ognia')
add_occ('Jakub', 'Plewnik', 'Kraśnik', 'Pozwany', '', 20, 1682, 'Jacobus Plewnik', 'Pozwany', 'Kontumacja na instancję Pinchasa')
add_occ('[Żyd]', 'Pinchas Muchowic', 'Kraśnik', 'Powód', '', 20, 1682, 'Infidus Judaeus Pinchas', 'Powód', 'Kontumacja Plewnika')
add_occ('Zachariasz', 'Tkacz', 'Kraśnik', 'Sprzedawca domu/gruntu', '', 20, 1682, 'Zacharias Tkacz', 'Sprzedawca', 'Kontrakt z Andrzejem Krogajem')
add_occ('Andrzej', 'Krogaj', 'Kraśnik', 'Nabywca domu/gruntu', 'Rygaj [?]', 20, 1682, 'Andreas Krogaj [Rygaj?]', 'Nabywca', 'Kontrakt z Zachariaszem Tkaczem')
add_occ('Katarzyna', 'Krogajowa', 'Kraśnik', 'Żona Andrzeja, nabywczyni', 'Rygajowa [?]', 20, 1682, 'Catharina Krogajowa', 'Nabywczyni', 'Kontrakt z Zachariaszem Tkaczem')
add_occ('Ubald', 'Janaszkowic', 'Kraśnik', 'Wójt kraśnicki', '', 20, 1682, 'Ubaldus Janaszkowic', 'Wójt kraśnicki', 'Skład sądu 5 VII 1682 r.')
add_occ('Jan', 'Grudniewicz', 'Kraśnik', 'Prokonsul kraśnicki (1682)', '', 20, 1682, 'Joannes Grudniewicz Proconsul', 'Prokonsul', 'Skład sądu 5 VII 1682 r.')
add_occ('Jan', 'Szymanowic', 'Kraśnik', 'Ławnik przysięgły (1682)', '', 20, 1682, 'Joannes Szymanowic', 'Ławnik przysięgły', 'Skład sądu 5 VII 1682 r.')
add_occ('Sebastian', 'Paszkowic', 'Kraśnik', 'Ławnik przysięgły (1682)', '', 20, 1682, 'Sebastianus Paszkowic', 'Ławnik przysięgły', 'Skład sądu 5 VII 1682 r.')
add_occ('Jan', 'Grymuza', 'Kraśnik', 'Ławnik przysięgły (1682)', '', 20, 1682, 'Joannes Grymuza', 'Ławnik przysięgły', 'Skład sądu 5 VII 1682 r.')

# Skany #21–#24
for sk in [21, 22, 23, 24]:
    add_occ('Wojciech', 'Dziwanowski', 'Kraśnik', 'Obywatel kraśnicki, apelujący do Trybunału', '', sk, 1684, 'Albertus Dziwanowski', 'Powód / Pozwany', f'Spór z Błażejem Kobierzowskim (skan #{sk})')
    add_occ('Błażej', 'Kobierzowski', 'Lublin / Kraśnik', 'Mieszczanin lubelski, ślusarz (alias Ślusarz)', 'Kobierski, Ślusarz', sk, 1684, 'Blasius Kobierzowski / Kobierski', 'Pozwany / Kontraprotestujący', f'Spór z Wojciechem Dziwanowskim (skan #{sk})')

for sk in [21, 23, 24]:
    add_occ('Stanisław', 'Nawrocki', 'Kraśnik', 'Rajca starszy kraśnicki, plenipotent (1684)', '', sk, 1684, 'Stanisław Nawrocki Rayca Starszy', 'Rajca starszy / Plenipotent', f'Plenipotent B. Kobierskiego (skan #{sk})')

add_occ('Maryanna', 'Kobierzowska', 'Lublin', 'Żona Błażeja Kobierzowskiego', 'Kobierska', 22, 1684, 'Marianna Kobierzowska', 'Pozwana', 'Protestacja W. Dziwanowskiego 6 X 1684 r.')

# Skan #25
add_occ('Wojciech', 'Piasecki', 'Kraśnik', 'Powód', '', 25, 1684, 'Albertus Piasecki', 'Powód', 'Zeznania w sprawie przeciwko Laskowi')
add_occ('Jakub', 'Lisek', 'Kraśnik', 'Pozwany', 'Lasek [?]', 25, 1684, 'Jacobus Lasek', 'Pozwany', 'Sprawa z Piaseckim')
add_occ('Jakub', 'Młynarski', 'Kraśnik', 'Świadek', '', 25, 1684, 'Jakub Młynarski', 'Świadek', 'Zeznanie w sprawie Piaseckiego')
add_occ('Jakub', 'Kowalik', 'Kraśnik', 'Sługa urzędu kraśnickiego, świadek', '', 25, 1684, 'Jakub Kowalik sługa urzędu', 'Świadek / Sługa urzędu', 'Zeznanie w sprawie Piaseckiego')
add_occ('Krystyna', 'Ćwiklina', 'Kraśnik', 'Protestująca przeciwko Zuzannie Pankowej', '', 25, 1684, 'Christina Ćwiklina', 'Protestująca', 'Skarga o zniesławienie')
add_occ('Zuzanna', 'Pankowa', 'Kraśnik', 'Pozwana o zniesławienie', '', 25, 1684, 'Zuzanna Pankowa', 'Pozwana', 'Protestacja Krystyny Ćwikliny')

with open('gen_data_j23_part1.json', 'w', encoding='utf-8') as f:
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

print(f"Zapisano gen_data_j23_part1.json: {len(gen_data)} profili, {sum(p['liczba_wystapien'] for p in gen_data)} wystąpień.")
