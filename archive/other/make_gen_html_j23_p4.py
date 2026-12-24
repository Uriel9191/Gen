with open("generate_j23_html_part3_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

replacements = [
    ("main_data_j23_part3.json", "main_data_j23_part4.json"),
    ("gen_data_j23_part3.json", "gen_data_j23_part4.json"),
    ("Partie 1–3 (skany 1–75 z 360)", "Partie 1–4 (skany 1–100 z 360)"),
    ("Partie 1–3: skany 1–75 z 360 (fol. 1r–37r + metryki) • AP Lublin", "Partie 1–4: skany 1–100 z 360 (fol. 1r–48v + metryki) • AP Lublin"),
    ("Rozdziały I–XII", "Rozdziały I–XVI"),
    ("Karty 1–12", "Karty 1–16"),
    ("12 kart analitycznych • 12 rozdziałów syntezy", "16 kart analitycznych • 16 rozdziałów syntezy"),
]

for old, new in replacements:
    assert old in src, f"Nie znaleziono ciągu: {old}"
    src = src.replace(old, new)

new_chapters = """        </article>
        <article class="synteza-card">
          <h3>XIII. Kontynuacja akt z początku 1674 r. i spory rzemieślnicze (1674)</h3>
          <p>Skany #76–#78 (fol. 37v–38v) zamykają wstawkę chronologiczną z początku 1674 r.: niestanne Pawła Chmarowica z pozwu Stanisława Nawrockiego (#76), dekret o 7 złp dla Jakuba Liska od Macieja Szczepika, obdukcje ran Abrahama Żyda pobitego przez karczmarza Piotra Rzepkę (#77), Wojciecha Kostki pobitego przez brata Marcina (#77–#78) i Macieja Biernatka (#78), a także litkup Mośka Koplika z Wawrzyńcem Zającem i jego żoną Elżbietą (#78).</p>
        </article>
        <article class="synteza-card">
          <h3>XIV. Spory urzędnicze, obyczajowe i obrót gruntami w latach 1681–1682</h3>
          <p>Od fol. 39r (#79) księga powraca do lat 1681–1682. Wybijają się: sprawa o pobicie ławnika Sebastiana Balusiewica przez Marcina Sitarskiego (#79–#80, #82), sprzedaż roli na Przedmieściu Kraśnickim przez Piotra Tokarza Wojciechowi Kudrelskiemu [Kudelskiemu?] za 70 złp (#79), proces Tomasza Stasicy o poszarpanie kożucha przez psy Jana Smoleckiego (#81–#82) oraz rozległy spór graniczno-majątkowy Jana Piaseckiego z Maciejem Kempką (#85–#87, #90).</p>
        </article>
        <article class="synteza-card">
          <h3>XV. Krawiectwo, zastawy sukien i rozliczenie 20-letniej opieki Rogalewskich (1681)</h3>
          <p>Karty #83, #86–#88, #97 i #100 dokumentują działalność krawca Wawrzyńca Łyżkowica (targ domku za 6 złp, zastaw sukni u Żydówki Marbuty za 2 złp 12 gr, dekret przeciwko młynarzowi Wojciechowi Gawińskiemu [Galińskiemu?] oraz pobicie przez Jacka Mularza). Z kolei karty #91, #93–#94 zawierają szczegółowe rozliczenie 20-letniej opieki (1660–1680) nad dobrami Jana i Agnieszki Rogalewskich przez czterech opiekunów (Balusiewic, Szypuła, Ćwikła, Rzepkowski).</p>
        </article>
        <article class="synteza-card">
          <h3>XVI. Egzekucja opiekuńcza na polu Wronińskim i kwitacja Pawła Chmarowica (1682)</h3>
          <p>Karty #82 oraz #95–#96 (z dubletem #98) przedstawiają pełny przebieg egzekucji sądowej w sprawie opiekuńczej Marianny Komieronki (w asyście opiekuna Wojciecha Dziwanowskiego [Dziewanowskiego?]) przeciwko Pawłowi Chmarowicowi: od pozwu o 45 złp z dekretu 1680 r., przez intromisję ławników i areszt pola Wronińskiego (17 IV 1682), aż po ostateczną kwitację na 75 złp (kapitał + 10-letnia prowizja) z 29 IV 1682 r.</p>
        </article>'''"""

old_chapters_end = "        </article>'''\n\nanalytics_html"
assert old_chapters_end in src, "Nie znaleziono końca rozdziałów syntezy"
src = src.replace(old_chapters_end, new_chapters + "\n\nanalytics_html", 1)

new_cards = """        </article>
        <article class="analytics-card">
          <h3>13. Krawiec Wawrzyniec Łyżkowic i rynek odzieżowy Kraśnika</h3>
          <p>Sprawy Wawrzyńca Łyżkowica (#83, #86–#88, #97, #100) odsłaniają realia rzemiosła krawieckiego: ceny szycia sukien, czapek i poprawy kontuszy, praktykę zastawiania odzieży u Żydów (2 złp 12 gr) oraz konflikty z młynarzami i mularzami.</p>
        </article>
        <article class="analytics-card">
          <h3>14. Długoletnia administracja majątkiem sierocym (1660–1680)</h3>
          <p>Rozliczenie opieki nad dobrami Wacława i Anny Rogalewskich (#91, #93–#94) jest unikatowym 20-letnim zestawieniem dochodów z arendy ogrodu, roli i stawiska w Kraśniku.</p>
        </article>
        <article class="analytics-card">
          <h3>15. Mechanizm egzekucji sądowej: intromisja, areszt i kwitacja</h3>
          <p>Proces Marianny Komieronki przeciwko Pawłowi Chmarowicowi (#82, #95–#96) krok po kroku ilustruje procedurę egzekucyjną sądu wójtowskiego: dekret, wwiązanie w grunt (pole Wronińskie), zakaz orania i siania oraz ugodową kwitację.</p>
        </article>
        <article class="analytics-card">
          <h3>16. Bezpieczeństwo publiczne i Sąd Wielki Gajony (1681–1682)</h3>
          <p>Skazanie Szymona Mosarczyka za odbicie więzienia miejskiego (#92), kary więzienia o chlebie i wodzie za kradzież prosa (#93) oraz posiedzenie Sądu Wielkiego Gajonego z udziałem wójta Ubalda Janaszkowica (#100) ukazują surowość i porządek kraśnickiego wymiaru sprawiedliwości.</p>
        </article>'''"""

old_cards_end = "        </article>'''\nmain_data_json"
assert old_cards_end in src, "Nie znaleziono końca kart analitycznych"
src = src.replace(old_cards_end, new_cards + "\nmain_data_json", 1)

with open("generate_j23_html_part4_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Utworzono generate_j23_html_part4_authentic.py")
