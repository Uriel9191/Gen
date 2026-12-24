with open("generate_j24_html_part1_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

replacements = [
    ("main_data_j24_part1.json", "main_data_j24_part2.json"),
    ("gen_data_j24_part1.json", "gen_data_j24_part2.json"),
    ("Partia 1 (skany 1–25 z 339)", "Partie 1–2 (skany 1–50 z 339)"),
    ("Partia 1: skany 1–25 z 339 (fol. 1r–10r + metryki) • AP Lublin", "Partie 1–2: skany 1–50 z 339 (fol. 1r–23v + metryki) • AP Lublin"),
    ("Rozdziały I–IV", "Rozdziały I–VIII"),
    ("Karty 1–4", "Karty 1–8"),
    ("4 karty analityczne • 4 rozdziały syntezy", "8 kart analitycznych • 8 rozdziałów syntezy"),
]

for old, new in replacements:
    assert old in src, f"Nie znaleziono ciągu: {old}"
    src = src.replace(old, new)

new_chapters = """        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział V: Zamknięcie roku 1682 i inkwizycja propinacyjna z 1776 r. (skany 26–30)</h2>
          <div class="chapter-content">
            <p>Skany #26–#28 zamykają wiosenne protokoły z kwietnia 1682 r.: Żyd <strong>Judka Feliks</strong> z małżonką <strong>Mirel</strong> kwitują <strong>Jakuba i Katarzynę Lisów</strong> z <code>50 złp</code> za ćwierć roli Bałajowskiej (#26), a <strong>Dorota Jajczykowa</strong> składa szczegółowe zeznanie o dziejach ogrodu <strong>Kozłów</strong>, <strong>Wardęgów</strong> i <strong>Magierowskich</strong> (#27–#28). Od skanu #29 (<code>fol. 12r–12v</code>) następuje gwałtowny przeskok do <strong>16 maja 1776 r.</strong> — inkwizycji w sprawie propinacji kraśnickiej przeciwko <strong>Janowi Szubartowskiemu</strong> z zeznaniami Żydów <strong>Arona Cudykiewicza</strong> i <strong>Jury Winiarza</strong> oraz parobków i młynarczyka (#29–#30).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział VI: Konstytucja Sejmowa z 1775 r. — „Podymne Generalne” (skany 31–36)</h2>
          <div class="chapter-content">
            <p>Na kartach <code>fol. 13r–15v</code> (#31–#36) wpisano pełny tekst oblatowanej w grodzie warszawskim konstytucji Sejmu Rozbiorowego z <strong>13 kwietnia 1775 r.</strong> o podatku <em>Podymnego Generalnego</em> (wniesionej przez sekretarza konfederacji generalnej <strong>Floriana Junoszę Drewnowskiego</strong>). Dokument dzieli miasta na klasy powyżej i poniżej <code>300 kominów</code>, ustala stawki od <code>4 złp</code> w miasteczkach rolniczych do <code>16 złp</code> w Warszawie oraz zalicza województwo lubelskie do pierwszej klasy wsi (<code>7 złp</code> od komina/chałupy), zwalniając zakony żebrzące, browary i kuźnie.</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział VII: Pobicie cieśli, najście na Zelmana Moskowicza i sprawa Pilaszkiewicza (skany 37–42)</h2>
          <div class="chapter-content">
            <p>Po pustych niefilmowanych stronach <code>fol. 16–16v</code> księga przechodzi do akt z lat <strong>1757–1758</strong> (#37–#42). W lutym 1757 r. <strong>Mikołaj Synow</strong> z synami <strong>Jana Łonarta</strong> napadli na dom arendowany przez Żyda <strong>Zelmana Moskowicza</strong>, bijąc cieśli <strong>Wojciecha Rutkowskiego</strong> (#37) i <strong>Macieja Karoka</strong> z Opatowa (#38) oraz rabując 4 półmiski i 4 garce cynowe (#38–#39). W lipcu 1758 r. urząd dokonał dramatycznej obdukcji rajcy <strong>Grzegorza Pilaszkiewicza</strong> pobitego i związanego powrozami przez własnych synów <strong>Tomasza, Stanisława i Wawrzyńca</strong> (#41), a w czerwcu 1758 r. skazano <strong>Aleksandrową Baiatską</strong> za pobicie <strong>Jędrzejowej Boguckiej</strong> i wyrwanie kołtuna (#42).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział VIII: Malarze opatowscy, sitarz z Józefowa i apelacja ławnika Barankiewicza (skany 43–50)</h2>
          <div class="chapter-content">
            <p>Skany #43–#50 dokumentują spory rzemieślnicze z września <strong>1757 r.</strong>: ugodę mieszczanina opatowskiego, magistra kunsztu malarskiego <strong>Józefa Dereszowskiego</strong> i towarzysza <strong>Franciszka Sowińskiego</strong> z niepiśmiennym <strong>Szymonem Nowackim</strong> (autografy malarzy i znak krzyża Nowackiego, #45) oraz głośny proces sitarza z Józefowa <strong>Wawrzyńca Królikiewicza</strong> przeciwko ławnikowi <strong>Franciszkowi Barankiewiczowi</strong> o pobicie przed kościołem św. Ducha i bezprawne uwięzienie (#46–#49). Skazany na grzywny i wieżę Barankiewicz apelował do <strong>Trybunału Zamojskiego</strong> i zaprotestował przeciwko całemu składowi sądu (#49–#50).</p>
          </div>
        </article>'''"""

old_chapters_end = "        </article>'''\n\nanalytics_html"
assert old_chapters_end in src, "Nie znaleziono końca rozdziałów syntezy"
src = src.replace(old_chapters_end, new_chapters + "\n\nanalytics_html", 1)

new_cards = """        </article>
        <article class="analytic-card">
          <h2 class="card-title">🍺 5. Inkwizycja propinacji kraśnickiej z 16 V 1776 r. (#29–#30)</h2>
          <div class="card-content">
            <p>Przeskok do 1776 r. odsłania zeznania Żydów <strong>Arona Cudykiewicza</strong> i <strong>Jury Winiarza</strong> oraz parobków przeciwko <strong>Janowi Szubartowskiemu</strong> o nadużycia przy słodach nad mytem w winnicy skarbowej (#29–#30).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">📜 6. Konstytucja Sejmowa z 13 IV 1775 r. — Podymne Generalne (#31–#36)</h2>
          <div class="card-content">
            <p>Pełny wpis ustawy podatkowej z 1775 r. dokumentuje ogólnopolskie taryfy kominowe (<code>4–16 złp</code> w miastach, <code>7 złp</code> we wsiach woj. lubelskiego) oraz obowiązek zaprzysięgania rejestrów przez magistraty (#31–#36).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🎨 7. Mistrzowie malarscy z Opatowa i dramat rodzinny Pilaszkiewiczów (#41, #43, #45)</h2>
          <div class="card-content">
            <p>Własnoręczne podpisy malarzy <strong>Józefa Dereszowskiego</strong> i <strong>Franciszka Sowińskiego</strong> przy ugodzie z 13 IX 1757 r. (#45) oraz obdukcja rajcy <strong>Grzegorza Pilaszkiewicza</strong> związanego przez własnych synów (#41) ukazują życie społeczne XVIII-wiecznego Kraśnika.</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">⚖️ 8. Proces sitarza z Józefowa i bunt ławnika Barankiewicza (#46–#50)</h2>
          <div class="card-content">
            <p>Skazanie ławnika <strong>Franciszka Barankiewicza</strong> za nadużycie władzy wobec przyjezdnego sitarza z Józefowa wywołało jego apelację do <strong>Trybunału Zamojskiego</strong> i manifestację przeciwko całemu składowi sądu wójtowskiego (#46–#50).</p>
          </div>
        </article>'''"""

old_cards_end = "        </article>'''\nmain_data_json"
assert old_cards_end in src, "Nie znaleziono końca kart analitycznych"
src = src.replace(old_cards_end, new_cards + "\nmain_data_json", 1)

with open("generate_j24_html_part2_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Utworzono generate_j24_html_part2_authentic.py")
