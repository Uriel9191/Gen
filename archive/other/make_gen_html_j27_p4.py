#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Tworzy generate_j27_html_part4_authentic.py na bazie generate_j27_html_part3_authentic.py
z Rozdziałami XIII-XVI oraz Kartami 13-16 dla Partii 4 (skany 76-100).
"""

with open("generate_j27_html_part3_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

replacements = [
    ("main_data_j27_part3.json", "main_data_j27_part4.json"),
    ("gen_data_j27_part3.json", "gen_data_j27_part4.json"),
    ("Partie 1–3 (skany 1–75 z 157)", "Partie 1–4 (skany 1–100 z 157)"),
    (
        "Partie 1–3: skany 1–75 z 157 (metryki, okładka, fol. 1r–36v) • AP Lublin",
        "Partie 1–4: skany 1–100 z 157 (metryki, okładka, fol. 1r–49r) • AP Lublin",
    ),
    ("Rozdziały I–XII", "Rozdziały I–XVI"),
    ("Karty 1–12", "Karty 1–16"),
    ("12 kart analitycznych • 12 rozdziałów syntezy", "16 kart analitycznych • 16 rozdziałów syntezy"),
]

for old, new in replacements:
    assert old in src, f"Nie znaleziono kotwicy: {old}"
    src = src.replace(old, new)

chapters_13_16 = """
        <article id="rozdzial-13" class="chapter-card">
            <div class="chapter-header"><span class="chapter-num">Rozdział XIII</span><h3>Komplanacje i obrót ziemią na Polesiu i Za Bramą Lubelską (#76–#79, #87)</h3></div>
            <p>Akta z kwietnia 1701 r. dokumentują długoletnie spory majątkowe: ugodę spadkobierców Jana Łopatki (z 1664 r.) z Sebastianem Łopatką o ćwierć roli na Polesiu za 35 zł, sprzedaż chałupki Za Bramą Lubelską przez wdowę Marynę Dzierlatczynę Andrzejowi Pankowi za 30 zł (wraz z intromisją urzędową) oraz kwitację Panków przez Cecylię Gucką na 46 zł.</p>
        </article>
        <article id="rozdzial-14" class="chapter-card">
            <div class="chapter-header"><span class="chapter-num">Rozdział XIV</span><h3>Zajście na podsieniu Barankowicza i konflikty w elicie miejskiej (#80–#83, #88–#91, #94)</h3></div>
            <p>W serii inkwizycji i apelacji z kwietnia i maja 1701 r. sąd rozpatruje słynną zwadę o chleb na podsieniu domu podwójciego Jana Barankowicza między jego żoną Agnieszką a krawcem Wojciechem Dalmatykiem (odesłaną do Trybunału Państwa Zamoyskiego), spór burmistrza Adama Połokowicza ze Stanisławem Grymuzą i Wojciechem Boszkiewiczem o rewizję oraz egzekucję 90 zł przez rezydenta Wojciecha Grzymałowskiego przeciw Żydowi Herszkowi.</p>
        </article>
        <article id="rozdzial-15" class="chapter-card">
            <div class="chapter-header"><span class="chapter-num">Rozdział XV</span><h3>Testament Sebastiana Mendali, młynarz Wilk i groźby w stodole (#84–#86, #92–#93, #95)</h3></div>
            <p>Wpis z 1701 r. zachował testament przedmieszczanina Sebastiana Mendali (zapisującego dwa woły na pogrzeb i stypę oraz półanek roli synowi Bartłomiejowi) wraz z późniejszym sporem wdowy Elżbiety Mendaliny o alimenty. Równolegle akta notują obdukcję ran Moszka Izaakowicza pobitego przy młynie przez Józefa Wilka oraz zeznanie Wojciecha Śniarskiego z Zaklikowa o groźbie spalenia stodoły Stanisława Tyrawskiego przez szwagra Adama Foxa.</p>
        </article>
        <article id="rozdzial-16" class="chapter-card">
            <div class="chapter-header"><span class="chapter-num">Rozdział XVI</span><h3>Pobicia, paserstwo i wielkie inkwizycje majowe (#94, #96–#100)</h3></div>
            <p>Początek maja 1701 r. przynosi protestację Stanisława Odomowskiego przeciw starszemu synagogi Lejzorowi o przyjmowanie kradzionych przedmiotów od Jakuba Kocota, dwie sprawy o krwawe pobicia (Tomasza Matkowicza przez Błażeja Stachowicza za Bramą Sandomierską oraz rzeźnika Kazimierza Maziarzyka z żoną Marianną i bratem Stanisławem na placu w mieście) wraz z zeznaniami świadków z Wyżnicy i Suchyni.</p>
        </article>"""

anchor_ch = "        </article>'''\n\nanalytics_html"
assert anchor_ch in src, "Nie znaleziono kotwicy rozdziałów!"
src = src.replace(anchor_ch, "        </article>" + chapters_13_16 + "'''\n\nanalytics_html")

cards_13_16 = """
            <div class="analytics-card">
                <span class="analytics-kicker">Karta 13 • Długie trwanie i grunty</span>
                <h4>Zapis z 1664 r. i sprzedaż Dzierlatczyny (#76–#78, #87)</h4>
                <p>Odwołanie do aktu z 1664 r. w sporze Łopatków na Polesiu (35 zł) oraz intromisja Andrzeja Panka w ogród Za Bramą Lubelską (30 zł).</p>
            </div>
            <div class="analytics-card">
                <span class="analytics-kicker">Karta 14 • Zwada o chleb i apelacje</span>
                <h4>Barankowicz vs Dalmatyk i spory rajców (#80–#83, #88–#90)</h4>
                <p>Zeznania Walentego Gordela i świadków o awanturze na podsieniu przy kupowaniu chleba oraz apelacje do Trybunału Państwa Zamoyskiego.</p>
            </div>
            <div class="analytics-card">
                <span class="analytics-kicker">Karta 15 • Relacje i konflikty</span>
                <h4>Sprawa młynarza Wilka i testament Mendali (#84–#86, #92–#93)</h4>
                <p>Obdukcja ran Moszka Izaakowicza po zajściu pod młynem, testament Sebastiana Mendali (dwa woły na pogrzeb) i sprawa Tyrawski vs Fox.</p>
            </div>
            <div class="analytics-card">
                <span class="analytics-kicker">Karta 16 • Bezpieczeństwo publiczne</span>
                <h4>Majowe bójki i zarzut paserstwa (#94–#100)</h4>
                <p>Protestacja o paserstwo przeciw starszemu synagogi, najście na dom Matkowicza oraz bójka rzeźnika Maziarzyka badana przez świadków z Wyżnicy.</p>
            </div>"""

anchor_cards = "        </div>'''\nmain_data_json"
assert anchor_cards in src, "Nie znaleziono kotwicy kart analitycznych!"
src = src.replace(anchor_cards, cards_13_16 + "\n        </div>'''\nmain_data_json")

with open("generate_j27_html_part4_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("OK: Wygenerowano generate_j27_html_part4_authentic.py")
