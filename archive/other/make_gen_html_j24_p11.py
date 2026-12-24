with open("generate_j24_html_part10_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

replacements = [
    ("main_data_j24_part10.json", "main_data_j24_part11.json"),
    ("gen_data_j24_part10.json", "gen_data_j24_part11.json"),
    ("Partie 1–10 (skany 1–250 z 339)", "Partie 1–11 (skany 1–275 z 339)"),
    ("Partie 1–10: skany 1–250 z 339 (fol. 1r–121r + metryki) • AP Lublin", "Partie 1–11: skany 1–275 z 339 (fol. 1r–133r + metryki) • AP Lublin"),
    ("Rozdziały I–XL", "Rozdziały I–XLIV"),
    ("Karty 1–40", "Karty 1–44"),
    ("40 kart analitycznych • 40 rozdziałów syntezy", "44 kart analitycznych • 44 rozdziałów syntezy"),
    ("40 kart analitycznych • 40 rozdziały syntezy", "44 kart analitycznych • 44 rozdziały syntezy"),
    ("40 kart analitycznych • 40 rozdziałów syntezy", "44 kart analitycznych • 44 rozdziałów syntezy"),
]

for old, new in replacements:
    if old in src:
        src = src.replace(old, new)

assert "main_data_j24_part11.json" in src
assert "gen_data_j24_part11.json" in src
assert "Rozdziały I–XLIV" in src
assert "Karty 1–44" in src

new_chapters = """        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XLI: Dział spadkowy sióstr Bartoszek i sprawa próby otrucia żony burmistrza (skany 251–260)</h2>
          <div class="chapter-content">
            <p>Otwarcie Partii 11 (<code>fol. 121v–125v</code>, lipiec <strong>1759 r.</strong>) zawiera zamknięcie zeznań w sporze <strong>Pilaszkiewiczów</strong> (#251), obdukcję <strong>Antoniego Okonia</strong> przeciw majstrowi szewskiemu <strong>Szymonowi Nowackiemu</strong> (#251–#252), sprzedaż browaru <strong>Majera Szlasowicza</strong> dla <strong>Herszka Haymowicza</strong> (#252–#254, dublet mikrofilmowy <code>fol. 122v</code>), szczegółowy dział spadkowy czterech sióstr z domu <strong>Bartoszek</strong> (córki <strong>Kazimierza Bartosza</strong> i <strong>Marianny Tokarzówny</strong>) ze sporem <strong>Stanisława Wójcika</strong> przeciw <strong>Jakubowi Ryżykowi</strong> o spaloną chałupę (#253–#255, #257–#258) oraz sensacyjne oskarżenie burmistrza <strong>Łukasza Krzeszowskiego</strong> przeciw <strong>Agnieszce Posuniakównie</strong> o wsypanie trucizny do potrawy jego żony (#258–#260).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XLII: Bójki na łące, browar za 600 złp i pozew Zamku Zamojskiego dla kahałów (skany 261–267)</h2>
          <div class="chapter-content">
            <p>Skany #261–#267 (<code>fol. 126r–129r</code>, 18–30 VII <strong>1759 r.</strong>) dokumentują gwałtowny zatarg na kosy i widły między <strong>Wojciechem Pałką</strong> a <strong>Mikołajem Nowakiem</strong> o siano na łące (#261–#265, #267), zakup ćwierci <em>Ćwiekowskiej</em> przez <strong>Józefa Nowaczyka</strong> (#261–#263), intromisję <strong>Szamela Haymowicza</strong> na browar nabyty za <code>600 złp</code> (#265–#266) oraz łacińską relację woźnego <strong>Andrzeja Surowiaka</strong> o doręczeniu pozwu Sądu Komisarskiego Zamku Zamojskiego (z udziałem starosty <strong>Jana Jakuba Zamoyskiego</strong>, dziekana <strong>Aleksandra Trembińskiego</strong> i sędziego <strong>Franciszka Grzymały Dzierżanowskiego</strong>) dla kahałów w Kraśniku i Turobinie (#266–#267).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XLIII: Organista Frankiewicz, młynarz grobelny Bietecki i libertacja Piurkowskiego (skany 267–273)</h2>
          <div class="chapter-content">
            <p>Na kartach <code>fol. 129r–132r</code> (30 VII – 6 VIII <strong>1759 r.</strong>) odnotowano proces deputata <strong>Marcina Morela</strong> przeciw dawnemu rajcy <strong>Antoniemu Tokarzowi</strong> o pomówienie na sesji bractwa z zeznaniem organisty kraśnickiego <strong>Dominika Frankiewicza</strong> (#267–#269), manifestację <strong>Mikołaja Nowaka</strong> przeciw burmistrzowi <strong>Łukaszowi Krzeszowskiemu</strong> (#269–#270), skargę <strong>Piotra Tokarczyka</strong> na młynarza grobelnego <strong>Jakuba Bieteckiego</strong> (#270), manifestacje służącego <strong>Józefa Skórzyńskiego</strong> (#271), spory <strong>Andrzeja Łypki</strong> z <strong>Wojciechem Curką</strong> (#272–#273) oraz sześciotygodniową libertację budowlaną dla nowego osadnika <strong>Sebastiana Piurkowskiego</strong> (#273).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XLIV: Obdukcje cechowe szewców i sprawa poddanych ze wsi Stróża (skany 274–275)</h2>
          <div class="chapter-content">
            <p>Końcowe karty Partii 11 (<code>fol. 132v–133r</code>, 6–27 VIII <strong>1759 r.</strong>) przynoszą wzajemne obdukcje pierwszego cechmistrza kunsztu szewskiego <strong>Kazimierza Młynarskiego</strong> oraz majstra <strong>Szymona Nowackiego</strong> na tle kłótni o kozy i sądowego <strong>Jana Okonia</strong> (#274–#275), a także początek przesłuchań w sprawie poddanego <strong>Matyasza Ptaszczyka</strong> ze wsi <em>Stróża</em> przeciw mieszczaninowi kraśnickiemu <strong>Pawłowi Strudze</strong> o bójkę w gospodzie, z zeznaniem świadka <strong>Matyasza Pirika</strong> (#275).</p>
          </div>
        </article>'''"""

old_chapters_end = "        </article>'''\n\nanalytics_html"
assert old_chapters_end in src, "Nie znaleziono końca rozdziałów syntezy"
src = src.replace(old_chapters_end, new_chapters + "\n\nanalytics_html", 1)

new_cards = """        </article>
        <article class="analytic-card">
          <h2 class="card-title">🧪 41. Sprawa próby otrucia żony burmistrza i dział sióstr Bartoszek (#253–#260)</h2>
          <div class="card-content">
            <p>Oskarżenie <strong>Agnieszki Posuniakówny</strong> o wsypanie trucizny do potrawy żony burmistrza <strong>Łukasza Krzeszowskiego</strong> (#258–#260) oraz komplanacja czterech sióstr z domu <strong>Bartoszek</strong> (wraz z dubletem <code>fol. 122v</code> na #253–#254) ukazują życie codzienne i konflikty sąsiedzkie Kraśnika.</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🏰 42. Pozew Sądu Zamku Zamojskiego dla kahałów i browar za 600 złp (#265–#267)</h2>
          <div class="card-content">
            <p>Intromisja <strong>Szamela Haymowicza</strong> na browar za <code>600 złp</code> (#265–#266) sąsiaduje z łacińskim pozwem Ordynacji Zamojskiej (<strong>Jan Jakub Zamoyski</strong>, <strong>Aleksander Trembiński</strong>) dla bractw żydowskich w Kraśniku i Turobinie (#266–#267).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🎵 43. Organista Dominik Frankiewicz i libertacja Sebastiana Piurkowskiego (#268, #273)</h2>
          <div class="card-content">
            <p>Zeznanie w sprawie <strong>Morela</strong> z <strong>Tokarzem</strong> potwierdza funkcję <strong>Dominika Frankiewicza</strong> jako organisty kraśnickiego (<code>Organarius Crasn.</code>, #268), zaś <strong>Sebastian Piurkowski</strong> uzyskał 6-niedzielną ulgę budowlaną (#273).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🌾 44. Wzajemne obdukcje szewców i poddani ze wsi Stróża (#274–#275)</h2>
          <div class="card-content">
            <p>Wzajemne obdukcje <strong>Kazimierza Młynarskiego</strong> i <strong>Szymona Nowackiego</strong> (#274–#275) oraz sprawa <strong>Matyasza Ptaszczyka</strong> ze <em>Stróży</em> przeciw <strong>Pawłowi Strudze</strong> (#275) zamykają 11. transzę akt z lata 1759 r.</p>
          </div>
        </article>'''"""

old_cards_end = "        </article>'''\nmain_data_json"
assert old_cards_end in src, "Nie znaleziono końca kart analitycznych"
src = src.replace(old_cards_end, new_cards + "\nmain_data_json", 1)

with open("generate_j24_html_part11_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Utworzono generate_j24_html_part11_authentic.py")
