# -*- coding: utf-8 -*-
with open("generate_j21_html_part7_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

src = src.replace("main_data_j21_part7.json", "main_data_j21_part8.json")
src = src.replace("gen_data_j21_part7.json", "gen_data_j21_part8.json")
src = src.replace("Partie 1–7 (skany 1–175 z 606)", "Partie 1–8 (skany 1–200 z 606)")
src = src.replace("Partie 1–7: skany 1–175 z 606 (fol. 1r–86v) • AP Lublin", "Partie 1–8: skany 1–200 z 606 (fol. 1r–98v) • AP Lublin")

new_chapters = """        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXIX: Przyjęcia do Prawa Miejskiego 1679 r. i Fałszywy Korzec na Targu (skany 176–181)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 87r–89v</code> kontynuują księgę elekcyjną i radziecką z <strong>1679 r.</strong>, otwierając się rotami przysiąg <strong>Starszych Cechów</strong> oraz <strong>Sług Miejskich</strong>, a następnie przyjęciem do prawa miejskiego (<em>Ius Civile</em>) pięciu nowych mieszczan: <strong>Stanisława Sobieckiego</strong>, <strong>Wojciecha Kostki</strong>, <strong>Szczepana Cwieki</strong>, <strong>Stanisława Kwiatkowskiego</strong> (<code>#176</code>) oraz <strong>Macieja Mikowskiego</strong> (<code>#177</code>). Ten ostatni jako instygator urzędowy wytoczył proces <strong>Maciejowi Skrzypkowi</strong> i jego żonie o posługiwanie się na targu <strong>fałszywym korcem</strong> oraz rzucenie się z kamieniem na sługę miejskiego — sąd skazał ich na tydzień więzienia, <code>12 grzywien</code> kary i <code>12 gr</code> dla sług miejskich (<code>#180</code>). Obok spraw o pobicie Żyda <strong>Abrama Gąsiorka</strong> (<code>#177–#178</code>) zapisano też wyrok i kontrakt sprzedaży ogródka między <strong>Grzegorzem Wolakiem</strong> a <strong>Walentym Świechowiczem</strong> za <code>20 złp</code> (<code>#178–#181</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXX: Napad z Obuchem na Burmistrza J. Chrzelewskiego i Oblata Dekretu S. Koniecpolskiego (skany 182–190)</h2>
          <div class="chapter-content">
            <p>Wiosna i lato 1679 r. (<code>fol. 90r–93v</code>) przyniosły intensywne spory kredytowo-handlowe mieszczan z Żydami kraśnickimi (<strong>Smul</strong>, <strong>Moszko Koplikowic</strong>, <strong>Ancel</strong>, <strong>Marek Ularowski</strong>, <strong>Feliks</strong>, <code>#182–#186, #188–#190</code>, przy czym skan <code>#189</code> stanowi dublet mikrofilmu skanu <code>#188</code>), jak również wyrok w sporze o konie z <strong>Bartłomiejem Hubką</strong> z <strong>Modliborzyc</strong> (<code>#185</code>). Szczególny wydźwięk ustrojowy ma protestacja burmistrza/ławnika <strong>Jana Chrzelewskiego</strong> przeciw <strong>Józefowi Curelikowi</strong> o znieważenie jego urzędu i napad z obuchem w domu Żyda <strong>Mośka Koplowica</strong> (<code>#184</code>). Ponadto rajcy <strong>Grzegorz Fox</strong> i <strong>Michał Dubielowic</strong> dokonali oblaty dekretu komisarskiego <strong>Stanisława Koniecpolskiego</strong> starosty dolińskiego z 1672 r. (<code>#187</code>), a ks. <strong>Augustyn Pomoracki</strong> egzekwował od rajcy Foxa wykonanie dekretu Trybunału Zamojskiego (<code>#186, #188</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXXI: Szabrownictwo Podczas Trwogi Tatarskiej i Bójka M. Sopelki (skany 191–195)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 94r–96r</code> dokumentują dramatyczne zeznania o rabunku mienia podczas <strong>trwogi tatarskiej</strong> (<em>pod czas trwogi przyszłey od Tatarow</em>), kiedy mieszkańcy uciekali z miasta. Żyd <strong>Moszko Koplik</strong> oskarżył <strong>Sobotkę alias Rożniatowskiego</strong>, <strong>Macieja Szypskę [Szyszkę?]</strong>, <strong>Partykę</strong>, <strong>Macala</strong> i <strong>Grzegorza Wolaka</strong> o rozgrabienie jego domu z garców gorzałczanych, naczyń, żyta i kół od wozu (<code>#191–#194</code>), co potwierdzili świadkowie <strong>Jakub Wolski</strong> i <strong>Wojciech Butka</strong>. Na skanie <code>#191</code> zeznano również o bójce <strong>Marcina Sopelki</strong> z młynarzem w domu żydowskim, a na <code>#195</code> rozpoczęto procesy z <strong>1674 r.</strong> między <strong>Pawłem Różyńskim</strong> a <strong>Grzegorzem Stryjowskim</strong>.</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXXII: Proces o 45 Snopów Żyta (A. Panek vs T. Jaszek) i Chłosta 30 Plag (skany 196–200)</h2>
          <div class="chapter-content">
            <p>Ostatnia grupa skanów Partii 8 (<code>fol. 96v–98v</code>) przynosi głównie akta z listopada <strong>1678 r.</strong>, zdominowane przez wieloetapowy proces sąsiedzki <strong>Andrzeja Panka</strong> (oraz <strong>Macieja Skrzypka</strong>) przeciw <strong>Tomaszowi Jaszkowi</strong> o wywiezienie z pola <code>45</code> snopów żyta i owsa (<code>#196–#200</code>). Świadkowie <strong>Maciej Słabek</strong> i parobek <strong>Tomasz Dębski</strong> obciążali Jaszka, natomiast parobek <strong>Grzegorz Kłopotek</strong> i <strong>Wawrzyniec Dudek</strong> zeznawali, że wozili nocą wyłącznie własne zboże. Na skanie <code>#199</code> zachował się również wyrok skazujący na <code>30 plag</code> za kradzież sukni z komory oraz spór <strong>Wojciecha Wardęgi</strong> z <strong>Marcinem Stadnickim</strong>, <strong>Wawrzyńcem Kieleńskim</strong> i <strong>Bartłomiejem Rodzonkiem</strong> o szkodę w owsie.</p>
          </div>
        </article>'''"""

assert "        </article>'''\n\nanalytics_html" in src, "Nie znaleziono kotwicy monografii!"
src = src.replace("        </article>'''\n\nanalytics_html", new_chapters + "\n\nanalytics_html", 1)

new_cards = """        </article>

        <article class="analytic-card">
          <h2 class="card-title">⚖️ 29. Kontrola Rynku i Miara Miejska: Fałszywy Korzec na Targu (skan #180)</h2>
          <div class="card-content">
            <p>Wyrok skazujący <strong>Macieja Skrzypka</strong> i jego żonę na tydzień więzienia, <code>12 grzywien</code> kary i <code>12 gr</code> dla sług miejskich za posługiwanie się <em>fałszywym korcem</em> na targu oraz opór z kamieniem w ręku ukazuje rygorystyczną ochronę rzetelności miar i wag oraz autorytetu sług miejskich w Kraśniku w 1679 r.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🛡️ 30. Przyjęcia do Prawa Miejskiego (Ius Civile) i Roty Przysiąg Cechowych (skany #176–#177)</h2>
          <div class="card-content">
            <p>Wpisy z wiosny 1679 r. zachowały kompletną rotę przysięgi <strong>Starszych Cechów</strong> (zakaz partactwa i zmów cenowych), rotę <strong>Sług Miejskich</strong> oraz imienne zaprzysiężenia pięciu nowych obywateli (<strong>S. Sobiecki</strong>, <strong>W. Kostka</strong>, <strong>Sz. Cwieka</strong>, <strong>S. Kwiatkowski</strong>, <strong>M. Mikowski</strong>).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🐎 31. Szabrownictwo Podczas Trwogi Tatarskiej i Oblata Trybunalska (skany #187, #191–#194)</h2>
          <div class="card-content">
            <p>Zeznania <strong>Jakuba Wolskiego</strong> i <strong>Wojciecha Butki</strong> w procesie Żyda <strong>Mośka Koplika</strong> odtwarzają realia panicznej ucieczki przed najazdem tatarskim i rabunku pozostawionego mienia (garców gorzałczanych, żyta i kół). Z kolei skan <code>#187</code> dokumentuje wpisanie do ksiąg miejskich oblaty dekretu komisarskiego <strong>Stanisława Koniecpolskiego</strong>.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🌾 32. Spory Polowe o 45 Snopów Żyta i Chłosta 30 Plag (skany #196–#200)</h2>
          <div class="card-content">
            <p>Proces <strong>Andrzeja Panka</strong> z <strong>Tomaszem Jaszkiem</strong> z listopada 1678 r. ilustruje rolę parobków jako kluczowych świadków w sporach o nocne zbiory z sąsiednich zagonów (<code>45 snopów żyta</code> i owsa), natomiast na <code>#199</code> odnotowano wymierzenie kary <code>30 plag</code> za kradzież sukni mimo zaprzeczania obwinionego.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">📌 Aneks Badawczy Partii 8 (skany #176–#200, fol. 87r–98v)</h2>
          <div class="card-content">
            <p><strong>Zakres:</strong> <code>25</code> skanów (łącznie <code>200 / 606</code> skanów jednostki, w tym dublet mikrofilmu na skanie <code>#189</code> = <code>fol. 93r bis</code>), <code>679</code> unikalnych profili genealogicznych (<code>1420</code> wzmianek), <code>0</code> duplikatów tożsamości, <code>100%</code> synchronizacji wariantów onomastycznych. Wyróżniono warianty paleograficzne (m.in. <em>Cwieka [Ćwieka?]</em>, <em>Mikowski [Mikorski?]</em>, <em>Lorkowic [Borkowic?]</em>, <em>Waliszczyńska [Waliszewska?]</em>, <em>Pabianowska [Babiarzowa?]</em>, <em>Hubka [Subka?]</em>, <em>Szypska [Szyszka?]</em>, <em>Słabek [Stabek?]</em>).</p>
          </div>
        </article>'''"""

assert "        </article>'''\nmain_data_json" in src, "Nie znaleziono kotwicy kart analitycznych!"
src = src.replace("        </article>'''\nmain_data_json", new_cards + "\nmain_data_json", 1)

with open("generate_j21_html_part8_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Zapisano generate_j21_html_part8_authentic.py")
