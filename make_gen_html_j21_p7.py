# -*- coding: utf-8 -*-
with open("generate_j21_html_part6_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

src = src.replace("main_data_j21_part6.json", "main_data_j21_part7.json")
src = src.replace("gen_data_j21_part6.json", "gen_data_j21_part7.json")
src = src.replace("Partie 1–6 (skany 1–150 z 606)", "Partie 1–7 (skany 1–175 z 606)")
src = src.replace("Partie 1–6: skany 1–150 z 606 (fol. 1r–73v) • AP Lublin", "Partie 1–7: skany 1–175 z 606 (fol. 1r–86v) • AP Lublin")

new_chapters = """        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXV: Otwarcie Roku 1674, Sprzedaż Słodowni Żydowi M. Koplikowi i Ogród Bractwa Różańcowego (skany 151–161)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 74r–79r</code> zamykają sprawę kosztowności (<code>19</code> sztuk srebra, <code>29</code> korali, <code>12</code> ortów) skradzionych przez <strong>Jana Grudzieńka</strong> i zastawionych u Żyda <strong>Izraela</strong> (<code>#151–#152</code>), a od skanu <code>#153</code> otwierają rok <strong>1674</strong> (<em>Utinam DEO Feliciter novus Annus incipiatur</em>). Na <code>fol. 76r</code> (<code>#155</code>) zapisano doniosły kontrakt sprzedaży własnej słodowni z ogrodem przez <strong>Wawrzyńca Zająca</strong> z małżonką Żydowi kraśnickiemu <strong>Moszkowi Koplikowi</strong> za <code>200 złp</code>. Z kolei w styczniu 1674 r. (<code>#157</code>) skazano <strong>Panka</strong> za pobicie Żyda <strong>Abrama</strong> we młynie na siedzenie w drewnianej klatce na bramie miejskiej przez cały dzień, a na <code>fol. 78v</code> (<code>#160</code>) ks. dziekan <strong>Tomasz Pomoracki</strong> jako przełożony Bractwa Różańcowego przejął opuszczony ogród po śp. <strong>Stanisławie Borkowskim</strong> za Fortą Podleską za <code>50 złp</code> zapisu nieboszczki <strong>Kurewiczowej</strong>.</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXVI: Tumult Antyżydowski 1675 r., Banicja M. Ryczywołka i Proces o Banię Gorzałczaną (skany 162–170)</h2>
          <div class="chapter-content">
            <p>Karta <code>fol. 79v</code> (<code>#162</code>) otwiera rok <strong>1675</strong> skryptem dłużnym <strong>Jana Młynarza ze Stróży</strong> na <code>40 złp</code> wobec arendarza <strong>Marka Ularowskiego</strong> oraz dramatyczną protestacją Żyda <strong>Eliasza Korzennika</strong> (<code>#162–#163</code>) o pijacki tumult poddanych Sędziego Ziemskiego Lubelskiego (<strong>Wawrzyńca Łukasika</strong>, <strong>Wojciecha i Walentego Wójcików</strong>), którzy w oktawę Trzech Króli pobili Żydów na Ulicy Żydowskiej i w Rynku. W tym samym czasie egzaktorzy miejscy <strong>Stanisław Nawrocki</strong> i <strong>Aleksander Fox</strong> protestowali przeciw burmistrzowi <strong>Antoniemu Chmielowskiemu</strong> o brak egzekucji podatkowych (<code>#163</code>), złodzieja <strong>Marcina Ryczywołka</strong> skazano na tydzień wieży na Ratuszu i <strong>wygnanie z miasta</strong> (<code>#167–#168</code>), a kotlarz <strong>Piotr Ogonek</strong> wytoczył Żydowi <strong>Markowi Chai</strong> wielki proces gospodarczy o zniszczenie bani gorzałczanej (<code>90 złp</code>) i słodowni (<code>70 złp</code>, <code>#169–#170</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXVII: Wielki Pożar Miasta Kraśnika w 1678 r. (skany 171–173)</h2>
          <div class="chapter-content">
            <p>Na <code>fol. 84r</code> (<code>#171</code>) księga przechodzi do roku <strong>1678</strong>, dokumentując proces z 15 VIII 1678 r. wytoczony przez instygatora i pospólstwo miasta Kraśnika (w obecności podstarościego <strong>Jakuba Stępkowskiego</strong>) przeciw mieszczce <strong>Dorocie Bambinie</strong> i jej zięciowi <strong>Wojciechowi Dziwanowskiemu</strong> o wzniecenie pożaru i <strong>spalenie miasta Kraśnika</strong>. Mimo przysięgi oczyszczającej oskarżonych, sąd (powołując się na deklarację pana dziedzicznego kasztelana halickiego) zasądził <code>200 złp</code> z ich gruntów na poratowanie pogorzelców (<code>#172</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXVIII: Elekcja Władz Miejskich i Pięciu Cechmistrzów w 1679 r. oraz Roty Przysiąg (skany 174–175)</h2>
          <div class="chapter-content">
            <p>Zamykające Partię 7 karty <code>fol. 86r–86v</code> stanowią bezcenny dokument ustrojowy miasta Kraśnika z <strong>1679 r.</strong> Karta elekcyjna (<code>#174</code>) wymienia pełny skład dawnej ławy, burmistrza <strong>Marcina Sitarskiego</strong>, egzaktorów miejskich (w tym <strong>Wojciecha Kołodziejczyka</strong>) oraz pięciu <strong>cechmistrzów</strong> (<em>Archimagistri</em>): kuśnierzy (<strong>Tomasz Paichowic</strong>), szewców (<strong>Marcin Sitarski</strong>), krawców (<strong>Paweł Chmarowic</strong>), kowali (<strong>Grzegorz Fox</strong>) i tkaczy (<strong>Sebastian Balusik</strong>). Na odwrocie (<code>#175</code>) wpisano trzy pełne, kanoniczne roty przysiąg: <strong>Przysięgę Radziecką</strong>, <strong>Przysięgę Przysiężników</strong> oraz <strong>Przysięgę Nowego Mieszczanina</strong>.</p>
          </div>
        </article>'''"""

assert "        </article>'''\n\nanalytics_html" in src, "Nie znaleziono kotwicy monografii!"
src = src.replace("        </article>'''\n\nanalytics_html", new_chapters + "\n\nanalytics_html", 1)

new_cards = """        </article>

        <article class="analytic-card">
          <h2 class="card-title">🔥 25. Wielki Pożar Kraśnika 1678 r. i Fundusz Pogorzelców (skany #171–#172)</h2>
          <div class="card-content">
            <p>Proces instygatora i pospólstwa miasta przeciw <strong>Dorocie Bambinie</strong> i <strong>Wojciechowi Dziwanowskiemu</strong> z sierpnia 1678 r. dokumentuje wielki pożar miasta oraz bezprecedensowe rozstrzygnięcie: mimo przysięgi o niewinności z gruntów pozwanych zasądzono <code>200 złp</code> na ratowanie pogorzelców z mocy deklaracji dziedzica (kasztelana halickiego).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🏛️ 26. Elekcja 1679 r. i Pięć Cechów Rzemieślniczych Kraśnika (skany #174–#175)</h2>
          <div class="card-content">
            <p>Spis elekcyjny z 1679 r. ujawnia strukturę cechową miasta Kraśnika z pięcioma cechmistrzami (<em>Archimagistri</em>): kuśnierzy, szewców, krawców, kowali i tkaczy, obsadzonymi przez czołowych rajców i ławników (<strong>T. Paichowic</strong>, <strong>M. Sitarski</strong>, <strong>P. Chmarowic</strong>, <strong>G. Fox</strong>, <strong>S. Balusik</strong>), a także pełne teksty przysiąg radzieckiej, ławniczej i mieszczańskiej.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">⚗️ 27. Przemysł Gorzałczany i Słodowniczy: P. Ogonek vs M. Chaja i W. Zając vs M. Koplik (skany #155, #169–#170)</h2>
          <div class="card-content">
            <p>Kontrakt sprzedaży słodowni z ogrodem Żydowi <strong>Moszkowi Koplikowi</strong> za <code>200 złp</code> (<code>#155</code>) oraz proces kotlarza <strong>Piotra Ogonka</strong> przeciw Żydowi <strong>Markowi Chai</strong> o zniszczoną banię gorzałczaną (<code>90 złp</code>) i dzierżawę słodowni (<code>70 złp</code>, <code>#169–#170</code>) odsłaniają skalę inwestycji żydowskich i chrześcijańskich w produkcję alkoholu w Kraśniku.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">⚖️ 28. Tumult Antyżydowski 1675 r. i Ochrona Prawna Żydów w Sądzie Miejskim (skany #157, #162–#163, #165)</h2>
          <div class="card-content">
            <p>Sąd miejski konsekwentnie ścigał przemoc wobec mieszkańców żydowskich: za pobicie Żyda <strong>Abrama</strong> we młynie skazano <strong>Panka</strong> na klęczenie w drewnianej klatce na bramie miejskiej (<code>#157</code>), a protestacja <strong>Eliasza Korzennika</strong> i obdukcja ran po tumulcie z 13 I 1675 r. (<code>#162–#163</code>) potwierdzają dostęp Żydów do miejskich ksiąg i obdukcji urzędowych.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">📌 Aneks Badawczy Partii 7 (skany #151–#175, fol. 74r–86v)</h2>
          <div class="card-content">
            <p><strong>Zakres:</strong> <code>25</code> skanów (łącznie <code>175 / 606</code> skanów jednostki), <code>630</code> unikalnych profili genealogicznych (<code>1294</code> wzmianki), <code>0</code> duplikatów tożsamości, <code>100%</code> synchronizacji wariantów onomastycznych. Wyróżniono warianty paleograficzne (m.in. <em>Marczewski [Mardszarczewski?]</em>, <em>Trycek [Irycek?]</em>, <em>Zięba [Szyba?]</em>, <em>Garwoszyk [Garwosz?]</em>, <em>Gonska [Gąskowa?]</em>, <em>Chmielowski [Chmielowicz?]</em>, <em>Duryc [Duraj?]</em>, <em>Tkaik [Tkaczyk?]</em>, <em>Bambina [Bąkowa?]</em>, <em>Chmarowic [Gmarowicz?]</em>).</p>
          </div>
        </article>'''"""

assert "        </article>'''\nmain_data_json" in src, "Nie znaleziono kotwicy kart analitycznych!"
src = src.replace("        </article>'''\nmain_data_json", new_cards + "\nmain_data_json", 1)

with open("generate_j21_html_part7_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Zapisano generate_j21_html_part7_authentic.py")
