#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Tworzy generate_j27_html_part6_authentic.py na bazie generate_j27_html_part5_authentic.py
finalizując 100% Jednostki 27 (skany 1-157) z Rozdziałami XXI-XXIV i Kartami 21-24.
"""

with open("generate_j27_html_part5_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

replacements = [
    ("main_data_j27_part5.json", "main_data_j27_part6.json"),
    ("gen_data_j27_part5.json", "gen_data_j27_part6.json"),
    ("Partie 1–5 (skany 1–125 z 157)", "Całość woluminu (157 / 157 skanów, 100%)"),
    (
        "Partie 1–5: skany 1–125 z 157 (metryki, okładka, fol. 1r–61v) • AP Lublin",
        "Całość jednostki: 157 / 157 skanów (100% — metryki, okładka, fol. 1r–77r, 1700–1701, 1827, 1959) • AP Lublin",
    ),
    ("Rozdziały I–XX", "Rozdziały I–XXIV"),
    ("Karty 1–20", "Karty 1–24"),
    ("20 kart analitycznych • 20 rozdziałów syntezy", "24 karty analityczne • 24 rozdziały syntezy"),
]

for old, new in replacements:
    assert old in src, f"Nie znaleziono kotwicy: {old}"
    src = src.replace(old, new)

chapters_21_24 = """
        <article id="rozdzial-21" class="chapter-card">
            <div class="chapter-header"><span class="chapter-num">Rozdział XXI</span><h3>Pamięć 70-letnia przedmieszczan oraz rewizja domu Grzymałowskiego (#126–#132)</h3></div>
            <p>W lipcu 1701 r. (fol. 62r–65r) sąd wójtowski odnotowuje wyjątkową inkwizycję historyczno-gruntową z 18 VII 1701 r., w której świadek Tomasz Jayczyk? sięga pamięcią 70 lat wstecz do czasów dawnego wójta Wojciecha Baranka? oraz karczmarzy na Staromieściu. Równolegle 19 VII 1701 r. podwójci Jan Barankowicz i ławnik Stefan Cieszkowic sporządzają dla arendarza Izaaka Herszowicza szczegółową rewizję domu Wojciecha Grzymałowskiego wraz z browarem i piwnicą.</p>
        </article>
        <article id="rozdzial-22" class="chapter-card">
            <div class="chapter-header"><span class="chapter-num">Rozdział XXII</span><h3>Straż ogniowa, zwłoki w studni i zabójstwo Mikołaja Pełki (#133–#143)</h3></div>
            <p>Akta z lipca i sierpnia 1701 r. ujawniają kryminalne realia Kraśnika: odnalezienie zwłok z czterema ranami w studni w ogrodzie Wawrzyńca Błaszkiewicza?, nocne zeznania strażników przeciwpożarowych (Kazimierza Skiby, Macieja Abela, Sebastiana Palucha i Żyda Jakuba Rubinowicza) z 20 VII 1701 r. o alarmie przy Bramie Lubelskiej oraz sądową obdukcję zwłok 30-letniego Mikołaja Pełki, zamordowanego przez Wojciecha Kowala (29 VIII 1701 r.).</p>
        </article>
        <article id="rozdzial-23" class="chapter-card">
            <div class="chapter-header"><span class="chapter-num">Rozdział XXIII</span><h3>Jesienne kontrakty, spór o marchew i apelacja rzeźnika Macały (#144–#155)</h3></div>
            <p>Wpisy z września i początku października 1701 r. dokumentują ugodę spadkową Prokopków (32 zł w trzech ratach), obdukcje po bójkach z kucharzem klasztornym Jakubem Wojtalowiczem? oraz spór Michała Kopećki z Sebastianem Podzonkiem o wyrywanie marchwi. W sprawie rzeźnika Józefa Macały przeciw Żydowi Izraelowi (świadek Berek Moszkowicz) sąd skazuje Macałę na 4 grzywny na Bractwo Różańcowe i 3 dni aresztu, po czym pozwany apeluje do sądów radzieckich.</p>
        </article>
        <article id="rozdzial-24" class="chapter-card">
            <div class="chapter-header"><span class="chapter-num">Rozdział XXIV</span><h3>Kodykologia zamknięcia: poświadczenie Sądu Pokoju z 1827 r. i mikrofilm z 1959 r. (#156–#157)</h3></div>
            <p>Ostatnią kartę rękopisu (fol. 77r, skan #156) stanowi oficjalne poświadczenie Sądu Pokoju Powiatu Kraśnickiego z 10 X 1827 r. (na mocy reskryptu Trybunału Cywilnego Województwa Lubelskiego nr 3076 z 14 VII 1827 r.), podpisane przez sędziego pokoju Dolińskiego? z pieczęcią, opisujące 76 kart woluminu oprawionego w tekturkę. Całość zamyka metryka końcowa mikrofilmu nr 110360 z 11 IX 1959 r. (#157).</p>
        </article>"""

anchor_ch = "        </article>'''\n\nanalytics_html"
assert anchor_ch in src, "Nie znaleziono kotwicy rozdziałów!"
src = src.replace(anchor_ch, "        </article>" + chapters_21_24 + "'''\n\nanalytics_html")

cards_21_24 = """
            <div class="analytics-card">
                <span class="analytics-kicker">Karta 21 • Pamięć lokalna i architektura</span>
                <h4>Świadek 70-letni i rewizja browaru (#128, #130–#131)</h4>
                <p>Zeznanie Tomasza Jayczyka? sięgające 70 lat wstecz do Staromieścia oraz detaliczny opis izb, browaru i piwnicy w domu Grzymałowskiego.</p>
            </div>
            <div class="analytics-card">
                <span class="analytics-kicker">Karta 22 • Bezpieczeństwo i kryminalistyka</span>
                <h4>Straż ogniowa i zabójstwo Mikołaja Pełki (#133–#135, #142)</h4>
                <p>Zeznania nocnych strażników przy Bramie Lubelskiej (20 VII 1701) oraz urzędowa obdukcja zwłok 30-letniego Mikołaja Pełki z 29 VIII 1701 r.</p>
            </div>
            <div class="analytics-card">
                <span class="analytics-kicker">Karta 23 • Sprawy bractwa i rzemieślników</span>
                <h4>Grzywny na Bractwo Różańcowe i kucharz klasztorny (#147–#155)</h4>
                <p>Wyrok na rzeźnika Józefa Macałę (4 grzywny na Bractwo Różańcowe i 3 dni aresztu), kucharz klasztorny oraz ostatni wpis z 5 X 1701 r.</p>
            </div>
            <div class="analytics-card">
                <span class="analytics-kicker">Karta 24 • Kodykologia i proweniencja</span>
                <h4>Atestacja Sądu Pokoju z 1827 r. i mikrofilm (#156–#157)</h4>
                <p>Poświadczenie sędziego pokoju Dolińskiego? z 10 X 1827 r. (76 kart, oprawa w tekturkę) oraz metryka końcowa mikrofilmu nr 110360 (11 IX 1959).</p>
            </div>"""

anchor_cards = "        </div>'''\nmain_data_json"
assert anchor_cards in src, "Nie znaleziono kotwicy kart analitycznych!"
src = src.replace(anchor_cards, cards_21_24 + "\n        </div>'''\nmain_data_json")

with open("generate_j27_html_part6_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("OK: Wygenerowano generate_j27_html_part6_authentic.py")
