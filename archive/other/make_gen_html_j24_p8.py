with open("generate_j24_html_part7_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

replacements = [
    ("main_data_j24_part7.json", "main_data_j24_part8.json"),
    ("gen_data_j24_part7.json", "gen_data_j24_part8.json"),
    ("Partie 1–7 (skany 1–175 z 339)", "Partie 1–8 (skany 1–200 z 339)"),
    ("Partie 1–7: skany 1–175 z 339 (fol. 1r–85r + metryki) • AP Lublin", "Partie 1–8: skany 1–200 z 339 (fol. 1r–96v + metryki) • AP Lublin"),
    ("Rozdziały I–XXVIII", "Rozdziały I–XXXII"),
    ("Karty 1–28", "Karty 1–32"),
    ("28 kart analitycznych • 28 rozdziałów syntezy", "32 karty analityczne • 32 rozdziały syntezy"),
]

for old, new in replacements:
    assert old in src, f"Nie znaleziono ciągu: {old}"
    src = src.replace(old, new)

new_chapters = """        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXIX: Kłótnia ławników w gospodzie, Pisarz Krasnostawski i ugody wadium (skany 176–183)</h2>
          <div class="chapter-content">
            <p>Otwarcie Partii 8 (<code>fol. 85v–88v</code>, #176–#183) ukazuje konflikt wewnątrz ławy miejskiej z <strong>22 XI 1758 r.</strong>: zeznania rajcy <strong>Łukasza Krzeszowskiego</strong> i ławnika <strong>Jana Szubartowskiego</strong> opisują uderzenie ławnika <strong>Adama Zadeta</strong> przez ławnika <strong>Marcina Morela</strong> podczas poczęstunku miodem i gorzałką (#176). W aktach z lutego i maja <strong>1759 r.</strong> zapisano wyroki przeciw <strong>Mikołajowi Nowakowi</strong> i <strong>Łukaszowi Pełce</strong> (#177), zwrot kapusty i skrzyni po <strong>Sobeckiej</strong> (#178), obdukcję pobicia szablą przez szlachetnie urodzonego <strong>Pisarza Krasnostawskiego</strong> (dublet mikrofilmowy karty <code>fol. 87r</code> na #179–#180) oraz dwie ugody z wadium <code>14 grzywien</code> (#182–#183).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXX: Intromisje Nowackiego i spór o niwkę Koszykowską za 50 złp (skany 184–190)</h2>
          <div class="chapter-content">
            <p>Skany #184–#190 (<code>fol. 89r–91v</code>, maj <strong>1759 r.</strong>) dokumentują zakupy nieruchomości nad stawiskiem przez <strong>Szymona Nowackiego</strong> (ogródek od <strong>Antoniego Suliczyńskiego</strong> za <code>30 złp</code> i plac od wdowy <strong>Wawrzyńcowej Posuniakowej</strong> za <code>20 złp</code>, #184–#186), manifestację cechmistrza <strong>Kazimierza Młynarskiego</strong> i towarzysza <strong>Jakuba Pawłowskiego</strong> przeciw <strong>Piotrowej Potokowiczowej</strong> (#185) oraz głośny spór między ławnikiem <strong>Antonim Suliczyńskim</strong> a dawnym rajcą <strong>Wojciechem Potokowiczem</strong> o sprzedaż niwki <em>Koszykowskiej</em> za <code>50 złp</code> (wraz z dubletem mikrofilmowym karty <code>fol. 91r</code> na #188–#189 i finałową intromisją z 25 V 1759 r., #190).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXXI: Wielki kredyt Irzaka Wydorowicza (1500 złp) i list gończy Kasztelana Kryńskiego (skany 191–195)</h2>
          <div class="chapter-content">
            <p>Na kartach <code>fol. 92r–94r</code> (#191–#195) zachowało się świadectwo z <strong>6 maja 1754 r.</strong> potwierdzające spłatę przez starozakonnego obywatela kraśnickiego <strong>Irzaka Wydorowicza</strong> ogromnego kredytu <code>1500 złp</code> wobec <strong>Imci Pana Grabkowskiego</strong> z kwitem od <strong>Boguckiego</strong> i autografem pisarza <strong>Michała Ignacego Krzywickiego</strong> (#191–#192). Kolejne wpisy z maja <strong>1759 r.</strong> obejmują skargę mieszczanina urzędowskiego <strong>Pawła Gatkowskiego</strong> na <strong>Kazimierza Ćwieka</strong> (#193), spór targowy o konie z jarmarku (#194–#195) oraz rekwizycję (list gończy) Kasztelana <strong>Kryńskiego</strong> za zbiegłymi poddanymi z Trzydnika — <strong>Łabikiem Aronowiczem</strong>, <strong>Janem Ogrodniczkiem</strong> i <strong>Józefem Kuchtakiem</strong> (#195).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXXII: Libertacja Grzegorza Wolaka, sprawa Heleny po Herszku i bracia Pilaszkiewiczowie (skany 196–200)</h2>
          <div class="chapter-content">
            <p>Ostatnia sekwencja Partii 8 (#196–#200, <code>fol. 94v–96v</code>, 21–23 V <strong>1759 r.</strong>) zawiera manifestację starozakonnej wdowy <strong>Heleny po Herszku</strong> przeciw <strong>Piotrowej Potokowiczowej</strong> o pobicie (#197), roczną libertację podatkową udzieloną <strong>Grzegorzowi Wolakowi</strong> od ciężarów miejskich i dworskich (z zachowaniem podatków skarbowych, #197), wyrok grzywien i wieży przeciw <strong>Kazimierzowi Ćwiekowi</strong> w sprawie o szkapę (#198–#199), ostrą manifestację <strong>Stanisława Pilaszkiewicza</strong> przeciw bratu <strong>Wawrzyńcowi</strong> o <code>20 złp</code> schedy ojcowskiej (#199–#200) oraz plenipotencję <strong>Pawła Gatkowskiego</strong> dla <strong>Jana Piestawskiego</strong> (#200).</p>
          </div>
        </article>'''"""

old_chapters_end = "        </article>'''\n\nanalytics_html"
assert old_chapters_end in src, "Nie znaleziono końca rozdziałów syntezy"
src = src.replace(old_chapters_end, new_chapters + "\n\nanalytics_html", 1)

new_cards = """        </article>
        <article class="analytic-card">
          <h2 class="card-title">⚔️ 29. Szabla Pisarza Krasnostawskiego i dublety mikrofilmowe (#179–#180, #188–#189)</h2>
          <div class="card-content">
            <p>Obdukcja pobicia szablą przez szlachcica <strong>Pisarza Krasnostawskiego</strong> (#179–#180) oraz spór <strong>Suliczyńskiego</strong> z <strong>Potokowiczem</strong> o niwkę <em>Koszykowską</em> (#188–#189) ujawniły dwa kolejne dublety mikrofilmowe: <code>fol. 87r</code> i <code>fol. 91r</code>.</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🏡 30. Topografia stawiska i ugody cechowe pod wadium 14 grzywien (#183–#186)</h2>
          <div class="card-content">
            <p>Dwie ugody z 16 II 1759 r. (#183) zabezpieczono wadium <code>14 grzywien</code>, zaś intromisje <strong>Szymona Nowackiego</strong> (#184–#186) precyzyjnie lokalizują grunty nad rzeczką i stawiskiem w Kraśniku.</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">💰 31. Kredyt 1500 złp Irzaka Wydorowicza i list gończy Kasztelana Kryńskiego (#191–#195)</h2>
          <div class="card-content">
            <p>Karta z 1754 r. (#191–#192) dokumentuje rozliczenie kredytu <code>1500 złp</code> starozakonnego <strong>Irzaka Wydorowicza</strong> u <strong>Grabkowskiego</strong>, zaś rekwizycja z 1759 r. (#195) podaje dokładny rysopis ubioru trzech zbiegłych poddanych z Trzydnika.</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🛡️ 32. Roczna libertacja podatkowa Grzegorza Wolaka i kontakty z Urzędowem (#197–#200)</h2>
          <div class="card-content">
            <p>Uwolnienie <strong>Grzegorza Wolaka</strong> na rok od ciężarów miejskich i dworskich (#197) oraz spory <strong>Pawła Gatkowskiego</strong> z Urzędowa z <strong>Kazimierzem Ćwiekiem</strong> (#193, #196–#200) ukazują powiązania gospodarcze Kraśnika i Urzędowa.</p>
          </div>
        </article>'''"""

old_cards_end = "        </article>'''\nmain_data_json"
assert old_cards_end in src, "Nie znaleziono końca kart analitycznych"
src = src.replace(old_cards_end, new_cards + "\nmain_data_json", 1)

with open("generate_j24_html_part8_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Utworzono generate_j24_html_part8_authentic.py")
