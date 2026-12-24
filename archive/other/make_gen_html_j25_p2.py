with open("generate_j25_html_part1_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

replacements = [
    ("main_data_j25_part1.json", "main_data_j25_part2.json"),
    ("gen_data_j25_part1.json", "gen_data_j25_part2.json"),
    ("Partia 1 (skany 1–25 z 179)", "Partie 1–2 (skany 1–50 z 179)"),
    ("Partia 1: skany 1–25 z 179 (metryki, okładka, fol. 1r–10r) • AP Lublin", "Partie 1–2: skany 1–50 z 179 (metryki, okładka, fol. 1r–22r) • AP Lublin"),
    ("Rozdziały I–IV", "Rozdziały I–VIII"),
    ("Karty 1–4", "Karty 1–8"),
    ("4 karty analityczne • 4 rozdziałów syntezy", "8 kart analitycznych • 8 rozdziałów syntezy"),
    ("4 karty analityczne • 4 rozdziały syntezy", "8 kart analitycznych • 8 rozdziałów syntezy"),
]

for old, new in replacements:
    if old in src:
        src = src.replace(old, new)

assert "main_data_j25_part2.json" in src
assert "gen_data_j25_part2.json" in src
assert "Rozdziały I–VIII" in src
assert "Karty 1–8" in src

new_chapters = """        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział V: Młynarze, spadek rajcy Smosnowskiego i kwit synagogi od Węglińskiego (skany 26–31)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 10v–13r</code> (21 III – 22 IV <strong>1689 r.</strong>) otwiera drastyczna obdukcja młynarza grobelnego <strong>Bartłomieja Witobka</strong> pobitego przez własnego syna <strong>Adama</strong> (#26). Zbiorcza kontumacja z 1 IV 1689 r. obejmuje 7 mieszczan pozwanych przez <strong>Stanisława Babrawskiego</strong> (#28), a obszerny dział spadkowy sukcesorów śp. rajcy <strong>Jakuba Smosnowskiego</strong> dokumentuje podział domu na Rynku i gruntów w Budzyniu między wdowę <strong>Marynę</strong> oraz zięciów <strong>Bartłomieja Półchłopka</strong>, <strong>Stanisława Bakałarczyka</strong> i <strong>Wojciecha Tokarczyka</strong> (#29). Wyjątkową wartość źródłową ma oblata kwitu z 1688 r. wystawionego w Rudce przez szlachcica <strong>Andrzeja Węglińskiego</strong> dla starszego synagogi <strong>Macieja Jozefowicza</strong> (#31).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział VI: Proces o zadanie czarów przeciw Katarzynie Borowikowej i wyderkafy bractwa (skany 32–38)</h2>
          <div class="chapter-content">
            <p>Na kartach <code>fol. 13v–16v</code> (25 IV – 9 V <strong>1689 r.</strong>) rozegrał się głośny proces z oskarżenia <strong>Kazimierza Kosińskiego [Koszykowskiego?]</strong> przeciw <strong>Katarzynie i Maciejowi Borowikowym</strong> o zadanie czarów w podarku (#32–#35). Po wysłuchaniu pięciu świadków (m.in. <strong>Grzegorza Pęcławskiego</strong>, <strong>Jana Nolaka</strong> i <strong>Maryny Dąbkowej</strong>) sąd oczyścił Borowikową z zarzutu pod warunkiem przysięgi i nakazał zgodę sąsiedzką (#35). Równolegle burmistrz i skarbnik bractwa różańcowego <strong>Szymon Kosiński</strong> egzekwował zaległe czynsze wyderkafowe (#35, #37), kuśnierz <strong>Łukasz Moraz</strong> z Dzierzkowic procesował się z cechmistrzem <strong>Tomaszem Paszkowiczem</strong> o bójkę na jarmarku (#36–#38), a ks. <strong>Malachiasz Nichnowski</strong> pokwitował <strong>Jakuba Wardęgę</strong> z <code>25 zł</code> wyderkafu (#38).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział VII: Wyderkafy Konwentu, sprawa z Zakrzówka i transakcje byłego rajcy Nawrockiego (skany 39–45)</h2>
          <div class="chapter-content">
            <p>Skany #39–#45 (<code>fol. 17r–19v</code>, w tym dublet mikrofilmowy karty <code>fol. 18r</code> na #41–#42) ukazują zapis wyderkafu <code>25 zł</code> na dobrach ławnika <strong>Stanisława Skurzkiewicza</strong> na rzecz Konwentu Kraśnickiego (#39), kwitację córek śp. rajcy <strong>Jakuba Mroczkowskiego</strong> (#39), proces szlachetnego <strong>Krzysztofa Orzechowskiego</strong> i rajcy <strong>Grzegorza Guckiego</strong> przeciw <strong>Marcinowi Kłopotowi</strong> z Zakrzówka o bezprawne wycięcie drzewa na gonty (#41–#42) oraz dwie wielkie sprzedaże nieruchomości przez byłego rajcę <strong>Stanisława Nawrockiego</strong> na rzecz braci <strong>Macieja i Piotra Kępów</strong>: zagrody <em>Kaczmarskiej</em> za <code>160 zł</code> (#44) i <em>Kraczkowskiej</em> przy gościńcu sandomierskim za <code>500 zł</code> (#45).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział VIII: Bójka na jarmarku w Modliborzycach, spór graniczny i obligacja Taraszków (skany 46–50)</h2>
          <div class="chapter-content">
            <p>Ostatnia sekwencja Partii 2 (<code>fol. 20r–22r</code>, czerwiec <strong>1689 r.</strong>) zawiera barwną inkwizycję (6 świadków: <strong>Jakub Kaczka</strong>, <strong>Stanisław Baran</strong>, <strong>Stanisław Rzepka</strong>, <strong>Adam Porczyk</strong>, <strong>Sebastian Gąska</strong> i <strong>Stanisław Kowalik</strong>) o bójce wywołanej na jarmarku w Modliborzycach przed kramem <strong>Antoniego Chmielowskiego</strong> przez <strong>Szymona Łyżkę</strong> i braci <strong>Pikułów</strong> przeciw <strong>Stanisławowi Paciorkowi</strong> (#46–#48). Wpis z 20 VI 1689 r. dokumentuje zbiorowy proces <strong>Jakuba Lisa</strong> przeciw sześciu sąsiadom o zaoranie miedzy (#49), karę <code>2 zł</code> za zniewagę rajcy <strong>Szymona Kosińskiego</strong> (#50) oraz obligację na <code>30 zł</code> spisaną przez <strong>Stanisława Taraszka</strong> i jego żonę <strong>Katarzynę Jurkównę</strong> (#50).</p>
          </div>
        </article>'''"""

old_chapters_end = "        </article>'''\n\nanalytics_html"
assert old_chapters_end in src, "Nie znaleziono końca rozdziałów syntezy"
src = src.replace(old_chapters_end, new_chapters + "\n\nanalytics_html", 1)

new_cards = """        </article>
        <article class="analytic-card">
          <h2 class="card-title">🏠 5. Dział spadkowy rajcy Jakuba Smosnowskiego i kwit synagogi (#29, #31)</h2>
          <div class="card-content">
            <p>Inwentarz spadkowy po rajcy <strong>Jakubie Smosnowskim</strong> (#29) opisuje podział domu przy Rynku i ról w Budzyniu, a oblata kwitu szlachcica <strong>Andrzeja Węglińskiego</strong> z Rudki (#31) dokumentuje rozliczenia prowizyjne kahału kraśnickiego.</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🕯️ 6. Uniewinniający wyrok w procesie o zadanie czarów (#32–#35)</h2>
          <div class="card-content">
            <p>Po wysłuchaniu <code>5 świadków</code> w sprawie <strong>Kazimierza Kosińskiego</strong> przeciw <strong>Katarzynie Borowikowej</strong> sąd miejski uwolnił oskarżoną od zarzutu czarów pod przysięgą oczyszczającą (#35).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">💰 7. Transakcje byłego rajcy Nawrockiego na kwotę 660 zł (#44–#45)</h2>
          <div class="card-content">
            <p>Jednego dnia (<strong>8 VI 1689 r.</strong>) były rajca <strong>Stanisław Nawrocki</strong> sprzedał przedmieszczanom <strong>Maciejowi i Piotrowi Kępom</strong> dwie zagrody przy gościńcu sandomierskim za <code>160 zł</code> oraz <code>500 zł</code>.</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">⚔️ 8. Awantura na jarmarku w Modliborzycach i spór o drogę (#46–#50)</h2>
          <div class="card-content">
            <p>Zeznania <code>6 świadków</code> z okolicznych wsi odtwarzają bójkę na jarmarku w Modliborzycach (#46–#48), a skarga <strong>Jakuba Lisa</strong> przeciw sześciu sąsiadom ukazuje lokalne spory o zaorane miedze (#49).</p>
          </div>
        </article>'''"""

old_cards_end = "        </article>'''\nmain_data_json"
assert old_cards_end in src, "Nie znaleziono końca kart analitycznych"
src = src.replace(old_cards_end, new_cards + "\nmain_data_json", 1)

with open("generate_j25_html_part2_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Utworzono generate_j25_html_part2_authentic.py")
