with open("generate_j24_html_part14_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

# 1. Ścieżki danych
src = src.replace("main_data_j24_part14.json", "main_data_j25_part1.json")
src = src.replace("gen_data_j24_part14.json", "gen_data_j25_part1.json")
src = src.replace("krasnik_j24_kompendium_calosc.html", "krasnik_j25_kompendium_calosc.html")
src = src.replace("krasnik_j18_indeks_skanow.csv", "krasnik_j25_indeks_skanow.csv")
src = src.replace("krasnik_j18_slownik_genealogiczny.csv", "krasnik_j25_slownik_genealogiczny.csv")

# 2. Tytuł, nagłówki, KPI, link SwA
src = src.replace(
    "<title>Jednostka 24 – Akta Miasta Kraśnika (1682–1760) | Cyfrowe Kompendium Źródłowe</title>",
    "<title>Jednostka 25 – Akta Miasta Kraśnika (1689–1690) | Cyfrowe Kompendium Źródłowe</title>"
)
src = src.replace(
    "AP Lublin • Zespół 35/40/0 • Sygn. 35/40/0/1/24 (dawna sygn. 11 / mikr. 110403) [1682–1760]",
    "AP Lublin • Zespół 35/40/0 • Sygn. 35/40/0/1/25 (dawna sygn. 14 / mikr. 110406) [1689–1690]"
)
src = src.replace(
    "Akta Miasta Kraśnika – Księga Wójtowsko-Ławnicza i Sądu Łączonego (J24)",
    "Akta Miasta Kraśnika – Księga Wójtowska (J25)"
)
src = src.replace(
    "Księga Wójtowsko-Ławnicza i Sądu Łączonego (1682–1760) • Kompendium kompletne — 100% jednostki (skany 1–339 z 339) • Sygn. 35/40/0/1/24",
    "Promptuarium Causarum et Inscriptionum coram Iudicio Aduocatali et Scabinali (1689–1690) • Partia 1 (skany 1–25 z 179) • Sygn. 35/40/0/1/25"
)
src = src.replace("Rozdziały I–LV", "Rozdziały I–IV")
src = src.replace("Karty 1–55", "Karty 1–4")
src = src.replace("Postęp Indeksacji Jednostki 24", "Postęp Indeksacji Jednostki 25")
src = src.replace(
    "100% Jednostki 24: skany 1–339 z 339 (fol. 1r–163v, wyklejka 1820, metryki 1959) • AP Lublin",
    "Partia 1: skany 1–25 z 179 (metryki, okładka, fol. 1r–10r) • AP Lublin"
)
src = src.replace("1682–1760 r.", "1689–1690 r.")
src = src.replace("55 kart analitycznych • 55 rozdziałów syntezy", "4 karty analityczne • 4 rozdziały syntezy")
src = src.replace("https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990159", "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990171")

# 3. Monografia (Rozdziały I-IV)
monograph_start = src.index("monograph_html = '''")
monograph_end = src.index("\n\nanalytics_html")
new_monograph = """monograph_html = '''        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział I: Kodykologia Księgi Wójtowskiej Nr 14 i otwarcie roku 1689 (skany 1–6)</h2>
          <div class="chapter-content">
            <p>Jednostka archiwalna o sygnaturze <strong>35/40/0/1/25</strong> (dawna sygnatura <strong>Nr 14</strong>, mikrofilm AP Lublin nr <code>110406</code> z <code>3 XI 1959 r.</code>, przygotowana do mikrofilmowania <code>13 IV 1959 r.</code>, wymiary <code>29 × 19 cm</code>, łącznie <code>179</code> skanów) nosi tytuł archiwalny <em>Promptuarium causarum et inscriptionum coram iudicio advocatali et scabinali</em> (1689–1690). Karta informacyjna (#3) odnotowuje strony puste niefilmowane (<code>51v, 52, 54v, 55v, 62</code>). Ozdobna karta tytułowa (#5) oraz uroczyste otwarcie roku sądowego <strong>1689</strong> z 10 I 1689 r. (#6, <code>fol. 1r</code>) wymieniają wójta i sędziego ordynaryjnego <strong>Walentego Floriana Janaszkiewicza</strong>, seniora ławników <strong>Pawła Słomkowskiego</strong> oraz ławników <strong>Stanisława Soleckiego</strong>, <strong>Stanisława Skurzkiewicza</strong>, <strong>Tomasza Paszkowicza</strong> i <strong>Stanisława Grymuzę</strong>.</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział II: Dekret budzyński Paszkowskiej, czynsze kościelne i procesy z początków 1689 r. (skany 7–12)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 1v–3v</code> (#7–#12, w tym dublet mikrofilmowy karty <code>fol. 1v</code> na skanach #7–#8) otwiera obszerny dekret kompromisarski z <strong>21 I 1689 r.</strong> w sporze sukcesyjnym <strong>Paszkowskiej</strong> (córki Kazimierza Paszkowskiego) przeciw <strong>Janowi Lisowi</strong> i <strong>Sado</strong> o ćwierć roli w Budzyniu po śp. Tomaszu i Serafinie Świdnikach, nawiązujący do zapisu z <code>1632 r.</code> (#7–#8). W kolejnych protokołach pojawiają się: rozliczenie długu <strong>Stanisława Skurzkiewicza</strong> wobec Żyda <strong>Majera Lejbowicza</strong> (#9), spory <strong>Jakuba Lisa</strong> o spadek po Kieliance i dwie świnie (#9), egzekucje czynszowe z instancji ks. <strong>Walentego Malaczewskiego</strong> (#10) oraz liczne skargi o pobicia (<strong>Ewa Rączkowa</strong>, <strong>Wawrzyniec Bieliński</strong>, <strong>Józef Soból</strong> z <strong>Tomaszem Feleyczykiem</strong>, #11–#12).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział III: Uroczysta Elekcja Magistratu Kraśnickiego i Cechmistrzów na rok 1689 (skany 13–14)</h2>
          <div class="chapter-content">
            <p>Na kartach <code>fol. 4r–4v</code> (#13–#14) zapisano pełny protokół uroczystej elekcji całego magistratu kraśnickiego (<em>Electio Solennis Totius Magistratus Civilis Crasniensis</em>), odbytej <strong>7 II 1689 r.</strong> w domu starszego burmistrza <strong>Macieja Pilaszkiewicza</strong> w obecności komisarzy ordynata <strong>Marcina Zamoyskiego</strong> (kasztelana lwowskiego) — <strong>Jakuba Michała Łętowskiego</strong> i <strong>Franciszka Zaborowskiego</strong>. Rajcami rezydentami mianowano <strong>Szymona Kosińskiego</strong> i <strong>Jana Barankiewicza</strong>, rajcami <strong>Stanisława Grymuzę</strong> (zarazem skarbnika) i <strong>Grzegorza Guckiego</strong>, potwierdzono wójta <strong>Walentego Floriana Janaszkiewicza</strong>, wybrano ławników i egzekutorów oraz zatwierdzono 5 starszych cechowych (<em>Archimagni</em>): szewców (<strong>Stanisław Solecki</strong>), kuśnierzy (<strong>Tomasz Paszkowicz</strong>), kowali (<strong>Paweł Słomkowski</strong>), tkaczy (<strong>Stanisław Skurzkiewicz</strong>) i krawców (<strong>Stanisław Skubiewicz</strong>).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział IV: Głośne procesy o bójki w kościele i na ulicy oraz legat Macieja Turzyńskiego (skany 15–25)</h2>
          <div class="chapter-content">
            <p>Ostatnia sekwencja Partii 1 (<code>fol. 5r–10r</code>, 22 II – 16 III <strong>1689 r.</strong>) dokumentuje obdukcję szewca <strong>Tomasza Dudkowicza</strong> pobitego w łaźni przez <strong>Annę Łakowską</strong> (#15), wielowątkową inkwizycję (6 świadków) w bójce ulicznej między <strong>Jakubową Kukliną</strong> a <strong>Wojciechem Janaszkiewiczem</strong> (#17–#20), proces <strong>Marcina Kępy</strong> i jego córki <strong>Anny</strong> przeciw <strong>Stanisławowi Babiarczykowi</strong> za zniewagę w kościele (kara 2 grzywien i areszt na ratuszu, #20–#21), liczne wyroki dłużne z udziałem pisarza <strong>Franciszka Opalskiego</strong> i Żyda <strong>Majera Gołobka</strong> (#22–#24) oraz ugodę egzekutorów testamentu <strong>Macieja Turzyńskiego</strong> (<strong>Jana Barankiewicza</strong> i <strong>Pawła Słomkowskiego</strong>) z <strong>Szymonem Olędzkim</strong> z Olbięcina o spłatę legatu <code>40 zł</code> na bracką skrzynkę kościoła parafialnego (#25).</p>
          </div>
        </article>'''"""
src = src[:monograph_start] + new_monograph + src[monograph_end:]

# 4. Karty Analityczne (Karty 1-4)
analytics_start = src.index("analytics_html = '''")
analytics_end = src.index("\nmain_data_json")
new_analytics = """analytics_html = '''        <article class="analytic-card">
          <h2 class="card-title">📖 1. Metryki mikrofilmu 110406 i otwarcie Promptuarium z 1689 r. (#1–#6)</h2>
          <div class="card-content">
            <p>Księga <strong>35/40/0/1/25</strong> (dawna sygn. <code>Nr 14</code>, format <code>29 × 19 cm</code>, <code>179</code> skanów) otwiera się uroczystym nagłówkiem <em>Novus Annus Domini 1689</em> pod przewodnictwem wójta <strong>Walentego Floriana Janaszkiewicza</strong> (#5–#6). Karta informacyjna (#3) precyzyjnie wymienia strony puste niefilmowane.</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🏡 2. Spór o rolę budzyńską po Świdnikach z nawiązaniem do 1632 r. (#7–#8)</h2>
          <div class="card-content">
            <p>Dekret kompromisarski z <strong>21 I 1689 r.</strong> (#7, zdublowany fotograficznie na #8) rozstrzyga wieloletni spór spadkowy <strong>Paszkowskiej</strong> z <strong>Janem Lisem</strong> i <strong>Sado</strong> o ćwierć roli w Budzyniu, przywołując zapisy sięgające roku <code>1632</code>.</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🏛️ 3. Pełny skład magistratu i 5 cechmistrzów z elekcji 7 II 1689 r. (#13–#14)</h2>
          <div class="card-content">
            <p>Protokół elekcji zwołanej przez komisarzy ordynata <strong>Marcina Zamoyskiego</strong> w domu <strong>Macieja Pilaszkiewicza</strong> ukazuje pełną strukturę władz miejskich i pięciu starszych cechowych (szewców, kuśnierzy, kowali, tkaczy i krawców) w Kraśniku w 1689 r.</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">⚖️ 4. Życie obyczajowe, sąsiedzkie inkwizycje i legat kościelny z Olbięcina (#15–#25)</h2>
          <div class="card-content">
            <p>Akta z lutego i marca 1689 r. rejestrują bogaty materiał społeczny: od obdukcji w łaźni (#15) i bójki z udziałem 6 świadków (#17–#18), przez karę aresztu za awanturę w kościele (#21), po spłatę legatu <code>40 zł</code> przez <strong>Szymona Olędzkiego</strong> z Olbięcina (#25).</p>
          </div>
        </article>'''"""
src = src[:analytics_start] + new_analytics + src[analytics_end:]

with open("generate_j25_html_part1_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Utworzono generate_j25_html_part1_authentic.py")
