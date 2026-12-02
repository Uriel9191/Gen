with open("generate_j24_html_part13_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

replacements = [
    ("main_data_j24_part13.json", "main_data_j24_part14.json"),
    ("gen_data_j24_part13.json", "gen_data_j24_part14.json"),
    ("Partie 1–13 (skany 1–325 z 339)", "Kompendium kompletne — 100% jednostki (skany 1–339 z 339)"),
    ("Partie 1–13: skany 1–325 z 339 (fol. 1r–158r + metryki) • AP Lublin", "100% Jednostki 24: skany 1–339 z 339 (fol. 1r–163v, wyklejka 1820, metryki 1959) • AP Lublin"),
    ("Rozdziały I–LII", "Rozdziały I–LV"),
    ("Karty 1–52", "Karty 1–55"),
    ("52 karty analityczne • 52 rozdziały syntezy", "55 kart analitycznych • 55 rozdziałów syntezy"),
]

for old, new in replacements:
    if old in src:
        src = src.replace(old, new)

assert "main_data_j24_part14.json" in src
assert "gen_data_j24_part14.json" in src
assert "Rozdziały I–LV" in src
assert "Karty 1–55" in src

new_chapters = """        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LIII: Sprawy z czerwca–lipca 1749 r. — długi po ks. Putehłopskim, obdukcja krawca Nissyna i bójka ławnika z młynarzem (skany 326–332)</h2>
          <div class="chapter-content">
            <p>Ostatnia sekwencja chronologiczna roku <strong>1749</strong> (<code>fol. 158v–161v</code>, 18 VI – 14 VII 1749 r.) otwiera sprawę długu <code>245 zł</code> przekazanego przez umierającego ks. kustosza <strong>Stanisława Putehłopskiego</strong> na rzecz ks. kustosza <strong>Jana Kozłowskiego</strong> przeciw <strong>Wojciechowi Łakowskiemu</strong> ze wskazaniem na świadectwo młynarza górnego <strong>Jakuba Bieteckiego [Bieleckiego?]</strong> (#326), wyrok w sprawie <strong>Wulfa Ickowicza</strong> z przysięgą w bożnicy na rotale (#327) oraz drastyczną obdukcję ran pobitego krawca <strong>Nissyna Jakubowicza</strong> i jego żony <strong>Itki</strong> przez kaprala <strong>Dobrowolskiego</strong>, zakończoną ugodą za <code>6 talarów bitych</code> (#327, #329). Na kartach #328–#332 odnotowano też kradzież sukna kupca <strong>Szymona Frankiewicza</strong> przez parobka z Wilkołaza, barwną bójkę ławnika <strong>Antoniego Pilaszkiewicza</strong> z młynarzem <strong>Janem Szubartowskim</strong> z użyciem łopaty chlebowej i zydla (#329–#332) oraz ugodę pobitego poddanego <strong>Wojciecha Stefanka</strong> z ks. administratorem <strong>Zaskim</strong> za <code>10 zł</code> przy udziale wójta wilkołaskiego <strong>Jana Chomika</strong> (#332).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LIV: Przemieszana składka z lat 1734–1735 — obdukcje z dóbr wicegerenta Domoradzkiego i komplanacje miejskie (skany 333–336)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 162r–163v</code> (dawna paginacja <code>161</code>) stanowią wszyty wtórnie na końcu woluminu starszy sekstern z lat <strong>1734–1735</strong>. Zawiera on inkwizycję z instancji <strong>Jana Pastuchy</strong> o uderzenie szklanką w twarz <strong>Wojciecha Łakowskiego</strong> za <code>10 gr</code> od pasania jałówki (#333), obdukcje ciężko pobitych Żydów <strong>Lewka Szmulowicza</strong> i <strong>Abusia Jachymowicza</strong> (z 21 IV 1734 r.) przez syna gospodarza dworskiego z części śp. <strong>Słowickiego</strong>, a wówczas wicegerenta lubelskiego <strong>Stanisława Domoradzkiego</strong> (#333–#334), komplanację <strong>Szymonowej Pinkwasowej</strong> o pobicie na jarmarku św. Marcina z okazji soli w piwie (#335) oraz zeznania byłego wójta <strong>Grzegorza Rycerza</strong> i świadków bójki <strong>Mikołaja Grymka</strong> z kowalem (#335–#336).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LV: Wyklejka Sądu Pokoju z 1820 r., metryczka mikrofilmu z 1959 r. i bilans całej Jednostki 24 (skany 337–339)</h2>
          <div class="chapter-content">
            <p>Wolumin zamykają dwie karty wtórnie użytej makulatury introligatorskiej z XIX w.: drukowany formularz <strong>Sądu Pokoju Powiatu Kraśnickiego</strong> z dnia <code>12 IV 1820 r.</code> (Nr <code>465</code>) w sprawie zaświadczenia dla jedynaka (#337–#338) oraz metryczka końcowa mikrofilmu nr <code>110403</code> z <code>30 X 1959 r.</code> (#339). Pełne opracowanie <strong>100% skanów (339 z 339)</strong> Jednostki 24 potwierdza jej złożoną, wielowarstwową strukturę kodykologiczną (<code>1682–1776</code> z głównymi ciągami z lat 1682–1689, 1734–1735, 1749 i 1754–1760) oraz dokumentuje <strong>873 unikalne profile</strong> mieszczan, przedmieszczan, chłopów poddanych, duchowieństwa i kahału kraśnickiego.</p>
          </div>
        </article>'''"""

old_chapters_end = "        </article>'''\n\nanalytics_html"
assert old_chapters_end in src, "Nie znaleziono końca rozdziałów syntezy"
src = src.replace(old_chapters_end, new_chapters + "\n\nanalytics_html", 1)

new_cards = """        </article>
        <article class="analytic-card">
          <h2 class="card-title">⚔️ 53. Konflikty z garnizonem, duchowieństwem i bójka ławnika z młynarzem (#327–#332)</h2>
          <div class="card-content">
            <p>Obdukcja krawca <strong>Nissyna Jakubowicza</strong> i jego żony <strong>Itki</strong> pobitych przez kaprala <strong>Dobrowolskiego</strong> (ugoda za <code>6 talarów bitych</code>, #327, #329), bójka ławnika <strong>Antoniego Pilaszkiewicza</strong> z młynarzem <strong>Janem Szubartowskim</strong> (#329–#332) oraz ugoda ks. <strong>Zaskiego</strong> za <code>10 zł</code> (#332).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">📂 54. Kodykologiczny powrót do lat 1734–1735 na końcu księgi (#333–#336)</h2>
          <div class="card-content">
            <p>Ostatnie 4 karty tekstu aktowego (<code>fol. 162r–163v</code>) przynoszą przemieszaną składkę z lat <strong>1734–1735</strong>: obdukcje z dóbr wicegerenta <strong>Stanisława Domoradzkiego</strong>, komplanację <strong>Szymonowej Pinkwasowej</strong> oraz inkwizycję byłego wójta <strong>Grzegorza Rycerza</strong>.</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🏛️ 55. Makulatura Sądu Pokoju z 1820 r. i zamknięcie 100% Jednostki 24 (#337–#339)</h2>
          <div class="card-content">
            <p>Jako tylną wyklejkę księgi użyto formularza <strong>Sądu Pokoju Powiatu Kraśnickiego</strong> z <code>12 IV 1820 r.</code> (#337–#338). Zamknięcie <strong>339 / 339 skanów</strong> dokumentuje łącznie <strong>873 unikalne osoby</strong> w Słowniku Genealogicznym.</p>
          </div>
        </article>'''"""

old_cards_end = "        </article>'''\nmain_data_json"
assert old_cards_end in src, "Nie znaleziono końca kart analitycznych"
src = src.replace(old_cards_end, new_cards + "\nmain_data_json", 1)

with open("generate_j24_html_part14_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Utworzono generate_j24_html_part14_authentic.py")
