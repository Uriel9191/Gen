with open("generate_j24_html_part11_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

replacements = [
    ("main_data_j24_part11.json", "main_data_j24_part12.json"),
    ("gen_data_j24_part11.json", "gen_data_j24_part12.json"),
    ("Partie 1–11 (skany 1–275 z 339)", "Partie 1–12 (skany 1–300 z 339)"),
    ("Partie 1–11: skany 1–275 z 339 (fol. 1r–133r + metryki) • AP Lublin", "Partie 1–12: skany 1–300 z 339 (fol. 1r–145v + metryki) • AP Lublin"),
    ("Rozdziały I–XLIV", "Rozdziały I–XLVIII"),
    ("Karty 1–44", "Karty 1–48"),
    ("44 kart analitycznych • 44 rozdziałów syntezy", "48 kart analitycznych • 48 rozdziałów syntezy"),
    ("44 kart analitycznych • 44 rozdziały syntezy", "48 kart analitycznych • 48 rozdziałów syntezy"),
    ("44 kart analitycznych • 44 rozdziałów syntezy", "48 kart analitycznych • 48 rozdziałów syntezy"),
]

for old, new in replacements:
    if old in src:
        src = src.replace(old, new)

assert "main_data_j24_part12.json" in src
assert "gen_data_j24_part12.json" in src
assert "Rozdziały I–XLVIII" in src
assert "Karty 1–48" in src

new_chapters = """        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XLV: Zakończenie warstwy 1759 r. i otwarcie starszego protokołu z 1749 r. (skany 276–285)</h2>
          <div class="chapter-content">
            <p>Skany #276–#278 (<code>fol. 133v–134v</code>, 27–29 VIII <strong>1759 r.</strong>) zamykają letnią sesję 1759 r. wyrokiem w sprawie poddanego ze <em>Stróży</em> <strong>Matyasza Ptaszczyka</strong> przeciw <strong>Pawłowi Strudze</strong> (#276–#277) oraz wyrokiem <strong>Antoniego Suliczyńskiego</strong> przeciw <strong>Stanisławowi Posuniakowi</strong> o pożyczoną poduszkę (#277–#278). Od karty <code>fol. 135r</code> (#279) rozpoczyna się wszyta w księgę starsza warstwa protokołów z <strong>1749 r.</strong>, obejmująca proces <strong>Michała Posuniaka</strong> z <strong>Łukaszem Krzeszowskim</strong> o chałupę z 1745 r. (#279, #281–#283), rozliczenie pasieczne <strong>Mikołaja Nowaczka</strong> (#280), zatarg <strong>Marcina Morela</strong> z żołnierzem garnizonu <strong>Janem Politańskim</strong> o podarty kołman (#284–#285) oraz manifestację szlachcica <strong>Stanisława Zaruskiego</strong> przeciw złotnikowi <strong>Herszkowi Abraamowiczowi</strong> o sygnet i wyrwaną szablę (#285–#286).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XLVI: Kramarze na rynku (zarzut bękarctwa), kradzież owsa i posag z Pasieki (skany 286–292)</h2>
          <div class="chapter-content">
            <p>Na kartach <code>fol. 138v–141v</code> (z lipca–sierpnia i stycznia–lutego <strong>1749 r.</strong>) odnotowano dalsze spory <strong>Posuniaka</strong> z <strong>Krzeszowskim</strong> z wzmianką o odpuście św. Otylii w Urzędowie (#286–#288), proces kramarzy <strong>Mateusza Szudłta</strong> i <strong>Michała Nowickiego</strong> o miejsce na rynku i obowiązek okazania metryki chrztu dla odparcia zarzutu bękarctwa (#288–#289), sprawę handlu wieprzami dla kuchni <strong>Wybranowskiego</strong> (#290), rewizję skradzionego owsa burmistrza <strong>Szymona Szankiewicza</strong> u <strong>Jana Fisiera</strong> z karą grzywien na rzecz kaplicy Różańcowej (#291–#292) oraz zapis posagu chłopskiego córki <strong>Kazimierza Bakałarczyka</strong> ze wsi <em>Pasieka</em> (#292).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XLVII: Wszyty rejestr przyjęć do prawa miejskiego (1761–1766) i browar Taśmienickiego (skany 293–297)</h2>
          <div class="chapter-content">
            <p>Między kartami z 1749 r. zachowała się wszyta węższa karta (<code>fol. 142r–142v</code>, #293–#294) z bezcennym wykazem <strong>39 mieszczan</strong> składających przysięgę na prawo miejskie w Kraśniku w latach <strong>1761–1766</strong>. Kolejne karty z lutego i marca <strong>1749 r.</strong> (<code>fol. 143r–144r</code>, #295–#297) zawierają ugodę o złamaną nogę kobyły, protest wicecechmistrza <strong>Antoniego Lewińskiego</strong>, skargę <strong>Dawida Pekowicza</strong> przeciw <strong>Moszkowi Abraamowiczowi</strong> o zepsucie waru miodu w browarze <strong>Jakuba Taśmienickiego</strong> (#295–#296), libertację budowlaną <strong>Macieja Żądała</strong> (#296) oraz dekret w sprawie zastawionego pasa spalonego podczas dawniejszego pożaru Kraśnika (#297).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XLVIII: Przysięga w synagodze, pomówienie na elekcji i śledztwo o podpalenie (skany 298–300)</h2>
          <div class="chapter-content">
            <p>Ostatnia sekwencja Partii 12 (<code>fol. 144v–145v</code>, marzec <strong>1749 r.</strong>) dokumentuje nakaz przysięgi <strong>Wigdora Leybowicza</strong> w starożytnej synagodze kraśnickiej (#298), skrypt <strong>Macieja i Marianny Łysaków</strong> na <code>29 zł</code> zgodnie z rozkazem Trybunału Zamojskiego (#298), surowy wyrok na <strong>Pawła Biegaya</strong> (<code>8 grzywien</code> aktorom, <code>4 grzywny</code> sądowi, tydzień więzienia) za publiczne pomówienie burmistrza <strong>Grzegorza Pilaszkiewicza</strong> i <strong>Antoniego Tokarza</strong> podczas elekcji (#299–#300) oraz zeznania parobka <strong>Jana Klimka</strong> i <strong>Jakuba Maziarczyka</strong> w śledztwie dotyczącym podpalenia zabudowań <strong>Jana Ćwieka</strong> (#299–#300).</p>
          </div>
        </article>'''"""

old_chapters_end = "        </article>'''\n\nanalytics_html"
assert old_chapters_end in src, "Nie znaleziono końca rozdziałów syntezy"
src = src.replace(old_chapters_end, new_chapters + "\n\nanalytics_html", 1)

new_cards = """        </article>
        <article class="analytic-card">
          <h2 class="card-title">🕰️ 45. Warstwa z 1749 r.: żołnierz Politański i złotnik Herszek (#279–#286)</h2>
          <div class="card-content">
            <p>Od <code>fol. 135r</code> (#279) księga przechodzi do protokołów z <strong>1749 r.</strong>, przynosząc barwny zatarg mieszczanina <strong>Marcina Morela</strong> z żołnierzem <strong>Janem Politańskim</strong> (#284–#285) oraz spór <strong>Stanisława Zaruskiego</strong> ze złotnikiem <strong>Herszkiem Abraamowiczem</strong> o sygnet (#285–#286).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">📜 46. Zarzut bękarctwa u kramarzy i posag chłopski z Pasieki (#288–#292)</h2>
          <div class="card-content">
            <p>Spór kramarzy <strong>Mateusza Szudłta</strong> i <strong>Michała Nowickiego</strong> wprowadza nakaz okazania metryki chrztu (#289), zaś zapis z <em>Pasieki</em> dokładnie wylicza posag córki <strong>Kazimierza Bakałarczyka</strong> (#292).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🪪 47. Wszyty spis 39 nowych mieszczan Kraśnika z lat 1761–1766 (#293–#294)</h2>
          <div class="card-content">
            <p>Wszyta karta <code>fol. 142r–142v</code> utrwaliła imienny rejestr <strong>39 mieszczan</strong> składających przysięgę na prawo miejskie w latach <strong>1761–1766</strong>, bezcenny dla rekonstrukcji demografii Kraśnika.</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🔥 48. Przysięga w synagodze i śledztwo o podpalenie u Jana Ćwieka (#298–#300)</h2>
          <div class="card-content">
            <p>Wyrok w sprawie <strong>Wigdora Leybowicza</strong> odsyła przysięgę do synagogi kraśnickiej (#298), a zeznania parobka <strong>Jana Klimka</strong> i <strong>Jakuba Maziarczyka</strong> rekonstruują wybuch pożaru w zabudowaniach <strong>Jana Ćwieka</strong> (#299–#300).</p>
          </div>
        </article>'''"""

old_cards_end = "        </article>'''\nmain_data_json"
assert old_cards_end in src, "Nie znaleziono końca kart analitycznych"
src = src.replace(old_cards_end, new_cards + "\nmain_data_json", 1)

with open("generate_j24_html_part12_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Utworzono generate_j24_html_part12_authentic.py")
