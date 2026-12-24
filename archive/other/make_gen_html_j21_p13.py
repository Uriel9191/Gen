# -*- coding: utf-8 -*-
with open("generate_j21_html_part12_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

src = src.replace("main_data_j21_part12.json", "main_data_j21_part13.json")
src = src.replace("gen_data_j21_part12.json", "gen_data_j21_part13.json")
src = src.replace("Partie 1–12 (skany 1–300 z 606)", "Partie 1–13 (skany 1–325 z 606)")
src = src.replace("Partie 1–12: skany 1–300 z 606 (fol. 1r–150r) • AP Lublin", "Partie 1–13: skany 1–325 z 606 (fol. 1r–163v) • AP Lublin")

new_chapters = """        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XLIX: Finał Buntu Cechowego St. Cieszkowica, Poręczenie za Sz. Soleckiego i Spory Majętnościowe 1679 r. (skany 301–307)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 150v–153v</code> otwiera poręczenie sześciu mieszczan (<strong>M. Mikołajowic</strong>, <strong>T. Górka</strong>, <strong>I. Borkowski</strong>, <strong>S. Partyka</strong>, <strong>B. Sadzeń</strong>, <strong>W. Dudek</strong>) za zwolnienie z więzienia <strong>Szymona Soleckiego</strong> (<code>#301</code>), a następnie wyrok w sprawie cechu kuśnierskiego skazujący <strong>Stanisława Cieszkowica</strong> za pobicie cechmistrza <strong>Tomasza Pąskowicza</strong> na <code>12 niedziel</code> wieży, <code>20 grzywien</code> sądowi, <code>10 grzywien</code> szpitalowi i <code>30 plag</code> lub wosk do kościoła (<code>#302–#303</code>). Wśród sporów jesieni 1679 r. wyróżnia się rezygnacja gruntu przy młynie przez wdowę po młynarzu <strong>Dorotę Wilkową</strong> i syna <strong>Jana</strong> na rzecz <strong>Andrzeja Mostrąga</strong> z <strong>Wąwolnicy</strong> (<code>#306</code>) oraz protestacja ławnika <strong>Walentego Dubiela</strong> przeciw szlachetnemu <strong>Janowi Kozłowskiemu</strong> (<code>#307</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział L: Sukcesja po Rajcy Michale Dubielu, Wyderkaf na Niwie Wrocławskiej i Spór W. Dubielowica z Rajcą P. Chmarowicem (skany 308–317)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 154r–159r</code> (z brakiem klatki <code>fol. 157v</code>) skupiają się wokół podziału i zarządu dobrami po zmarłym rajcy <strong>Michale Dubielu</strong>: po wyroku nakazującym wdowie <strong>Annie Dubielowej</strong> zapłatę <code>30 złp</code> za trzyletnie użytkowanie ogrodu i uwolnieniu jej od odpowiedzialności za spaloną stodołę (<code>#308–#309</code>), ławnik <strong>Walenty Dubielowic</strong> sprzedał odziedziczone dobra rajcy <strong>Pawłowi Chmarowicowi</strong> za <code>120 złp</code> (<code>#309</code>) i spłacił <code>50 złp</code> <strong>Bractwu Różańcowemu</strong> (<code>#310</code>). Na <code>#311</code> ławnik <strong>Tomasz Pąskowicz</strong> z żoną <strong>Anną</strong> zapisali Bractwu Różańcowemu czynsz <code>3 złp 15 gr</code> od <code>50 złp</code> z testamentu <strong>Stanisława Kuflowicza</strong> na niwie zwanej <em>Wrocławska</em>. Spór opiekuńczy między W. Dubielowicem a P. Chmarowicem (<code>#312, #315–#316</code>) zakończył się przyjazną ugodą na <code>#317</code>.</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LI: Przemoc Domowa Jakuba Plewnika, Bójka na Saniach pod Borem Urzędowskim i Koniec Warstwy 1679 r. (skany 318–321)</h2>
          <div class="chapter-content">
            <p>Zapisy z grudnia <strong>1679 r.</strong> (<code>fol. 159v–161v</code>, z brakiem klatki <code>fol. 161r</code>) dokumentują sprawę <strong>Katarzyny Plewnikowej</strong> przeciwko mężowi <strong>Jakubowi Plewnikowi</strong> o bicie i wyganianie z domu pasierbów (<code>#318–#319</code>): po upokorzeniu się pozwanego sąd skazał go 19 grudnia 1679 r. na <code>3 grzywny</code> na szpital, publiczne przeprosiny i zakład pokoju <code>20 grzywien</code>. Na <code>#320</code> młodzieniec <strong>Stanisław Korecki</strong> i <strong>Grzegorz Pezik</strong> zeznali o bójce <strong>Józefa Babaczka</strong> z <strong>Andrzejem Wójcikiem</strong> na saniach pod borem w drodze z jarmarku w <strong>Urzędowie</strong>, a na <code>#321</code> zamknięto warstwę 1679 r. wyrokiem na <strong>Szymona Soleckiego</strong>, <strong>Jakuba Różyńskiego</strong> i <strong>Pawła Dymowskiego</strong>.</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LII: Przejście Chronologiczne do Roku 1682 i Oblata Dekretu Kasztelana S. D. Borkowskiego z Delegacji Doroty Zamoyskiej (skany 322–325)</h2>
          <div class="chapter-content">
            <p>Na skanie <code>#322</code> (<code>fol. 162r</code>) następuje wyraźna cezura chronologiczna — akta przeskakują z końca 1679 r. do <strong>1682 r.</strong> (<code>1682.</code>). Najważniejszym dokumentem tej warstwy jest wpisana przez oblatę sentencja sądu delegowanego w Lublinie (<code>#322–#324</code>): przed kasztelanem połanieckim <strong>Stanisławem Duninem Borkowskim</strong>, działającym ze specjalnej delegacji <strong>Doroty z Leszczyńskich Zamoyskiej</strong> (kasztelanowej kijowskiej i pani dożywotniej miasta Kraśnika), Żyd <strong>Abraham z Opola</strong> dochodził od Żydów kraśnickich <strong>Wigdora Markowica</strong>, <strong>Erska Koplowicza</strong> i <strong>Kopla Moskowica</strong> sum <code>2000 złp</code> i <code>800 złp</code>. Na <code>#324–#325</code> zapisano relację <strong>Wawrzyńca Bachowskiego</strong> w sprawie śp. <strong>Stanisława Kawrockiego</strong> oraz spory mieszczan z lipca 1682 r. (m.in. Żyd <strong>Heliasz Korzennik</strong> vs <strong>Wojciech Sosnowski</strong> o lisią szubkę).</p>
          </div>
        </article>'''"""

assert "        </article>'''\n\nanalytics_html" in src, "Nie znaleziono kotwicy monografii!"
src = src.replace("        </article>'''\n\nanalytics_html", new_chapters + "\n\nanalytics_html", 1)

new_cards = """        </article>

        <article class="analytic-card">
          <h2 class="card-title">🏰 49. Cezura 1682 r. i Władza Patrymonialna Doroty z Leszczyńskich Zamoyskiej (skany #322–#324)</h2>
          <div class="card-content">
            <p>Oblata dekretu kasztelana połanieckiego <strong>Stanisława Dunina Borkowskiego</strong> z czerwca <strong>1682 r.</strong> poświadcza bezpośrednie zwierzchnictwo <strong>Doroty z Leszczyńskich Zamoyskiej</strong>, kasztelanowej kijowskiej i pani dożywotniej Kraśnika, nad sądownictwem apelacyjnym w sporach kredytowych między kupcami żydowskimi z <strong>Opola Lubelskiego</strong> i Kraśnika (<code>2000 złp</code> i <code>800 złp</code>).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🌾 50. Topografia Rolna i Wyderkafy: Niwa Wrocławska i Sukcesja Rajcy M. Dubiela (skany #308–#311, #315–#317)</h2>
          <div class="card-content">
            <p>Zapis czynszu <code>3 złp 15 gr</code> od sumy <code>50 złp</code> z testamentu <strong>Stanisława Kuflowicza</strong> na niwie zwanej <em>Wrocławska</em> (<code>#311</code>) oraz ugodowe rozliczenie opieki po zmarłym rajcy <strong>Michale Dubielu</strong> między <strong>Walentym Dubielowicem</strong> a rajcą <strong>Pawłem Chmarowicem</strong> (<code>#317</code>) odsłaniają mechanizmy dziedziczenia i zabezpieczeń kościelnych w Kraśniku.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">⚖️ 51. Poręczenia Sądowe (Fideiussores) i Kara Chłosty w Sprawie Cechowej (skany #301–#302)</h2>
          <div class="card-content">
            <p>Zwolnienie <strong>Szymona Soleckiego</strong> z więzienia za zbiorowym poręczeniem sześciu mieszczan (<code>#301</code>) oraz wyrok przeciw <strong>Stanisławowi Cieszkowicowi</strong> za napaść na cechmistrza kuśnierskiego (<code>12 niedziel</code> wieży, <code>20 grzywien</code> sądowi, <code>10 grzywien</code> szpitalowi i <code>30 plag</code> z możliwością zamiany na wosk) ilustrują gradację kar i instytucję rękojmi.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🛷 52. Przemoc Domowa (J. Plewnik) i Starcie na Saniach pod Urzędowem (skany #318–#320)</h2>
          <div class="card-content">
            <p>Wyrok z 19 grudnia 1679 r. zobowiązujący <strong>Jakuba Plewnika</strong> pod zakładem <code>20 grzywien</code> do zaprzestania bicia żony Katarzyny i pasierbów (<code>#319</code>) oraz zeznania o bójce <strong>Józefa Babaczka</strong> z <strong>Andrzejem Wójcikiem</strong> na saniach w drodze z jarmarku w <strong>Urzędowie</strong> (<code>#320</code>) dokumentują interwencję sądu miejskiego w konflikty rodzinne i drogowe.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">📌 Aneks Badawczy Partii 13 (skany #301–#325, fol. 150v–163v)</h2>
          <div class="card-content">
            <p><strong>Zakres:</strong> <code>25</code> skanów (łącznie <code>325 / 606</code> skanów jednostki; odnotowano brak klatek <code>fol. 157v</code> przed <code>#315</code> i <code>fol. 161r</code> przed <code>#321</code> oraz przeskok chronologiczny z końca <strong>1679 r.</strong> do <strong>1682 r.</strong> na <code>#322</code>), <code>956</code> unikalnych profili genealogicznych (<code>1996</code> wzmianek), <code>0</code> duplikatów tożsamości, <code>100%</code> synchronizacji wariantów onomastycznych. Wyróżniono warianty paleograficzne (m.in. <em>Górka [Górkowski?]</em>, <em>Wawrzyka [Wawrzyko?]</em>, <em>Zyzik [Żyzik?]</em>, <em>Bieszczadek [Bieszczad?]</em>, <em>Sadowska [Sulejowska?]</em>, <em>Posta [Pestka?]</em>, <em>Szulowski [Brulowski?]</em>, <em>Komica [Kmieć?]</em>, <em>Wiatrowic [Wiatrek?]</em>, <em>Korzanowski [Kaczorowski?]</em>, <em>Babaczek [Babak?]</em>, <em>Korecki [Kozłowski?]</em>, <em>Grymus [Grymuszka?]</em>).</p>
          </div>
        </article>'''"""

assert "        </article>'''\nmain_data_json" in src, "Nie znaleziono kotwicy kart analitycznych!"
src = src.replace("        </article>'''\nmain_data_json", new_cards + "\nmain_data_json", 1)

with open("generate_j21_html_part13_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Zapisano generate_j21_html_part13_authentic.py")
