# -*- coding: utf-8 -*-
with open("generate_j21_html_part11_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

src = src.replace("main_data_j21_part11.json", "main_data_j21_part12.json")
src = src.replace("gen_data_j21_part11.json", "gen_data_j21_part12.json")
src = src.replace("Partie 1–11 (skany 1–275 z 606)", "Partie 1–12 (skany 1–300 z 606)")
src = src.replace("Partie 1–11: skany 1–275 z 606 (fol. 1r–137r) • AP Lublin", "Partie 1–12: skany 1–300 z 606 (fol. 1r–150r) • AP Lublin")

new_chapters = """        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XLV: Finał Procesu Pożarowego (Winiarka Urszula, Starszy Żydowski Wigdor) i Pobicia na Ulicy Żydowskiej (skany 276–285)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 137v–142r</code> zamykają głośny proces Żyda <strong>Szmula</strong> przeciwko <strong>Wojciechowi Karaskiemu</strong> i jego żonie o 4 poduszki (<code>20 złp</code>) zaginione podczas wielkiego pożaru Kraśnika: po zeznaniu starszego żydowskiego <strong>Wigdora</strong> (o ratowaniu skór wołowych przez Karaskową, <code>#277</code>) winiarka <strong>Urszula</strong> dobrowolnie przyznała przed sądem, że to ona sama zabrała poduszki, co skutkowało pełnym uniewinnieniem Karaskiego (<code>#278–#279</code>). Następnie na <code>#285</code> świadkowie <strong>Maciej Mikołajowski</strong> i <strong>Benedykt</strong> ujawnili, że Szmul próbował przekupić ich po <code>2 złp</code> za fałszywe zeznania. Obok tego zapisano obdukcję ran <strong>Szymona Piotrowskiego</strong> pobitego w polu przez ojczyma <strong>Jakuba Plewnika</strong> (<code>#279–#280</code>) oraz czterech świadków (<strong>W. Konopacki</strong>, <strong>A. Gąskowa</strong>, Żydzi <strong>Feliks</strong> i <strong>Abel</strong>) w sprawie pobicia <strong>Jana Grudniowica</strong> przez braci <strong>Wojciecha i Jana Żydków</strong> (<code>#280–#282</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XLVI: Napaść w Gospodzie Żydowskiej na A. Lachowskiego i Wyrok 12 Niedziel Wieży (skany 286–292)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 143r–146r</code> (z brakiem klatki <code>fol. 142v</code> w mikrofilmie) przynoszą wielowątkowy proces karny o pobicie <strong>Aleksandra Lachowskiego</strong> podczas tańców w gospodzie żydowskiej (<code>#286–#292</code>). Po obdukcji ciężkich ran przez ławników <strong>Sobestiana Polusiewicza</strong> i <strong>Tomasza Pąskowicza</strong> oraz zeznaniach świadków (<strong>Maciej Polusiewicz</strong>, <strong>Stanisław</strong>, <strong>Tomasz Winiarz</strong>, <strong>Krystyna Ćwikłowa</strong>), sąd wójtowski pod przewodem <strong>Pawła Różyńskiego</strong> i syna <strong>Jakuba</strong> skazał <strong>Wojciecha Kominka</strong>, <strong>Szymona Soleckiego</strong> i <strong>Pawła Dymowskiego</strong> na <code>12 niedziel</code> więzienia w wieży pańskiej, podwójne nawiązki <code>30 grzywien</code> dla poszkodowanego oraz <code>20 grzywien</code> dla sądu (<code>#292</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XLVII: Obrót Placami w Rynku (W. Dzierżanowski, J. Barankowic, Żyd Herszko) i Plenipotencja Kanoników (skany 293–297)</h2>
          <div class="chapter-content">
            <p>Na kartach <code>fol. 146v–148v</code> (w tym na wklejonej mniejszej karcie <code>fol. 147r–147v</code> na <code>#294–#295</code>) zapisano dwie transakcje nieruchomościami w samym sercu miasta: <strong>Wojciech Dzierżanowski</strong> z żoną <strong>Ewą</strong> sprzedali plac w rynku (między wójtem <strong>Walentym Janaszkowicem</strong> a <strong>Michałem Dubielowicem</strong>) sławetnemu <strong>Janowi Barankowicowi</strong> i żonie <strong>Annie</strong> za <code>150 złp</code> (<code>90 złp</code> gotówką, <code>60 złp</code> na termin, z dożywotnim mieszkaniem do św. Marcina, <code>#294, #296–#297</code>), a także pokwitowali Żyda <strong>Herszka Moskowica</strong> ze <code>160 złp</code> (<code>#296</code>). Ponadto na <code>#295</code> prepozyt kanoników regularnych <strong>ks. Piotr Wereszczyński</strong> ustanowił <strong>Stanisława Drąga</strong> swoim pełnomocnikiem w sądach ziemskim i grodzkim lubelskim.</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XLVIII: Bunt w Cechu Kuśnierskim (T. Pąskowicz vs St. Cieszkowic) i Spory Sąsiedzkie (skany 298–300)</h2>
          <div class="chapter-content">
            <p>Ostatnia grupa skanów Partii 12 (<code>fol. 149r–150r</code>) dokumentuje z października <strong>1679 r.</strong> głośny konflikt wewnątrz cechu kuśnierskiego: gdy cechmistrz i ławnik <strong>Tomasz Pąskowicz</strong> z braćmi cechowymi prowadził nieposłusznego kuśnierza <strong>Stanisława Cieszkowica</strong> do więzienia, ten wyrwał się i pobił cechmistrza w twarz (zeznania <strong>Jana Sadowskiego</strong>, <strong>Stanisława Soleckiego</strong>, <strong>Szymona Świątka</strong>, <strong>Tomasza Kowalczyka</strong>, <code>#298–#299</code>). Z kolei świadkowie obrony (<strong>Sobestian Studzicki</strong>, <strong>Zuzanna Pankowa</strong> ze Starego Kraśnika i wdowa <strong>Matowikowa</strong>) zeznali, że to cechmistrz bez przyczyny zatrzymał Cieszkowica na ulicy (sprawę odłożono do przyjazdu wójta na <code>#300</code>, obok wyroków w sprawach wdowy <strong>Dronowej</strong> vs <strong>Jakuba Wojtala</strong> ze Zdziechowic oraz <strong>K. Barcheńskiego</strong> vs Żyda <strong>Marka</strong>).</p>
          </div>
        </article>'''"""

assert "        </article>'''\n\nanalytics_html" in src, "Nie znaleziono kotwicy monografii!"
src = src.replace("        </article>'''\n\nanalytics_html", new_chapters + "\n\nanalytics_html", 1)

new_cards = """        </article>

        <article class="analytic-card">
          <h2 class="card-title">⚖️ 45. Oczyszczenie W. Karaskiego i Próba Przekupstwa Świadków przez Żyda Szmula (skany #276–#279, #285)</h2>
          <div class="card-content">
            <p>Proces o 4 poduszki z pożaru Kraśnika ukazał rzetelność sądu wójtowskiego: po zeznaniu starszego żydowskiego <strong>Wigdora</strong> i dobrowolnym przyznaniu się winiarki <strong>Urszuli</strong>, sąd uniewinnił <strong>Wojciecha Karaskiego</strong>, a świadkowie <strong>M. Mikołajowski</strong> i <strong>Benedykt</strong> ujawnili próbę przekupienia ich kwotą <code>2 złp</code> przez Żyda <strong>Szmula</strong>.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🍷 46. Napaść w Gospodzie Żydowskiej i Surowy Wyrok na Tumult (skany #286–#292)</h2>
          <div class="card-content">
            <p>Sprawa o pobicie <strong>Aleksandra Lachowskiego</strong> w gospodzie żydowskiej zakończyła się jednym z najsurowszych wyroków w księdze: <strong>Wojciech Kominek</strong>, <strong>Szymon Solecki</strong> i <strong>Paweł Dymowski</strong> zostali skazani na <code>12 niedziel</code> więzienia w wieży pańskiej, <code>30 grzywien</code> nawiązki oraz <code>20 grzywien</code> winy sądowej.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🏛️ 47. Rynek Kraśnicki i Klasztor Kanoników Regularnych: Sprzedaże Placów i Plenipotencja (skany #294–#297)</h2>
          <div class="card-content">
            <p>Kontrakty <strong>Wojciecha Dzierżanowskiego</strong> z <strong>Janem Barankowicem</strong> (<code>150 złp</code>) oraz Żydem <strong>Herszkiem Moskowicem</strong> (<code>160 złp</code>) precyzyjnie lokują działki w rynku między posesjami wójta <strong>Walentego Janaszkowica</strong> i <strong>Michała Dubielowica</strong>, natomiast prepozyt <strong>ks. Piotr Wereszczyński</strong> ustanowił <strong>Stanisława Drąga</strong> plenipotentem w sądach lubelskich.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🧥 48. Dyscyplina Cechu Kuśnierskiego: Sprawa Cechmistrza T. Pąskowicza vs St. Cieszkowica (skany #293, #298–#300)</h2>
          <div class="card-content">
            <p>Zeznania siedmiu świadków z obu stron odtwarzają uprawnienia policyjno-porządkowe cechmistrza kuśnierskiego <strong>Tomasza Pąskowicza</strong> (aresztowanie nieposłusznego mistrza na ulicy i prowadzenie go do więzienia miejskiego) oraz opór członków cechu.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">📌 Aneks Badawczy Partii 12 (skany #276–#300, fol. 137v–150r)</h2>
          <div class="card-content">
            <p><strong>Zakres:</strong> <code>25</code> skanów (łącznie <code>300 / 606</code> skanów jednostki; w tym wklejona mniejsza karta <code>fol. 147r–147v</code> na <code>#294–#295</code> oraz brak klatki <code>fol. 142v</code> przed <code>#286</code>), <code>912</code> unikalnych profili genealogicznych (<code>1890</code> wzmianek), <code>0</code> duplikatów tożsamości, <code>100%</code> synchronizacji wariantów onomastycznych. Wyróżniono warianty paleograficzne (m.in. <em>Łysak [Łyszczak?]</em>, <em>Grudniowic [Grudzień?]</em>, <em>Gąskowa [Gąsiorkowa?]</em>, <em>Smogorzewski [Smogorzowski?]</em>, <em>Dziewanowski [Dzierżanowski?]</em>, <em>Mikołajowski [Mikołajczyk?]</em>, <em>Lachowski [Lachorowski?]</em>, <em>Pestka [Pąstka?]</em>, <em>Drąg [Drąś?]</em>, <em>Sadowski [Gadowski?]</em>, <em>Dronowa [Bronowa?]</em>).</p>
          </div>
        </article>'''"""

assert "        </article>'''\nmain_data_json" in src, "Nie znaleziono kotwicy kart analitycznych!"
src = src.replace("        </article>'''\nmain_data_json", new_cards + "\nmain_data_json", 1)

with open("generate_j21_html_part12_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Zapisano generate_j21_html_part12_authentic.py")
