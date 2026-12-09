#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Tworzy generate_j27_html_part3_authentic.py na bazie generate_j27_html_part2_authentic.py
z Rozdziałami IX-XII oraz Kartami 9-12 dla Partii 3 (skany 51-75).
"""

with open("generate_j27_html_part2_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

replacements = [
    ("main_data_j27_part2.json", "main_data_j27_part3.json"),
    ("gen_data_j27_part2.json", "gen_data_j27_part3.json"),
    ("Partie 1–2 (skany 1–50 z 157)", "Partie 1–3 (skany 1–75 z 157)"),
    (
        "Partie 1–2: skany 1–50 z 157 (metryki, okładka, fol. 1r–24r) • AP Lublin",
        "Partie 1–3: skany 1–75 z 157 (metryki, okładka, fol. 1r–36v) • AP Lublin",
    ),
    ("Rozdziały I–VIII", "Rozdziały I–XII"),
    ("Karty 1–8", "Karty 1–12"),
    ("8 kart analityczne • 8 rozdziałów syntezy", "12 kart analitycznych • 12 rozdziałów syntezy"),
]

for old, new in replacements:
    assert old in src, f"Nie znaleziono kotwicy: {old}"
    src = src.replace(old, new)

chapters_9_12 = """
        <article id="rozdzial-9" class="chapter-card">
            <div class="chapter-header"><span class="chapter-num">Rozdział IX</span><h3>Rozrachunki sukcesyjne Grzymałowskich, Nowackich i Herszka (#51–#57)</h3></div>
            <p>W początkowych kartach Partii 3 (fol. 24v–27v) kontynuowany jest wielowątkowy dekret wójtowski dotyczący rozliczeń majątkowych między burmistrzem Wojciechem Grzymałowskim (z żoną Teresą), Katarzyną Nowacką (wdową po lentwójcie Wojciechu Nowackim) oraz Żydem kraśnickim Herszkiem (kwoty 496 zł, 155 zł, 80 zł, 57 zł i 206 zł), z prawem apelacji do Sądu Zamku Zamoyskiego i relacją bedela Macieja Magierskiego.</p>
        </article>
        <article id="rozdzial-10" class="chapter-card">
            <div class="chapter-header"><span class="chapter-num">Rozdział X</span><h3>Testament i inwentarz ruchomości Zofii z Wolaków Cnociny (#59–#65)</h3></div>
            <p>Kluczowy zespół aktów z 11 III, 16 III i 30 III 1701 r. (fol. 28v–31v) obejmuje oblatowany testament Zofii Cnociny (1v. Macieja Skrzypka, 2v. Wojciecha Cnoty kuśnierza), sprzedaż jej chałupy z ogrodem przez opiekunów Stanisława Jesiurkiewicza i Stanisława Soleckiego Grzegorzowi Wilkowi za 180 zł (z zastrzeżeniem praw syna Augustyna przebywającego w wojsku) oraz szczegółowy inwentarz sprzętu domowego i zabudowań.</p>
        </article>
        <article id="rozdzial-11" class="chapter-card">
            <div class="chapter-header"><span class="chapter-num">Rozdział XI</span><h3>Spory przedmiejskie: Jagiełkowie, Kurdupowie i Zdebik–Panek (#53, #66–#72)</h3></div>
            <p>Akta z kwietnia 1701 r. dokumentują obrót ziemią na Przedmieściu Góry (sprzedaż roli przez Andrzeja Panka Tomaszowi Zdebikowi za 150 zł) oraz dwie serie przesłuchań świadków (inkwizycji): spór Wawrzyńca Jagiełki i teścia Szymona Stolarczyka z ojcem Tomaszem Jagiełkiem o nakłady na Suchyniach oraz spór wdowy Agnieszki Kurdupowej z pasierbem Wojciechem Kurdupem o dożywocie.</p>
        </article>
        <article id="rozdzial-12" class="chapter-card">
            <div class="chapter-header"><span class="chapter-num">Rozdział XII</span><h3>Ordynacje rodzinne, zastawy i obdukcja ran z kwietnia 1701 r. (#73–#75)</h3></div>
            <p>Końcowe karty Partii 3 (fol. 35v–36v) przynoszą ordynację majątkową Pawła Madeja dla syna Szymona Madejczyka (11 IV 1701), trzyletni zastaw niwki roli Błażeja Stachowicza na rzecz Bartłomieja Piękcia za 80 zł oraz drastyczną protestację Krystyny Furkliny i jej córki Katarzyny przeciwko mężowi Katarzyny, Tomaszowi Kępce, popartą urzędową obdukcją krwawych ran.</p>
        </article>"""

anchor_ch = "        </article>'''\n\nanalytics_html"
assert anchor_ch in src, "Nie znaleziono kotwicy rozdziałów!"
src = src.replace(anchor_ch, "        </article>" + chapters_9_12 + "'''\n\nanalytics_html")

cards_9_12 = """
            <div class="analytics-card">
                <span class="analytics-kicker">Karta 9 • Rozrachunki i apelacje</span>
                <h4>Sprawa Nowackiej i Grzymałowskich (#51–#57)</h4>
                <p>Złożone rozliczenia rejestrów między mieszczanami a Żydem Herszkiem na łączną sumę 496 zł oraz apelacja do Sądu Zamku Zamoyskiego.</p>
            </div>
            <div class="analytics-card">
                <span class="analytics-kicker">Karta 10 • Kultura materialna</span>
                <h4>Testament i inwentarz Zofii Cnociny (#59–#65)</h4>
                <p>Szczegółowy wykaz sprzętów (stolik, skrzynka, 11 garnców, dzbanek zielony, 6 łyżek, cepy) oraz sprzedaż chałupy Grzegorzowi Wilkowi za 180 zł.</p>
            </div>
            <div class="analytics-card">
                <span class="analytics-kicker">Karta 11 • Inkwizycje sądowe</span>
                <h4>Spory Jagiełków i Kurdupów (#66–#72)</h4>
                <p>Zeznania świadków (W. Janeczek, J. Nowaczek, Z. Madejczykowa, K. Szczęsny, T. Celej) zakończone dekretami z kwietnia 1701 r.</p>
            </div>
            <div class="analytics-card">
                <span class="analytics-kicker">Karta 12 • Obyczajowość i zastawy</span>
                <h4>Madejowie, Stachowicz i sprawa Kępki (#73–#75)</h4>
                <p>Podział majątku Pawła Madeja, zastaw roli na 80 zł oraz obdukcja ran Katarzyny Furkliny pobitej przez męża Tomasza Kępkę.</p>
            </div>"""

anchor_cards = "        </div>'''\nmain_data_json"
assert anchor_cards in src, "Nie znaleziono kotwicy kart analitycznych!"
src = src.replace(anchor_cards, cards_9_12 + "\n        </div>'''\nmain_data_json")

with open("generate_j27_html_part3_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("OK: Wygenerowano generate_j27_html_part3_authentic.py")
