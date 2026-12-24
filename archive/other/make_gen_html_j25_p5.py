# -*- coding: utf-8 -*-
with open('generate_j25_html_part4_authentic.py', 'r', encoding='utf-8') as f:
    src = f.read()

replacements = [
    ("main_data_j25_part4.json", "main_data_j25_part5.json"),
    ("gen_data_j25_part4.json", "gen_data_j25_part5.json"),
    ("Partie 1–4 (skany 1–100 z 179)", "Partie 1–5 (skany 1–125 z 179)"),
    ("Partie 1–4: skany 1–100 z 179 (metryki, okładka, fol. 1r–45v) • AP Lublin", "Partie 1–5: skany 1–125 z 179 (metryki, okładka, fol. 1r–59r) • AP Lublin"),
    ("Rozdziały I–XVI", "Rozdziały I–XX"),
    ("Karty 1–16", "Karty 1–20"),
    ("16 kart analitycznych • 16 rozdziałów syntezy", "20 kart analitycznych • 20 rozdziałów syntezy"),
]

for old, new in replacements:
    assert old in src, f"Nie znaleziono kotwicy: {old}"
    src = src.replace(old, new)

chapters_anchor = "        </article>'''\n\nanalytics_html"
assert chapters_anchor in src, "Nie znaleziono kotwicy końca rozdziałów"

new_chapters = """        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XVII: Proces o świnię Tkaczyka z Bakalarczykiem, obdukcja z Głębocznicy i długi szpitalne (skany 101–108)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 46r–49v</code> (18 XI – 9 XII <strong>1689 r.</strong>) otwierają dalsze relacje pilności (<em>diligentia</em>) parobka <strong>Jana Serminka</strong> z Wilkołaza przeciw <strong>Stanisławowi Latasowi</strong> w obecności świadków z Wilkołaza (#102, #106), spór <strong>Jana Knotka</strong> z <strong>Janem Kłodą</strong> i <strong>Tomaszem Jagiełkiem</strong> o spasienie siana (#101, #104), a przede wszystkim wielosesyjny proces <strong>Stanisława Bakalarczyka</strong> z <strong>Janem Tkaczykiem</strong> o zginioną świnię z zeznaniami <strong>Szymona Urzęda</strong> i <strong>Pawła Nowaczka</strong> (#103–#105, #107–#108). Zapisano także obdukcję ran małoletniego <strong>Józefa Wilczka</strong>, syna młynarza <strong>Bartłomieja Wilczka</strong> z Głębocznicy (#105), proces <strong>Prowizorów Szpitala Św. Ducha</strong> przeciw <strong>Stefanowi</strong> i <strong>Stanisławowi Mroźnym [Mrocha?]</strong> o zaległe czynsze szpitalne (#106) oraz wyrok na <code>10 zł</code> w sprawie <strong>Anny Kochanowej</strong> przeciw <strong>Janowi Rycerzowi</strong> (#108–#109).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XVIII: Spór o przedawnienie 120 zł Łopatki z Zasą oraz ugoda cechów szewskich Janowa i Kraśnika (skany 109–115)</h2>
          <div class="chapter-content">
            <p>Sesje z 12–16 XII <strong>1689 r.</strong> (<code>fol. 50r–53r</code>) przynoszą wzajemne obdukcje <strong>Wojciecha Nogaja</strong> i <strong>Sebastiana Szynkarza</strong> (#109), relację z zajścia przy piwie w domu <strong>Sebastiana Szpilli</strong> (#110) oraz wyjątkowy wywód prawny o przedawnieniu (<em>praescriptio</em>) według prawa magdeburskiego w procesie <strong>Sebastiana Łopatki</strong> (syna śp. <strong>Stefana Łopatki</strong>) przeciw <strong>Wojciechowi Zasie</strong> o dawny dług <code>120 zł</code> (#112–#113). Szczególne znaczenie gospodarcze ma uroczysta manifestacja i obustronna ugoda (<em>Complanatio</em>) zawarta między cechem szewskim miasta <strong>Janowa</strong> (cechmistrz <strong>Marcin Łapilla</strong>, <strong>Jan Grymuza</strong>) a cechem szewskim miasta <strong>Kraśnika</strong> (cechmistrzowie <strong>Paweł Srok</strong>, <strong>Stanisław Błech</strong>, starszy cechu <strong>Marcin Krzyżewski</strong>) gwarantująca wzajemną wolność sprzedaży obuwia na jarmarkach obu miast (#114–#115).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XIX: Elekcja Magistratu 1690 r. i początek procesu o bójkę na weselu Macieja Siwca (skany 116–120)</h2>
          <div class="chapter-content">
            <p>Rok sądowy <strong>1690</strong> otwiera uroczysta <em>Electio Solennis et Laudabilis Magistratus</em> z 11 I <strong>1690 r.</strong> (<code>fol. 54r</code>, #116) odbyta w domu rajcy <strong>Szymona Rosińskiego</strong> z ramienia kasztelanowej kijowskiej <strong>Doroty z Leszkowa Zamoyskiej</strong> przez komisarza <strong>Stanisława Koszkowskiego</strong> i administratora <strong>Jakuba Michała Łobowskiego</strong>: rajcami wybrano <strong>Szymona Rosińskiego</strong>, <strong>Grzegorza Guckiego</strong>, <strong>Pawła Słomkowskiego</strong> i <strong>Stanisława Grymuzę</strong>, wójtem pozostał <strong>Walenty Florian Janaszkiewicz</strong>, a ławnikami <strong>Stanisław Solecki</strong>, <strong>Stanisław Szyrkiewicz</strong>, <strong>Tomasz Łukomski</strong> i <strong>Adam Potocki</strong>. Kolejne karty przynoszą obdukcję <strong>Jana Mrokomiera</strong> pobitego przez <strong>Tomasza Maślonkę</strong> (#118), nagłówek sprzedaży ogrodu za <code>100 zł</code> przez <strong>Aleksandra Mautenberka</strong> (#119) oraz uwięzienie <strong>Jana Tkacza</strong> i pierwsze zeznania (<strong>Paweł Madej</strong>, <strong>Szymon Nowak</strong>, <strong>Jakub Wójcik</strong>) o głośnej bójce na weselu syna <strong>Macieja Siwca</strong> (#117, #120).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XX: Ugoda weselna Tkacza z Rymarczykiem, długi żydowskie i sprzedaż roli Dukietki (skany 121–125)</h2>
          <div class="chapter-content">
            <p>Na kartach <code>fol. 57r–59r</code> (15–20 II <strong>1690 r.</strong>) przesłuchano świadków strony przeciwnej (<strong>Andrzej Jesionek</strong>, <strong>Jan Tkaczyk</strong>, <strong>Regina Staszkówna</strong>, <strong>Tomasz Różyk</strong>) w sprawie bójki weselnej, zakończonej ostatecznie dobrowolną ugodą sądową (<em>complanatio</em>) między <strong>Janem Tkaczem</strong> a <strong>Maciejem Rymarczykiem</strong> 20 II <strong>1690 r.</strong> (#121–#123). Odnotowano także serię spraw kredytowych i kontumacji z powództwa Żydów <strong>Wigdora</strong> i <strong>Judki Szłomowicza</strong> przeciw <strong>Tomaszowi Rzędkowskiemu</strong>, <strong>Stefanowi Malczewczykowi</strong> i <strong>Wojciechowi Grąbkowskiemu</strong> (#124) oraz uroczystą rezygnację części roli na Przedmieściu Kraśnickim przez <strong>Wawrzyńca Dukietkę</strong> i jego żonę <strong>Barbarę [Mariannę?]</strong> na rzecz <strong>Tomasza Różyka</strong> za <code>70 zł</code> z zastrzeżeniem dożywotniego mieszkania (#125).</p>
          </div>
        </article>'''

analytics_html"""

src = src.replace(chapters_anchor, new_chapters, 1)

cards_anchor = "        </article>'''\nmain_data_json"
assert cards_anchor in src, "Nie znaleziono kotwicy końca kart analitycznych"

new_cards = """        </article>
        <article class="analytic-card">
          <h2 class="card-title">🏥 17. Prowizorowie Szpitala Św. Ducha i młynarz z Głębocznicy (#105–#108)</h2>
          <div class="card-content">
            <p>Akta z przełomu listopada i grudnia <strong>1689 r.</strong> dokumentują dochodzenie zaległych czynszów przez <strong>Prowizorów Szpitala Św. Ducha</strong> (#106) oraz obdukcję syna młynarza <strong>Bartłomieja Wilczka</strong> z Głębocznicy (#105).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🥾 18. Traktat jarmarczny cechów szewskich Kraśnika i Janowa (#114–#115)</h2>
          <div class="card-content">
            <p>Po proteście cechu janowskiego (<strong>Marcin Łapilla</strong>) oba cechy zawarły uroczystą ugodę (<em>Complanatio</em>) znoszącą szykany i gwarantującą wzajemną wolność handlu obuwiem na jarmarkach w Kraśniku i Janowie (#114–#115).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🏛️ 19. Elekcja Magistratu na 1690 r. i wesele Macieja Siwca (#116–#120)</h2>
          <div class="card-content">
            <p>11 I <strong>1690 r.</strong> pod patronatem kasztelanowej kijowskiej <strong>Doroty z Leszkowa Zamoyskiej</strong> zatwierdzono magistrat na rok 1690 (#116), a wkrótce potem przesłuchano świadków bójki na weselu syna <strong>Macieja Siwca</strong> (#117, #120).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">📜 20. Prawo magdeburskie o przedawnieniu i sprzedaż roli za 70 zł (#112, #124–#125)</h2>
          <div class="card-content">
            <p>Proces <strong>Sebastiana Łopatki</strong> z <strong>Wojciechem Zasą</strong> o <code>120 zł</code> (#112) przywołuje artykuły o przedawnieniu (<em>praescriptio</em>), a partię zamyka sprzedaż roli przez <strong>Wawrzyńca Dukietkę</strong> za <code>70 zł</code> z dożywotnim pomieszkaniem (#125).</p>
          </div>
        </article>'''
main_data_json"""

src = src.replace(cards_anchor, new_cards, 1)

with open('generate_j25_html_part5_authentic.py', 'w', encoding='utf-8') as f:
    f.write(src)

print("Zapisano generate_j25_html_part5_authentic.py.")
