with open('generate_j22_html_part1_authentic.py', 'r', encoding='utf-8') as f:
    src = f.read()

# Podmiana ścieżek i metadanych J22 -> J23
src = src.replace("main_data_j22_part1.json", "main_data_j23_part1.json")
src = src.replace("gen_data_j22_part1.json", "gen_data_j23_part1.json")
src = src.replace("krasnik_j22_kompendium_calosc.html", "krasnik_j23_kompendium_calosc.html")
src = src.replace("krasnik_j22_slownik_genealogiczny.csv", "krasnik_j23_slownik_genealogiczny.csv")
src = src.replace("6989946", "6990144")
src = src.replace("35/40/0/1/22", "35/40/0/1/23")
src = src.replace("dawna sygn. 43 / mikr. 110392", "dawna sygn. 9 / mikr. 110401")
src = src.replace("Jednostka 22", "Jednostka 23")
src = src.replace("(J22)", "(J23)")
src = src.replace("1664, 1667, 1779–1807", "1669–1684")
src = src.replace("1664–1807", "1669–1684")
src = src.replace("Różne Transakcye, Kwitacje, Skrypty Dłużne i Rachunki (1669–1684)", "Księga Wójtowsko-Ławnicza i Acta Fundorum (1669–1684)")
src = src.replace("Różne Transakcye i Akta Wójtowsko-Radzieckie", "Księga Wójtowsko-Ławnicza i Acta Fundorum")
src = src.replace("Partia 1 (skany 1–25 z 143)", "Partia 1 (skany 1–25 z 360)")
src = src.replace("Partia 1: skany 1–25 z 143 (fol. 1v–12r + metryki) • AP Lublin", "Partia 1: skany 1–25 z 360 (fol. 1r–11r + metryki) • AP Lublin")

# Podmiana monografii J22 na J23
m_start = src.index("monograph_html = '''")
m_end = src.index("analytics_html = '''")

monograph_j23 = """monograph_html = '''        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział I: Kodykologia i Metryka Księgi Nr 9 (skany 1–4)</h2>
          <div class="chapter-content">
            <p>Jednostka archiwalna o sygnaturze <strong>35/40/0/1/23</strong> (dawna sygnatura <strong>Nr 9</strong>, mikrofilm AP Lublin nr <code>110401</code> z <code>3 XI 1959 r.</code>, przygotowana do mikrofilmowania <code>10 IV 1959 r.</code>, format <code>33 × 22,5 cm</code>, łącznie <code>360</code> skanów) nosi tytuł <em>Książka różnych czynności cywilnych miasta Kraśnika z lat 1682–1684, 1680, 1678, 1676, 1675, 1671, 1670, 1679, 1669</em> i liczy 178 kart. Karta informacyjna (<code>#3</code>) podaje wykaz 11 stron pustych niefilmowanych.</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział II: Sądownictwo Wójtowsko-Ławnicze Roku 1682 — Bójki, Zniewagi i Ochrona Żydów (skany 5–12)</h2>
          <div class="chapter-content">
            <p>Pierwsza składka księgi obejmuje protokoły z maja–czerwca <strong>1682 r.</strong> (<code>fol. 1r–4v</code>). Obok licznych spraw o pobicie i zniesławienie (proces <strong>Benedykta Kowaczka</strong> przeciwko <strong>Kominkowicom</strong> i <strong>Szymonowi Pasierbowi</strong>, wzajemne obdukcje <strong>Wojciecha Wardęckiego</strong> i <strong>Anny Jajczykowej</strong>, obdukcja ran <strong>Krzysztofa Troyczaka</strong> pobitego przez <strong>Jakuba Plewnika</strong>), akta ujawniają ochronę prawną ludności żydowskiej: skazanie <strong>Kaspra Kwietnia</strong> za pobicie Żyda <strong>Ablaka</strong> nad groblą w Suchyni (<code>#6</code>), protestację wdowy <strong>Elżbiety Kuśnierzowej</strong> przeciwko Żydowi <strong>Leybie</strong> o plac (<code>#11</code>) oraz sprawę Żyda <strong>Sendera</strong> z <strong>Janem Cieślą</strong> o fałszywe srebro i manifestację cyrulika <strong>Mośka</strong> (<code>#12</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział III: Obrót Nieruchomościami na Podlesiu i w Mieście w 1682 r. (skany 13–20)</h2>
          <div class="chapter-content">
            <p>Pod przewodnictwem wójta kraśnickiego <strong>Ubalda Janaszkowica</strong>, prokonsula <strong>Jana Grudniewicza</strong> i ławników (<strong>Jana Szymanowica</strong>, <strong>Sebastiana Paszkowica</strong>, <strong>Jana Grymuzy</strong>) wpisano rezygnacje gruntowe na przedmieściu <strong>Podlesiu</strong> i w mieście: sprzedaż gruntu przez <strong>Stanisława Kasowskiego</strong> małżonkom <strong>Sebastianowi i Jadwidze Pietrusiewicom</strong> za <code>112 złp</code> (<code>#13</code>), sprzedaż ogrodu przez <strong>Wojciecha Szafrankowica</strong> małżonkom <strong>Stanisławowi i Marinie Peszkom</strong> za <code>50 złp</code> (<code>#15</code>), kontrakt braci <strong>Andrzeja i Mikołaja Muchów</strong> ze <strong>Stanisławem Kozłem</strong> na <code>50 złp</code> (<code>#18</code>), sprzedaż domu przez <strong>Wojciecha i Ewę Roszkowiców</strong> małżonkom <strong>Janowi i Maryannie Bronowskim</strong> za <code>60 złp</code> (<code>#19</code>) oraz transakcję <strong>Zachariasza Tkacza</strong> z <strong>Andrzejem i Katarzyną Krogajami</strong> (<code>#20</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział IV: Proces Apelacyjny Wojciecha Dziwanowskiego z Błażejem Kobierzowskim z 1684 r. (skany 21–25)</h2>
          <div class="chapter-content">
            <p>Skany <strong>#21–#24</strong> dokumentują zacięty spór między obywatelem kraśnickim <strong>Wojciechem Dziwanowskim</strong> a ślusarzem lubelskim <strong>Błażejem Kobierzowskim [Kobierskim]</strong> i jego żoną <strong>Maryanną</strong> z października <strong>1684 r.</strong> (6–7 X 1684 r.). Po wyroku w sprawie zwrotu zatrzymanego kontusza i apelacji Dziwanowskiego do Trybunału Zamojskiego strony obrzucały się obelgami przed ratuszem, a Kobierski ustanowił swoim plenipotentem rajcę starszego kraśnickiego <strong>Stanisława Nawrockiego</strong>. Na skanie <strong>#25</strong> zeznania złożyli m.in. sługa miejski <strong>Jakub Kowalik</strong> i <strong>Jakub Młynarski</strong> w sprawie <strong>Wojciecha Piaseckiego</strong>.</p>
          </div>
        </article>'''\n\n"""

a_end = src.index("main_data_json = json.dumps")
analytics_j23 = """analytics_html = '''        <article class="analytic-card">
          <h2 class="card-title">📦 1. Kodykologia Księgi Nr 9 (1669–1684, skany #1–#4)</h2>
          <div class="card-content">
            <p>Wolumin <strong>35/40/0/1/23</strong> (<code>178</code> kart, format <code>33 × 22,5 cm</code>) zawiera akta wójtowsko-ławnicze z dziesięciu roczników z lat <strong>1669–1684</strong> ułożonych w porządku niechronologicznym (na czele poszyty z lat 1682 i 1684).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">⚖️ 2. Sprawy Karne, Obdukcje i Pomówienia o Czary (1682, skany #5–#12)</h2>
          <div class="card-content">
            <p>Protokoły z maja–czerwca 1682 r. pokazują rolę urzędu wójtowskiego w rozstrzyganiu bójek sąsiedzkich (<strong>Wardęccy</strong> vs <strong>Jajczykowie</strong>, <strong>Troyczak</strong> vs <strong>Plewnik</strong>), karaniu za obrazę honoru oraz ściganiu pomówień o czary (zeznanie <strong>Jakuba Młynarskiego</strong> na <code>#9</code>, skarga <strong>Krystyny Ćwikliny</strong> na <code>#25</code>).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🏘️ 3. Rynek Nieruchomości na Podlesiu i Topografia Miasta (1682, skany #13–#20)</h2>
          <div class="card-content">
            <p>Kontrakty z 1682 r. (od <code>50</code> do <code>112 złp</code>) ujawniają gęstą sieć sąsiedzką na przedmieściu <strong>Podlesiu</strong> (<strong>Dubikowice</strong>, <strong>Szafrankowice</strong>) oraz w ulicach miejskich (<strong>Marcin Biernat</strong>, <strong>Piotr Turbiński alias Tkacz</strong>), a także wzmiankę o pożarze w mieście (<code>#20</code>).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">📜 4. Apelacje do Trybunału Zamojskiego i Relacje Kraśnik–Lublin (1684, skany #21–#24)</h2>
          <div class="card-content">
            <p>Proces między <strong>Wojciechem Dziwanowskim</strong> a mieszczaninem lubelskim <strong>Błażejem Kobierzowskim alias Ślusarzem</strong> (6–7 X 1684 r.) ukazuje procedurę apelacji od sądu miejskiego do Sądów Głównych Trybunalskich w Zamościu oraz rolę rajcy starszego <strong>Stanisława Nawrockiego</strong> jako plenipotenta.</p>
          </div>
        </article>'''\n"""

src = src[:m_start] + monograph_j23 + analytics_j23 + src[a_end:]

with open('generate_j23_html_part1_authentic.py', 'w', encoding='utf-8') as f:
    f.write(src)

print("Utworzono generate_j23_html_part1_authentic.py.")
