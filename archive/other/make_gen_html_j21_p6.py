# -*- coding: utf-8 -*-
with open("generate_j21_html_part5_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

src = src.replace("main_data_j21_part5.json", "main_data_j21_part6.json")
src = src.replace("gen_data_j21_part5.json", "gen_data_j21_part6.json")
src = src.replace("Partie 1–5 (skany 1–125 z 606)", "Partie 1–6 (skany 1–150 z 606)")
src = src.replace("Partie 1–5: skany 1–125 z 606 (fol. 1r–61r) • AP Lublin", "Partie 1–6: skany 1–150 z 606 (fol. 1r–73v) • AP Lublin")

new_chapters = """        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXI: Kontrakt Budzyński Pyszczyków z Mazurem i Śledztwo w Stróży o Śmierć Dziecka (skany 126–133)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 61v–64v</code> zamykają trzecią skargę kuśnierza <strong>Tomasza Paichowica</strong> przeciw <strong>Janowi Grudzieńkowi</strong> o kradzież skóry kozłowej i <code>4 złp</code> oraz nocne włóczęgi z Balajem (<code>#126</code>), a także kontrakt sprzedaży domu z ćwiercią roli we wsi <strong>Budzyń</strong> przez <strong>Jerzego i Annę Pyszczyków</strong> <strong>Stanisławowi Mazurowi</strong> za <code>15 złp</code> (<code>#127–#128</code>). Na kartach <code>fol. 63r–64v</code> (<code>#129–#133</code>, przy czym skan <code>#133</code> stanowi dublet mikrofilmu skanu <code>#132</code>) zachował się blok akt o wcześniejszej/mieszanej chronologii: m.in. zeznania sześciu świadków ze <strong>Stróży</strong> (w tym ławników <strong>Filipa Adama</strong> i <strong>Wojciecha Kępki</strong>) potwierdzających, że dziecko po odprawieniu mamki <strong>Pawełkowej</strong> zmarło wskutek srogiej <strong>ospy i bolączki</strong> (<code>#129–#130</code>), jak również wyrok skazujący <strong>Macieja Klimaska</strong> na <code>1 tydzień</code> wieży <em>Baba</em> i <code>5 złp</code> kary w sporze z <strong>Walentym Pyzikiem</strong> (<code>#131</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXII: Działy Gruntowe Rodziny Kępków i Pyzików oraz Trwoga Tatarska (skany 134–140)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 65r–68v</code> przynoszą dwa rozbudowane wyroki działowo-majątkowe z remisy komisarzy w sprawie <strong>Walentego Pyzika</strong> (<code>#134–#135</code>) i <strong>Adama Pyzika</strong> (<code>#140</code>) przeciw <strong>Maciejowi Kępce</strong> o grunt po żonie <em>Kępionce</em>, obciążony czynszem kościelnym po <code>3 złp 15 gr</code> (łącznie <code>7 złp</code>) pod bezprecedensowym rygorem gąsiora dworskiego, łańcucha w niedzielę i <code>20 grzywien</code> winy. Na <code>fol. 66r–67r</code> (<code>#136–#138</code>) odnotowano proces o spalenie chałupy <strong>Macieja Skrzypka</strong> (zeznania komorników <strong>Grzegorza Grabarza</strong> i <strong>Jadwigi Pałubowej</strong> o ogniu nad drzwiami siennymi z zewnątrz), spór <strong>Walentego Karbka</strong> z <strong>Pawłem Sukiennikiem</strong> o stodołę Szafankowską, protestację Żyda lubelskiego <strong>Lejzora Łazarzowica</strong> przeciw furmanom z Goraja oraz sprawę krowy zaginionej podczas <strong>trwogi od Tatarów</strong> (<strong>T. Starybracik vs S. Magierowski</strong>, <code>#138–#140</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXIII: Wizja Folwarku Szafankowskiego i Kradzież Włoka Klasztornego (skany 141–146)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 69r–71v</code> dokumentują urzędową wizję lokalną ławników <strong>Michała Dubielowica</strong> i <strong>Sebastiana Balusika</strong> w zrujnowanym folwarku <strong>Wojciecha Szafankowica</strong> arendowanym przez <strong>Walentego Karbka</strong> (<code>#141–#142</code>), wyrok dla <strong>Macieja Biernackiego</strong> na <code>17 złp</code> za żyto (<code>#143</code>) oraz wyrok zaoczny Bractwa Różańcowego przeciw <strong>Tomaszowi Jajczykowi</strong> na <code>30 złp</code> z prawem egzekucji na dobrach (<code>#144</code>). Szczególnie barwną sprawą z pogranicza kłusownictwa i prawa własności jest proces <strong>Konwentu Kraśnickiego</strong> przeciw <strong>Jakubowi Liskowi</strong> o kradzież wielkiego <strong>włoka rybackiego</strong>, którym Lisek wraz z synem Balajowym i Tokarczykiem łowił ryby na stawiskach w Budzyniu (<code>#145–#146</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXIV: Awantura w Domu Żydówki Zariczki i Pobicie S. Pietraka Obuchem (skany 147–150)</h2>
          <div class="chapter-content">
            <p>Ostatnie skany Partii 6 (<code>fol. 72r–73v</code>) przynoszą zeznanie <strong>Sebastiana Mazianowicza</strong> o nocnym gwałcie i krzykach w zamkniętym domu Żydówki <strong>Zariczki</strong> (<code>#147</code>), spór panny <strong>Marianny Częstkowiczówny</strong> przeciw <strong>Janowi Szymurze</strong> o dom po ojcu <strong>Mateuszu Częstkowicu</strong> oraz ugodę <strong>Tomasza Paichowica</strong> z <strong>Aleksandrem Szymańskim</strong> pod vadium <code>15 grzywien</code> (<code>#148</code>). Wreszcie karty <code>fol. 73r–73v</code> (<code>#149–#150</code>) przywracają wyraźną datację na <strong>czerwiec 1673 r.</strong> (po św. Trójcy i w oktawę Bożego Ciała): uwolnienie <strong>Wawrzyńca Dudka</strong> z pozwu <strong>Zofii Wolakowej</strong> o najście domu z furią (<code>#149</code>) oraz obdukcję ran przedmieszczanina <strong>Sebastiana Pietraka</strong> pobitego obuchem przez <strong>Baltazara Szafankowica</strong> tak mocno, że obuch pękł, w obecności <strong>Pawła Madeya</strong> wójta gromadzkiego z Budzynia i Piasków (<code>#150</code>).</p>
          </div>
        </article>'''"""

assert "        </article>'''\n\nanalytics_html" in src, "Nie znaleziono kotwicy monografii!"
src = src.replace("        </article>'''\n\nanalytics_html", new_chapters + "\n\nanalytics_html", 1)

new_cards = """        </article>

        <article class="analytic-card">
          <h2 class="card-title">🩺 21. Śledztwo Demograficzno-Medyczne ze Stróży: Ospa i Mamki (skany #129–#130, #132)</h2>
          <div class="card-content">
            <p>Zeznania sześciu świadków ze Stróży (m.in. ławników <strong>Filipa Adama</strong> i <strong>Wojciecha Kępki</strong>) dokumentują XVII-wieczną praktykę oddawania dzieci na wykarmienie mamkom (<strong>Pawełkowa</strong>) oraz śmierć niemowląt wskutek epidemii <em>ospicy i bolączki</em> (ospy), a także osobne świadectwo o zgonie położnicy <strong>Jajczykowej</strong> (<code>#132</code>).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🐎 22. Echa Trwogi Tatarskiej i Ochrona Dóbr w Kraśniku (skany #138–#140)</h2>
          <div class="card-content">
            <p>Proces <strong>Tomasza Starybracika</strong> przeciw <strong>Stanisławowi Magierowskiemu</strong> o krowę zaginioną podczas <em>trwogi od Tatarów blisko przeszłej</em> potwierdza bezpośrednie zagrożenie najazdami tatarskimi na Lubelszczyznę w pierwszych latach 70. XVII w., kiedy to mieszkańcy masowo wyganiali bydło w bezpieczniejsze miejsca.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🐟 23. Kłusownictwo Włokiem Klasztornym i Prawo Rzeczypospolitej (skany #145–#146)</h2>
          <div class="card-content">
            <p>Sprawa <strong>Konwentu Kraśnickiego</strong> przeciw <strong>Jakubowi Liskowi</strong> ujawnia wartość gospodarczą wielkich sieci rybackich (<em>włok klasztorny</em>) i stawów w rejonie Kraśnika i Budzynia, a zarazem powtarzające się pojawianie w przestępstwach grupy związanej z <strong>Balajem</strong>.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">⚖️ 24. Gąsior Dworski, Wieża „Baba” i Samorząd Gromadzki Budzynia (skany #131, #134–#135, #150)</h2>
          <div class="card-content">
            <p>Wyroki z tej partii pokazują lokalny system karny: tydzień w kraśnickiej wieży <em>Baba</em> za zniesławienie (<code>#131</code>) oraz groźbę osadzenia w dworskim <em>gąsiorze</em> i łańcuchu w niedzielę w przypadku złamania ugody gruntowej Pyzika i Kępki (<code>#135</code>). Skan <code>#150</code> poświadcza również urząd wójta gromadzkiego <strong>Pawła Madeya</strong> z Budzynia i Piasków.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">📌 Aneks Badawczy Partii 6 (skany #126–#150, fol. 61v–73v)</h2>
          <div class="card-content">
            <p><strong>Zakres:</strong> <code>25</code> skanów (łącznie <code>150 / 606</code> skanów jednostki, w tym dublet mikrofilmu na skanie <code>#133</code> = <code>fol. 64v bis</code>), <code>561</code> unikalnych profili genealogicznych (<code>1139</code> wzmianek), <code>0</code> duplikatów tożsamości, <code>100%</code> synchronizacji wariantów onomastycznych. Wyróżniono warianty paleograficzne (m.in. <em>Pyszczyk [Pyszczik?]</em>, <em>Rybielowa [Rybel?]</em>, <em>Łyżczka [Łyżwa?]</em>, <em>Oleżak [Olejnik?]</em>, <em>Onysz [Onysa?]</em>, <em>Tomaszewski [Zomarowski?]</em>, <em>Pomoracki [Somoracki?]</em>, <em>Pietrak [Piotrak?]</em>).</p>
          </div>
        </article>'''"""

assert "        </article>'''\nmain_data_json" in src, "Nie znaleziono kotwicy kart analitycznych!"
src = src.replace("        </article>'''\nmain_data_json", new_cards + "\nmain_data_json", 1)

with open("generate_j21_html_part6_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Zapisano generate_j21_html_part6_authentic.py")
