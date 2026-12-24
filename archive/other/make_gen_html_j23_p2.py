with open('generate_j23_html_part1_authentic.py', 'r', encoding='utf-8') as f:
    src = f.read()

src = src.replace("main_data_j23_part1.json", "main_data_j23_part2.json")
src = src.replace("gen_data_j23_part1.json", "gen_data_j23_part2.json")
src = src.replace("Partia 1 (skany 1–25 z 360)", "Partie 1–2 (skany 1–50 z 360)")
src = src.replace(
    "Partia 1: skany 1–25 z 360 (fol. 1r–11r + metryki) • AP Lublin",
    "Partie 1–2: skany 1–50 z 360 (fol. 1r–23v + metryki) • AP Lublin"
)
src = src.replace("Rozdziały I–IV", "Rozdziały I–VIII")
src = src.replace("Karty 1–4", "Karty 1–8")
src = src.replace("4 karty analityczne • 4 rozdziały syntezy", "8 kart analitycznych • 8 rozdziałów syntezy")

monografia_p2 = """        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział V: Proces Katarzyny Parsiny i Jana Grudniewicza Przeciwko Marcinowi Sitarskiemu (1682, skany 26–33, 40–48)</h2>
          <div class="chapter-content">
            <p>Jednym z najobszerniejszych sporów pierwszej części księgi jest proces wdowy <strong>Katarzyny Parsiny</strong> (reprezentowanej przez prokonsula <strong>Jana Grudniewicza</strong> i opiekuna <strong>Sebastiana Balusiewica</strong>) przeciwko prokonsulowi <strong>Marcinowi Sitarskiemu</strong> o sukcesję po zmarłym <strong>Marcinie Dudzicu [Dudku?]</strong>. Wobec uporczywego niestawiennictwa pozwanego i lekceważenia sądu zapadła surowa kondemnata i banicja (<code>#47</code>, <code>20 złp</code> nawiązki i grzywny pańskie), na którą żona pozwanego <strong>Marianna Sitarska</strong> odpowiedziała kontraprotestacją (<code>#48</code>). Wcześniej, na skanie <code>#26</code>, zapisano również pojedynczy wpis z <strong>1670 r.</strong> (protestacja <strong>Krystyny Ćwikliny</strong> w imieniu zięcia Pawła).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział VI: Medycyna Miejska i Proces o Chorobę Francuską Dziecka Lisów (1682, skany 34–35, 38, 41–43)</h2>
          <div class="chapter-content">
            <p>Unikatowym zabytkiem obyczajowo-medycznym jest wieloetapowy proces między <strong>Sebastianem Maślarczykiem</strong> i jego żoną a <strong>Jakubem Lisem</strong> o pomówienie o zarażenie dziecka chorobą francuską (kiłą). Po przesłuchaniu licznych sąsiadek i mamek (<strong>Marzena Babiarzowa</strong>, <strong>Ewa Szymkowa</strong>, <strong>Ewa Starzyńska alias Szalicha</strong>, <strong>Katarzyna Złotowska</strong>, <code>#38</code>) sąd powołał dwóch biegłych cyrulików kraśnickich: chrześcijanina <strong>Jana Chalińskiego [Chalibskiego?]</strong> oraz Żyda <strong>Mośka Cyrulika</strong> (<code>#41–#42</code>, 24 IV 1682 r.). Obaj eksperci zgodnie zeznali, że choroba u Lisów była wcześniejsza, co przesądziło o dekrecie oczyszczającym Maślarczykową (<code>#43</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział VII: Straż Nocna, Pożary, Szpital Miejski i Bonifratrzy (1682, skany 31–32, 36–37, 48)</h2>
          <div class="chapter-content">
            <p>Protokoły z wiosny <strong>1682 r.</strong> rzucają światło na infrastrukturę i bezpieczeństwo Kraśnika: zeznania w sprawie <strong>Kazimierza Rożyńskiego</strong> i <strong>Pawła Kozonia</strong> dokumentują funkcjonowanie <strong>szpitala kraśnickiego</strong> (<code>#31–#32</code>), proces <strong>Szymona Skury</strong> wymienia folwark <strong>Ojców Bonifratrów</strong> przejęty po rajcy lubelskim <strong>Piotrze Zabielskim</strong> (<code>#36</code>), a śledztwo z udziałem czterech strażników nocnych (<strong>Tomasz Skalski</strong>, <strong>Andrzej Truskawka</strong>, <strong>Andrzej Franowski</strong>, <strong>Mikołaj Kuczmiański</strong>) opisuje gaszenie nocnego pożaru przy domu wójta (<code>#37</code>, <code>#48</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział VIII: Sprawa Opiekuńcza Marianny Homierowiczówny Przeciwko Rajcy Pawłowi Chmarowicowi (1683, skany 49–50)</h2>
          <div class="chapter-content">
            <p>Skany <strong>#49–#50</strong> (<code>fol. 23r–23v</code>) zawierają wyrok Sądu Kompozytorskiego z <strong>1683 r.</strong> w sprawie sierot — <strong>Marianny Homierowiczówny [Kornierowiczówny?]</strong> i jej brata — występujących przy boku opiekuna i pisarza kraśnickiego <strong>Wojciecha Dziwanowskiego</strong> przeciwko rajcy <strong>Pawłowi Chmarowicowi</strong>. Sąd rozliczył wieloletnią opiekę (od 1677 r.), ustalając <code>181 złp</code> percepty i <code>41 złp 22 gr</code> ekspensy, co dało po <code>70 złp</code> czystego działu dla każdego z dzieci oraz <code>80 złp</code> należności od <strong>Żyda Kożuchnika</strong> do równego podziału.</p>
          </div>
        </article>'''"""

analytics_p2 = """        </article>
        <article class="analytic-card">
          <h2 class="card-title">🩺 5. Ekspertyza Dwóch Cyrulików w Procesie o Chorobę Francuską (24 IV 1682, skany #41–#43)</h2>
          <div class="card-content">
            <p>Wspólne, zgodne zeznania biegłych cyrulików — chrześcijanina <strong>Jana Chalińskiego</strong> i Żyda <strong>Mośka Cyrulika</strong> — przed sądem wójtowskim z 24 kwietnia 1682 r. pokazują profesjonalizację miejskiej ekspertyzy medyczno-sądowej i współpracę ponad podziałami wyznaniowymi.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🔥 6. Straż Nocna i Ochrona Przeciwpożarowa Kraśnika (1682, skany #37, #39, #48)</h2>
          <div class="card-content">
            <p>Śledztwo w sprawie nocnego podpalenia/pożaru w zapuście domu wójta kraśnickiego ujawnia imienny skład straży nocnej (<strong>Tomasz Skalski</strong>, <strong>Andrzej Truskawka</strong>) i szybką mobilizację mieszczan z wodą.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🏥 7. Szpital Miejski i Folwark Ojców Bonifratrów (1682, skany #31–#32, #36)</h2>
          <div class="card-content">
            <p>Akta Partii 2 potwierdzają funkcjonowanie w 1682 r. zarówno kraśnickiego szpitala ubogich, jak i folwarku <strong>Ojców Bonifratrów</strong> nabytego od rajcy lubelskiego <strong>Piotra Zabielskiego</strong>.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">⚖️ 8. Ochrona Praw Sierot i Rozliczenie Opieki Rajcy Chmarowica (1683, skany #49–#50)</h2>
          <div class="card-content">
            <p>Dekret Sądu Kompozytorskiego z 1683 r. pokazuje mechanizm kontroli nad opiekunem (rajcą <strong>Pawłem Chmarowicem</strong>) z udziałem pisarza miejskiego <strong>Wojciecha Dziwanowskiego</strong> i podział <code>140 złp</code> + <code>80 złp</code> długu u <strong>Żyda Kożuchnika</strong>.</p>
          </div>
        </article>'''"""

assert "        </article>'''\n\nanalytics_html" in src, "Brak markera monografii!"
src = src.replace("        </article>'''\n\nanalytics_html", monografia_p2 + "\n\nanalytics_html", 1)

assert "        </article>'''\nmain_data_json" in src, "Brak markera analytics!"
src = src.replace("        </article>'''\nmain_data_json", analytics_p2 + "\nmain_data_json", 1)

with open('generate_j23_html_part2_authentic.py', 'w', encoding='utf-8') as f:
    f.write(src)

print("Utworzono generate_j23_html_part2_authentic.py.")
