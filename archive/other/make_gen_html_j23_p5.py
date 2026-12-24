with open("generate_j23_html_part4_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

replacements = [
    ("main_data_j23_part4.json", "main_data_j23_part5.json"),
    ("gen_data_j23_part4.json", "gen_data_j23_part5.json"),
    ("Partie 1–4 (skany 1–100 z 360)", "Partie 1–5 (skany 1–125 z 360)"),
    ("Partie 1–4: skany 1–100 z 360 (fol. 1r–48v + metryki) • AP Lublin", "Partie 1–5: skany 1–125 z 360 (fol. 1r–61r + metryki) • AP Lublin"),
    ("Rozdziały I–XVI", "Rozdziały I–XX"),
    ("Karty 1–16", "Karty 1–20"),
    ("16 kart analitycznych • 16 rozdziałów syntezy", "20 kart analitycznych • 20 rozdziałów syntezy"),
]

for old, new in replacements:
    assert old in src, f"Nie znaleziono ciągu: {old}"
    src = src.replace(old, new)

new_chapters = """        </article>
        <article class="synteza-card">
          <h3>XVII. Obrót ziemią i nieruchomościami na przedmieściach Kraśnika (V–VII 1682)</h3>
          <p>Skany #101, #104–#105, #108–#109, #111, #113 i #118 dokumentują intensywny obrót nieruchomościami w maju–lipcu 1682 r.: sprzedaż niwki po Wincentym Pająku przez Adama Zakrzewskiego z Lublina Janowi Piaseckiemu za 30 złp (#101), zamianę ćwierci roli Grzebieniowej na rolę na Piaskach między Wojciechem Bartoszkiem a Janem Raganem po 60 złp (#104–#105, #108), sprzedaż ogrodu na Podlesiu przez Wawrzyńca Prokopka Stanisławowi Kafarskiemu za 36 złp (#111), sprzedaż niwki Wojciecha Butki Piotrowi Kempce za 130 złp (#109, #113) oraz sprzedaż chałupki przy Bramie Lubelskiej przez Elżbietę Kuźmicową Wojciechowi Boczkowicowi za 60 złp (#118).</p>
        </article>
        <article class="synteza-card">
          <h3>XVIII. Spory spadkowe po Wincentym Koszelu i braciach Wardeszkach (V–VII 1682)</h3>
          <p>Karty #106–#107, #115–#117, #119, #122–#123 odtwarzają wieloetapowy spór o sukcesję po Wincentym Koszelu i matce Magierowskiej: najpierw Grzegorz Szadzik z małżonką wywalczyli od Stanisława Magierowskiego ćwierć roli z budynkiem i sadem (#115–#116), a następnie Wawrzyniec Kiechanek w imieniu żony Katarzyny (drugiej z sióstr) uzyskał wyrok nakazujący równy podział majątku wraz z ogrodem Organiścińskim i spłatą 50 złp długu (#123). Równolegle bracia Wojciech i Jakub Wardeszkowie podzielili dekretem sądu dwie ćwierci roli pod Wólką i na Piasku (#117, #119, #121–#122).</p>
        </article>
        <article class="synteza-card">
          <h3>XIX. Ochrona wspólnotowego wygonu na Przedmieściu Góry (VII 1682)</h3>
          <p>Skany #117, #119–#121 i #124–#125 dokumentują zbiorową akcję dziesiętnika Jakuba Liska [Lisa] i sąsiadów z Przedmieścia Góry przeciwko Wojciechowi Grzymkowi i Tomaszowi Jaszkowi o zaoranie wygonu pospolitego aż do drogi Niedrzwickiej i zatarasowanie przejazdu bydłu. Ławnicy (Balusiewic, Paźkiewicz, Słomkowski) przeprowadzili kilkakrotne wizje lokalne zakończone dekretem z 17 lipca 1682 r. (#125).</p>
        </article>
        <article class="synteza-card">
          <h3>XX. Konflikty obyczajowe, rzemieślnicze i oskarżenia o czary (V–VII 1682)</h3>
          <p>Wśród spraw obyczajowych i rzemieślniczych wyróżniają się: spór organisty kościelnego Jana Chobelewskiego z Grzegorzem Przybyszowskim (#102, #107, #110), protestacje wdów Zuzanny Pankowej i Anny Dubilowej przeciwko tkaczowi Kazimierzowi Rosyńskiemu o pobicie i rozrzucenie kramu (#109), skarga stolarza Piotra Gundka (#114), pobicie Kropicy Janaszkiewicowej przez Jacka Mularza (#112) oraz oskarżenie Jana Jasiewicza o zadanie czarów przez żonę Stanisława Ryczkowskiego (#124).</p>
        </article>'''"""

old_chapters_end = "        </article>'''\n\nanalytics_html"
assert old_chapters_end in src, "Nie znaleziono końca rozdziałów syntezy"
src = src.replace(old_chapters_end, new_chapters + "\n\nanalytics_html", 1)

new_cards = """        </article>
        <article class="analytics-card">
          <h3>17. Ceny ziemi i nieruchomości przedmiejskich w 1682 r.</h3>
          <p>Pięć szczegółowych transakcji z okresu maj–lipiec 1682 r. pozwala uchwycić lokalny rynek nieruchomości: ogród na Podlesiu kosztował 36 złp (#111), niwka na przedmieściu 30–130 złp (#101, #113), ćwierć roli na Piaskach i Grzebieniowskiej po 60 złp (#108), a chałupka przy Bramie Lubelskiej 60 złp (#118).</p>
        </article>
        <article class="analytics-card">
          <h3>18. Topografia Kraśnika: Podlesie, Góry, Piaski i Brama Lubelska</h3>
          <p>Wpisy Partii 5 precyzyjnie lokalizują przedmieścia Podlesie (#111), Góry z drogą Niedrzwicką (#117), Piaski (#108, #122), Bramę Lubelską z sąsiedztwem domu Edelmana Żyda (#118) oraz ogród Organiściński (#123).</p>
        </article>
        <article class="analytics-card">
          <h3>19. Dziesiętnik Jakub Lisek w obronie wspólnotowego wygonu</h3>
          <p>Proces przeciwko Wojciechowi Grzymkowi i Tomaszowi Jaszkowi (#117, #119–#121, #124–#125) pokazuje instytucjonalną rolę dziesiętnika miejskiego w ochronie wspólnotowych pastwisk i dróg przepędowych przed zawłaszczeniem.</p>
        </article>
        <article class="analytics-card">
          <h3>20. Rzemieślnicy i funkcjonariusze kościelni przed sądem wójtowskim</h3>
          <p>Akta z lata 1682 r. utrwalają obecność organisty Jana Chobelewskiego (#102, #110), tkacza Kazimierza Rosyńskiego (#109), stolarza Piotra Gundka (#114), bednarza i młynarza Wojciecha Jaworskiego (#112, #118) oraz kramarki Anny Dubilowej (#109).</p>
        </article>'''"""

old_cards_end = "        </article>'''\nmain_data_json"
assert old_cards_end in src, "Nie znaleziono końca kart analitycznych"
src = src.replace(old_cards_end, new_cards + "\nmain_data_json", 1)

with open("generate_j23_html_part5_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Utworzono generate_j23_html_part5_authentic.py")
