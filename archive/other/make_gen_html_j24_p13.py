with open("generate_j24_html_part12_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

replacements = [
    ("main_data_j24_part12.json", "main_data_j24_part13.json"),
    ("gen_data_j24_part12.json", "gen_data_j24_part13.json"),
    ("Partie 1–12 (skany 1–300 z 339)", "Partie 1–13 (skany 1–325 z 339)"),
    ("Partie 1–12: skany 1–300 z 339 (fol. 1r–145v + metryki) • AP Lublin", "Partie 1–13: skany 1–325 z 339 (fol. 1r–158r + metryki) • AP Lublin"),
    ("Rozdziały I–XLVIII", "Rozdziały I–LII"),
    ("Karty 1–48", "Karty 1–52"),
    ("48 kart analitycznych • 48 rozdziałów syntezy", "52 karty analityczne • 52 rozdziały syntezy"),
    ("48 kart analitycznych • 48 rozdziały syntezy", "52 karty analityczne • 52 rozdziały syntezy"),
    ("48 kart analitycznych • 48 rozdziałów syntezy", "52 karty analityczne • 52 rozdziały syntezy"),
]

for old, new in replacements:
    if old in src:
        src = src.replace(old, new)

assert "main_data_j24_part13.json" in src
assert "gen_data_j24_part13.json" in src
assert "Rozdziały I–LII" in src
assert "Karty 1–52" in src

new_chapters = """        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XLIX: Spory o długi sprzed 58 lat, barcie leśne i kompromis synagogi (skany 301–308)</h2>
          <div class="chapter-content">
            <p>Skany #301–#308 (<code>fol. 146r–149v</code>, marzec–kwiecień <strong>1749 r.</strong>) dokumentują spory spadkowe sięgające korzeniami do roku 1727–1729 i końca XVII w.: proces <strong>Reiny Gąsiorczykowej</strong> z Budzynia z zięciem <strong>Wawrzyńcem Jesiem</strong> o kwaterę <em>Pilachowską</em> (#301), zastaw ogródka <em>Rymarzowskiego</em> (#301–#302), dochodzenie przez <strong>Wojciecha Tokarczyka</strong> długu sprzed <code>58 lat</code> na <strong>Bartłomieju Łapce</strong> (#303), wyrok na <strong>Bartłomieja Czoleja</strong> za wycięcie pszczół z barci (#303–#304), wielki kompromis starszych synagogi kraśnickiej (<strong>Icek Oszya</strong>, <strong>Dawid Leyzorowicz</strong>, <strong>Berek Abraamowicz</strong>) z <strong>Ickiem Jarosławskim</strong> pod wadium <code>100 grzywien</code> (#304–#305), sprawę staja <em>Pętlikowskiego</em> na <em>Piaskach</em> (#305) oraz dział <strong>Ewy Tokarzówny</strong> z <strong>Wojciechem Wilczyńskim</strong> (#306–#308).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział L: Uniwersał Trybunału Zamojskiego (1749) oraz proces i wyrok za podpalenie (skany 309–315)</h2>
          <div class="chapter-content">
            <p>Na kartach <code>fol. 150r–153r</code> (maj <strong>1749 r.</strong>) zachowała się kopia bezcennego <strong>Uniwersału Trybunału Zamojskiego</strong> z 7 V 1749 r. (podpisanego przez notariusza <strong>Łukasza Derberdaszowicza</strong>), nakazującego wójtom i burmistrzom 8 miast Ordynacji Zamojskiej zszycie i przywiezienie ksiąg sądowych do Zamościa (#310). Równolegle rozstrzygnięto dramatyczny proces o podpalenie zabudowań <strong>Antoniego Wilczyńskiego</strong> i <strong>Jakuba Maziarczyka</strong>: po czterokrotnym przesłuchaniu parobka <strong>Jana Klimka</strong> sąd uznał <strong>Katarzynę Ćwiekównę</strong> winną podpalenia (wskazując na karę spalenia żywcem), lecz z powodu jej stanu umysłu zasądził od rodziców <strong>Jana i Anny Ćwieków</strong> odszkodowanie <code>150 zł</code> i <code>40 zł</code> (#311–#315). Tę sekwencję zamyka wycena majątku <strong>Wojciecha Jardzyka</strong> (<code>277 zł</code>) i podział spadkowy wdowy <strong>Zofii Jardzykowej</strong> (#315–#316).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LI: Mediacje rodzinne Madeyczyków, fałszywa taksa i młyn Szubartowskiego (skany 316–320)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 153v–155v</code> (koniec maja i początek czerwca <strong>1749 r.</strong>) ukazują sprawę winiarza <strong>Matyasza Brudziaka</strong> o kradzież gorzałki żydówce <strong>Nesze Eliaszowej</strong> (#316), mediację sądową w konflikcie <strong>Mikołaja Nowaczka</strong> z zięciem <strong>Marcinem Madeyczykiem</strong> (#316–#318), ukaranie taksatorów <strong>Łukasza Krzeszowskiego</strong> i <strong>Tomasza Młynarczyka</strong> za niesprawiedliwe zawyżenie szkody w zbożu <strong>Jana Michała Dąbrowskiego</strong> przeciw <strong>Wawrzyńcowi Wróblowi</strong> (#318–#319) oraz dekret nakazujący <strong>Janowi Szubartowskiemu</strong> zwrot 3 ćwierci zboża zaginionego w jego młynie wraz z zakazem samowolnego pytlowania w nocy (#319–#320).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LII: Obrona czci arendarki Wechny i Chai oraz zatrzymany transport do Wrocławia (skany 321–325)</h2>
          <div class="chapter-content">
            <p>Ostatnia sekwencja Partii 13 (<code>fol. 156r–158r</code>, 11–16 VI <strong>1749 r.</strong>) przynosi barwne akta obyczajowe i handlowe kahału kraśnickiego: dochodzenie arendarki wdowy <strong>Wechny Janklowej</strong> i jej siostry <strong>Chai</strong> przeciw <strong>Żydówce Reyzie</strong> o zniesławienie wymyślonym snem przed 18 starszymi synagogi (#321–#323), proces <strong>Piotra Mazurka</strong> z Ziemiańskiej Rzeczycy przeciw <strong>Józefowi Jardzykowi</strong> i zbiegłemu <strong>Janowi Tokarczykowi</strong> (#323–#324), spór <strong>Grzegorza Pilaszkiewicza</strong> z szafarzem <strong>Wojciechem Frankiewiczem</strong> (#324–#325) oraz manifestację <strong>Eliasza Moskowicza</strong> i jego syna <strong>Szmula</strong> przeciw starszemu synagogi <strong>Berkowi Abraamowiczowi</strong> o zatrzymanie pod klątwą furmanów wiozących towary do <strong>Wrocławia</strong> (#325).</p>
          </div>
        </article>'''"""

old_chapters_end = "        </article>'''\n\nanalytics_html"
assert old_chapters_end in src, "Nie znaleziono końca rozdziałów syntezy"
src = src.replace(old_chapters_end, new_chapters + "\n\nanalytics_html", 1)

new_cards = """        </article>
        <article class="analytic-card">
          <h2 class="card-title">📜 49. Uniwersał Trybunału Zamojskiego o oprawie ksiąg 8 miast Ordynacji (#310)</h2>
          <div class="card-content">
            <p>Kopia Uniwersału z <strong>7 V 1749 r.</strong> wzywa magistraty Turobina, Goraja, Janowa, Krzeszowa, Tarnogrodu, Kraśnika, Tomaszowa i Józefowa do zszycia seksternów i przywiezienia ksiąg na Trybunał do Zamościa.</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🔥 50. Proces o podpalenie (1749): niepoczytalność i 190 zł odszkodowania (#312–#315)</h2>
          <div class="card-content">
            <p>Sąd uznał <strong>Katarzynę Ćwiekównę</strong> winną podpalenia (wskazując na karę stosu), lecz z uwagi na stan umysłu uwolnił ją od kary śmierci i obciążył rodziców odszkodowaniem <code>150 zł</code> i <code>40 zł</code>.</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">⚖️ 51. Kara dla taksatorów za zawyżoną wycenę i regulamin młyna (#318–#320)</h2>
          <div class="card-content">
            <p><strong>Łukasz Krzeszowski</strong> i <strong>Tomasz Młynarczyk</strong> zostali ukarani grzywną za zawyżenie szkody u <strong>Dąbrowskiego</strong> (#318–#319), zaś dekret dla <strong>Jana Szubartowskiego</strong> zakazał samowolnego pytlowania (#320).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🚛 52. Handel dalekosiężny Kraśnik–Wrocław i sąd 18 starszych synagogi (#321–#325)</h2>
          <div class="card-content">
            <p>Manifestacja <strong>Wechny i Chai</strong> ukazuje procedurę przed <code>18</code> starszymi synagogi (#322), a skarga <strong>Eliasza Moskowicza</strong> i <strong>Szmula</strong> ujawnia handel towarami z Kraśnika aż do <strong>Wrocławia</strong> (#325).</p>
          </div>
        </article>'''"""

old_cards_end = "        </article>'''\nmain_data_json"
assert old_cards_end in src, "Nie znaleziono końca kart analitycznych"
src = src.replace(old_cards_end, new_cards + "\nmain_data_json", 1)

with open("generate_j24_html_part13_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Utworzono generate_j24_html_part13_authentic.py")
