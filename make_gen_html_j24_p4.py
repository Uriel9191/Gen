with open("generate_j24_html_part3_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

replacements = [
    ("main_data_j24_part3.json", "main_data_j24_part4.json"),
    ("gen_data_j24_part3.json", "gen_data_j24_part4.json"),
    ("Partie 1–3 (skany 1–75 z 339)", "Partie 1–4 (skany 1–100 z 339)"),
    ("Partie 1–3: skany 1–75 z 339 (fol. 1r–35r + metryki) • AP Lublin", "Partie 1–4: skany 1–100 z 339 (fol. 1r–47v + metryki) • AP Lublin"),
    ("Rozdziały I–XII", "Rozdziały I–XVI"),
    ("Karty 1–12", "Karty 1–16"),
    ("12 kart analitycznych • 12 rozdziałów syntezy", "16 kart analitycznych • 16 rozdziałów syntezy"),
]

for old, new in replacements:
    assert old in src, f"Nie znaleziono ciągu: {old}"
    src = src.replace(old, new)

new_chapters = """        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XIII: Konflikty władzy wójtowskiej, fuzja Wierzbickiego i opieka Kempów (skany 76–81)</h2>
          <div class="chapter-content">
            <p>Otwarcie Partii 4 (<code>fol. 35v–38r</code>, #76–#81) zamyka spór wójta <strong>Michała Krzywickiego</strong> z burmistrzem <strong>Szymonem Kańkiewiczem</strong> i P. <strong>Chrzanowskim</strong>, w którym interweniowali żydowscy Starsi Kahalni z <strong>Berkiem</strong> na czele (#76). Na kolejnych kartach zapisano manifestację <strong>Jakuba Kubickiego</strong> o bezprawne pozwanie do dworu (#77), zapis opieki młodego <strong>Andrzeja Kempy</strong> nad bratem <strong>Mikołajem</strong> z własnoręcznym podpisem wójta (#78) oraz wyrok w sprawie szlach. <strong>Antoniego Wierzbickiego</strong> przeciw <strong>Adamowi Szydłowi</strong> o fuzję (strzelbę) wartości <code>24 złp</code> (#79–#80) i apelację <strong>Macieja Włodka</strong> do Trybunału Zamojskiego (#81).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XIV: Ćwierć Wardężyńska, sprawy rodzinne i obdukcja Chomentowskiej (skany 82–87)</h2>
          <div class="chapter-content">
            <p>Skany #82–#87 (<code>fol. 38v–41r</code>) dokumentują jesienne roki z października i listopada <strong>1757 r.</strong>: wizję ćwierci pola <em>Wardężyńska</em> z wykopanymi drzewkami owocowymi („świstki alias drzewina rodząca”, #82–#83), rozliczenia rodzinne <strong>Wawrzyńca Starego Brata</strong> ze szwagrem <strong>Wawrzyńcem Tokarzem</strong> (<code>30 złp</code>) i ojczymem <strong>Mikołajem Nowakiem</strong> (#84), obdukcję pobitej podróżnej <strong>Rozalii Chomentowskiej</strong> przeciw <strong>Antoniemu Dutkowskiemu</strong> (#85–#86), inkwizycję w Rzeczycy z udziałem poddanego Opata Koprzywnickiego <strong>Antoniego Kota</strong> (#87) oraz areszt rzeczy żydowskich założony przez <strong>Herszka Dawidowicza</strong> u <strong>Leyzora</strong> (#87).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XV: Środowisko malarskie Dereżowskiego i sprawa poddanego Łopaty (skany 88–93)</h2>
          <div class="chapter-content">
            <p>Na kartach <code>fol. 41v–44r</code> (#88–#93) wybija się sprawa pracowni malarskiej mistrza <strong>Józefa Dereżowskiego</strong>, jego towarzysza urodzonego <strong>Franciszka Sowińskiego</strong> i ucznia <strong>Szymona Kostrzewskiego</strong> w zatargu z <strong>Nowackim</strong> i <strong>Pawłem Kaźmierzem Młynarskim</strong> (#89–#90). Równolegle toczyły się inkwizycje w sprawie <strong>Wawrzyńca Krutkiewicza</strong> i pobicia <strong>Litara</strong> (#90–#91), zeznania <strong>Marianny Czubakowej</strong> o najściu poddanego <strong>Łopaty</strong> ze wsi Rzeczyca (#91–#92), obdukcja <strong>Augustynowej</strong> (#92) oraz wizja pobitego <strong>Bartłomieja Kilianka</strong> w lutym 1757 r. (#93).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XVI: Proces o zepsute mięso, ugoda Ogonkowicza i zawieszenie rady (skany 94–100)</h2>
          <div class="chapter-content">
            <p>Zamykająca Partię 4 sekwencja (#94–#100, <code>fol. 44v–47v</code>) łączy akty z różnych miesięcy 1756–1758 r.: inkwizycję <strong>Jana Lubartowskiego</strong> przeciw <strong>Marcinowi Morelowi</strong> o zepsute mięso w komorze (#94), kradzież rzepy i marchwi u <strong>Macieja Lubowickiego</strong> (#95), ugodę <strong>Antoniego Ogonkowicza</strong> z ławnikiem <strong>Szymonem Krzeszowskim</strong> na <code>30 złp</code> z 1756 r. (#96), listę siedmiu świadków przy zapisie <strong>Marianny Zdunikowej</strong> (#97), dramatyczne oświadczenie wójta o zawieszeniu rady miejskiej (<em>carebunt activitate</em>) z odwołaniem do <strong>Ordynacji Zamoyskiej</strong> (#99) oraz manifestację <strong>Matyasza Tokarczyka</strong> przeciw <strong>Grzegorzowi Jardakowi</strong> i rozliczenie <code>122 złp</code> za skóry (#100).</p>
          </div>
        </article>'''"""

old_chapters_end = "        </article>'''\n\nanalytics_html"
assert old_chapters_end in src, "Nie znaleziono końca rozdziałów syntezy"
src = src.replace(old_chapters_end, new_chapters + "\n\nanalytics_html", 1)

new_cards = """        </article>
        <article class="analytic-card">
          <h2 class="card-title">🤝 13. Interwencja Starszych Kahalnych i fuzja Wierzbickiego (#76–#80)</h2>
          <div class="card-content">
            <p><strong>Berek Starszy Kahalny</strong> powstrzymał Chrzanowskiego przed pobiciem wójta (#76), zaś szlachetny <strong>Antoni Wierzbicki</strong> wygrał spór o fuzję wartości <code>24 złp</code> z <strong>Adamem Szydłem</strong> (#79–#80).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🌳 14. Ćwierć Wardężyńska, Opat Koprzywnicki i areszt Dawidowicza (#82–#87)</h2>
          <div class="card-content">
            <p>Wizja wykopanej „drzewiny rodzącej” na Wardężyńskiej (#82–#83), zeznanie poddanego Opata Koprzywnickiego <strong>Antoniego Kota</strong> (#87) oraz areszt rzeczy <strong>Herszka Dawidowicza</strong> (#87) ukazują relacje majątkowe miasta i okolic.</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🎨 15. Cech malarzy Dereżowskiego i sprawa poddanego Łopaty (#89–#93)</h2>
          <div class="card-content">
            <p>Zeznania ucznia <strong>Szymona Kostrzewskiego</strong> i towarzysza <strong>Franciszka Sowińskiego</strong> z pracowni <strong>Józefa Dereżowskiego</strong> (#89–#90, #98) stanowią unikalne źródło do dziejów malarstwa prowincjonalnego.</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">⚖️ 16. Zawieszenie rady miejskiej (carebunt activitate) i Ordynacja Zamoyska (#96–#100)</h2>
          <div class="card-content">
            <p>Dekret wójta z 20 IX 1757 r. (#99) zawieszający aktywność burmistrza i rady do czasu oczyszczenia przed <strong>Ordynacją Zamoyską</strong> dokumentuje ostry kryzys ustrojowy w Kraśniku.</p>
          </div>
        </article>'''"""

old_cards_end = "        </article>'''\nmain_data_json"
assert old_cards_end in src, "Nie znaleziono końca kart analitycznych"
src = src.replace(old_cards_end, new_cards + "\nmain_data_json", 1)

with open("generate_j24_html_part4_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Utworzono generate_j24_html_part4_authentic.py")
