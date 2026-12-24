# -*- coding: utf-8 -*-
with open('generate_j25_html_part3_authentic.py', 'r', encoding='utf-8') as f:
    src = f.read()

# 1. Podmiany JSON i nagłówków Partii 4
replacements = [
    ("main_data_j25_part3.json", "main_data_j25_part4.json"),
    ("gen_data_j25_part3.json", "gen_data_j25_part4.json"),
    ("Partie 1–3 (skany 1–75 z 179)", "Partie 1–4 (skany 1–100 z 179)"),
    ("Partie 1–3: skany 1–75 z 179 (metryki, okładka, fol. 1r–33v) • AP Lublin", "Partie 1–4: skany 1–100 z 179 (metryki, okładka, fol. 1r–45v) • AP Lublin"),
    ("Rozdziały I–XII", "Rozdziały I–XVI"),
    ("Karty 1–12", "Karty 1–16"),
    ("12 kart analitycznych • 12 rozdziałów syntezy", "16 kart analitycznych • 16 rozdziałów syntezy"),
]

for old, new in replacements:
    assert old in src, f"Nie znaleziono kotwicy: {old}"
    src = src.replace(old, new)

# 2. Dodanie Rozdziałów XIII–XVI
chapters_anchor = "        </article>'''\n\nanalytics_html"
assert chapters_anchor in src, "Nie znaleziono kotwicy końca rozdziałów"

new_chapters = """        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XIII: Wojna przedmiejska Deraka z Jesionkiem i Kępy z Pezykiem (skany 76–82)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 34r–37r</code> (7–13 X <strong>1689 r.</strong>) dokumentują serię powiązanych ze sobą sporów sąsiedzkich i obdukcji na przedmieściu: procesy <strong>Stanisława Deraka</strong> z <strong>Andrzejem Jaskowiczem / Jesionkiem</strong> o bójkę i zajście w ogrodzie (#76, #80), zeznania w sporze <strong>Macieja Kępy</strong> i <strong>Kępianki</strong> z <strong>Adamem Pezykiem</strong> oraz sprawę <strong>Macieja Łyspiaka</strong> przeciw <strong>Tomaszowi Pezykowi</strong> i <strong>Tomaszowi Bębikowi</strong> (#76–#77, #82), obdukcję ran <strong>Jana Grymużka</strong> po zajściu z udziałem szlachcica <strong>Krzysztofa Zamoyskiego</strong> (#78), a także protestację ławnika przysięgłego <strong>Franciszka Szwedzica</strong> (#82) oraz wyrok w sprawie rajcy <strong>Grzegorza Guckiego</strong> przeciw <strong>Janowi Tkaczykowi</strong> (#81).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XIV: Sprzedaż zagrody Lubiechowskiej, dublet mikrofilmowy i bójka w niedzielny wieczór (skany 83–87)</h2>
          <div class="chapter-content">
            <p>Pod datą 13 X <strong>1689 r.</strong> (<code>fol. 37v</code>) wpisano uroczystą rezygnację i sprzedaż zagrody zwanej <em>Lubiechowska</em> za kwotę <code>150 zł</code> przez wdowę <strong>Jadwigę Buśkową</strong> na rzecz rajcy <strong>Stanisława Grymuzy</strong> i jego żony <strong>Zofii</strong>; z przyczyn technicznych mikrofilm zawiera dwie klatki tej samej karty (#83–#84). Kolejne dni (14–17 X <strong>1689 r.</strong>, <code>fol. 38r–39r</code>) przynoszą przysięgę <strong>Nogajowej</strong> w sprawie przeciw <strong>Maciejowi Kłodzie</strong> (#85), zeznania świadków w sprawie nocnej bójki w domu i na ulicy między <strong>Janem Grymużkiem</strong> a <strong>Krzysztofem Zamoyskim</strong> (#86–#87) oraz spór sąsiedzki <strong>Jadwigi Butczyny</strong> z udziałem <strong>Barbary Kępianki</strong> (#87).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XV: Pożar po jarmarku w Urzędowie, bójka Bębika ze Skatką i jesienne kontumacje (skany 88–94)</h2>
          <div class="chapter-content">
            <p>Sesje z 21–31 X <strong>1689 r.</strong> (<code>fol. 39v–42v</code>) otwierają zeznania na instancję <strong>Siennickiego</strong> w sprawie nocnego pożaru i zamieszania po jarmarku w Urzędowie (#88). Wiele miejsca zajmuje gwałtowny spór <strong>Tomasza Bębika</strong> z <strong>Wojciechem Skatką</strong> (zeznanie <strong>Wojciecha Biegaja</strong> o napaści i wyrok zaoczny przeciw Skatce, #89, #91–#92), dalsze dekrety w wojnie <strong>Jesionka</strong> z <strong>Derakiem</strong> (#90, #92), sprawa <strong>Mużyka</strong> z <strong>Wojciechem Kudrelikiem</strong> o <code>15 gr</code> (#93), obdukcje ran oraz pozew Żyda <strong>Joachyma</strong> przeciw <strong>Michałowi Piotrowskiemu</strong> o <code>17 zł</code> z targu i kontumacja syna <strong>Tomasza Starobrata</strong> (#94).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XVI: Obdukcja wdowy Pietruszkowej i remissa z Wilkołaza o kradzież 285 zł (skany 95–100)</h2>
          <div class="chapter-content">
            <p>Na kartach <code>fol. 43r–45v</code> (2–18 XI <strong>1689 r.</strong>) odnotowano obdukcję ran wdowy <strong>Zofii</strong> po śp. <strong>Marcinie Pietruszce</strong> (#95), rozliczenia majątkowe <strong>Marcina Kiermaszka</strong> z <strong>Janem Nowaczkiem</strong> o woły po matce (#96), spór <strong>Jana Malowskiego</strong> z <strong>Jakubem Wardęgą</strong> o <code>9 zł</code> pożyczki (#97, #99) oraz wyjątkowo obszerny protokół sprawy kryminalno-cywilnej przekazanej (<em>remissa</em>) z Wilkołaza przez administratora dóbr <strong>Stanisława Kazimierza Baranowskiego</strong>: pracowity <strong>Stanisław Latas</strong> oskarżył swego byłego parobka <strong>Jana Sernika [Serwinka?]</strong> o kradzież <code>285 zł</code> (#98). Partię 4 zamykają kontumacja <strong>Wojciecha Kuleczki</strong> z instancji Żyda <strong>Abraama</strong> o <code>3 zł</code> (#99) oraz protestacja wdowy <strong>Maryny Krzcińskiej (Kraszyńskiej)</strong> o pobicie na progu domu (#100).</p>
          </div>
        </article>'''

analytics_html"""

src = src.replace(chapters_anchor, new_chapters, 1)

# 3. Dodanie Kart 13–16
cards_anchor = "        </article>'''\nmain_data_json"
assert cards_anchor in src, "Nie znaleziono kotwicy końca kart analitycznych"

new_cards = """        </article>
        <article class="analytic-card">
          <h2 class="card-title">⚔️ 13. Konflikty przedmiejskie: Derak–Jesionek i Kępa–Pezyk (#76–#82)</h2>
          <div class="card-content">
            <p>W październiku <strong>1689 r.</strong> przed sądem wójtowskim toczyła się wielowątkowa seria spraw o pobicia w ogrodach i na drogach między <strong>Stanisławem Derakiem</strong> a <strong>Andrzejem Jesionkiem (Jaskowiczem)</strong> oraz między rodziną <strong>Kępów</strong> i <strong>Łyspiakiem</strong> a <strong>Pezykami</strong> i <strong>Bębikami</strong>.</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🏡 14. Zagroda Lubiechowska za 150 zł i dublet fol. 37v (#83–#87)</h2>
          <div class="card-content">
            <p>Wdowa <strong>Jadwiga Buśkowa</strong> sprzedała 13 X <strong>1689 r.</strong> zagrodę <em>Lubiechowską</em> rajcy <strong>Stanisławowi Grymuzie</strong> za <code>150 zł</code> (#83); skan #84 stanowi dokładny dublet techniczny tej samej karty mikrofilmu.</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🔥 15. Pożar po jarmarku w Urzędowie i sprawa Bębik–Skatka (#88–#94)</h2>
          <div class="card-content">
            <p>Zeznania na instancję <strong>Siennickiego</strong> rzucają światło na nocny pożar po jarmarku w Urzędowie (#88), a protokoły z końca października opisują bójkę <strong>Tomasza Bębika</strong> z <strong>Wojciechem Skatką</strong> (#91–#92) i targowy dług <code>17 zł</code> wobec Żyda <strong>Joachyma</strong> (#94).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">⚖️ 16. Remissa z Wilkołaza o 285 zł i protestacja Krzcińskiej (#95–#100)</h2>
          <div class="card-content">
            <p>Sprawa z Wilkołaza między <strong>Stanisławem Latasem</strong> a parobkiem <strong>Janem Sernikiem</strong> o kradzież <code>285 zł</code> (#98) pokazuje współpracę sądu miejskiego z administracją dóbr ziemskich <strong>Stanisława Kazimierza Baranowskiego</strong>.</p>
          </div>
        </article>'''
main_data_json"""

src = src.replace(cards_anchor, new_cards, 1)

with open('generate_j25_html_part4_authentic.py', 'w', encoding='utf-8') as f:
    f.write(src)

print("Zapisano generate_j25_html_part4_authentic.py.")
