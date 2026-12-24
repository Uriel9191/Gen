# -*- coding: utf-8 -*-
with open('generate_j25_html_part5_authentic.py', 'r', encoding='utf-8') as f:
    src = f.read()

replacements = [
    ("main_data_j25_part5.json", "main_data_j25_part6.json"),
    ("gen_data_j25_part5.json", "gen_data_j25_part6.json"),
    ("Partie 1–5 (skany 1–125 z 179)", "Partie 1–6 (skany 1–150 z 179)"),
    ("Partie 1–5: skany 1–125 z 179 (metryki, okładka, fol. 1r–59r) • AP Lublin", "Partie 1–6: skany 1–150 z 179 (metryki, okładka, fol. 1r–72r) • AP Lublin"),
    ("Rozdziały I–XX", "Rozdziały I–XXIV"),
    ("Karty 1–20", "Karty 1–24"),
    ("20 kart analitycznych • 20 rozdziałów syntezy", "24 kart analitycznych • 24 rozdziały syntezy"),
]

for old, new in replacements:
    assert old in src, f"Nie znaleziono kotwicy: {old}"
    src = src.replace(old, new)

chapters_anchor = "        </article>'''\n\nanalytics_html"
assert chapters_anchor in src, "Nie znaleziono kotwicy końca rozdziałów"

new_chapters = """        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXI: Cesja Kłopotowej, arendarz Knotek i protestacja wójta z Budzynia (skany 126–131)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 59v–62v</code> (22 II – 30 III <strong>1690 r.</strong>) rozpoczynają się cesją połowy roli przez <strong>Ewę Kłopotową</strong> z córkami <strong>Maryną</strong> i <strong>Anną Kałabuchową</strong> na rzecz zięcia <strong>Macieja Skowacza</strong> za <code>45 zł</code> (#126). Następnie sąd rozpatruje spór kupca janowskiego <strong>Franciszka Mierzwińskiego</strong> z <strong>Janem Bębikiem</strong> (#127), proces ks. <strong>Stanisława Kępskiego</strong> prepozyta Szpitala Św. Ducha przeciw arendarzowi miejskiemu <strong>Janowi Knotkowi</strong> o zaległe czynsze (#128), głośną protestację wójta gromadzkiego z Budzynia <strong>Szymona Sado</strong> i jego zięcia <strong>Szymona Krochyny</strong> przeciw <strong>Józefowi Robakowi</strong> i <strong>Maciejowi Młynarczykowi</strong> (#129), sprawę <strong>Anny Mudzyny</strong> z <strong>Grzegorzem Knapikiem</strong> z Pasieki (#130–#131) oraz zapis testamentowy śp. <strong>Katarzyny Bobli</strong> na rzecz <strong>Bractwa Różańca Świętego</strong> (#131).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXII: Wielki Sąd Gajony z kwietnia 1690 r., niwy Nawrockiego i gość z Węgier (skany 132–138)</h2>
          <div class="chapter-content">
            <p>Na posiedzeniu Wielkiego Sądu Gajonego Wyłożonego (<em>Iudicium Expositum Magnum Bannitum</em>, 7 IV <strong>1690 r.</strong>) pod przewodnictwem wójta <strong>Walentego Floriana Janaszkiewicza</strong> przesłuchano świadków (<strong>Jakub Kosik</strong>, <strong>Andrzej Jesionek</strong>) w sprawie napaści <strong>Józefa Robaka</strong> na wójta <strong>Szymona Sado</strong> (#132–#133), przyjęto przysięgę <strong>Zofii Mudzyny</strong> na <code>4 zł</code> przeciw <strong>Grzegorzowi Knapikowi</strong> z Pasieki (#133–#134) oraz rozstrzygnięto leśny spór <strong>Tomasza Bębika</strong> ze <strong>Stanisławem Sochwatą</strong> (#134–#135). W kolejnych wpisach dawny rajca <strong>Stanisław Nawrocki</strong> sprzedał dwie niwy na Podlesiu <strong>Stefanowi i Agnieszce Kwasowiczom</strong> za <code>250 zł</code> (#136), ławnicy spisali obdukcję ran Żyda cyrulika <strong>Moszka</strong> pobitego przez syna starego <strong>Wydora</strong>, a <strong>Marcin Piekarski</strong> złożył protestację przeciw <strong>Iwanowi Węgrowi</strong> z Królestwa Węgierskiego o pobicie w gościnie (#137).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXIII: Inwestycje rajcy Guckiego, wyderkaf Grymużka i dział Piotrowczyków (skany 139–145)</h2>
          <div class="chapter-content">
            <p>Kwiecień <strong>1690 r.</strong> (<code>fol. 66v–69v</code>) obfitował w transakcje gruntowe i rozliczenia rodzinne: <strong>Jan Chudzik</strong> sprzedał ogród <strong>Kazimierzowi i Katarzynie Łozińskim</strong> za <code>30 zł</code> (#139), <strong>Stanisław Pożek</strong> sprzedał łan <em>Bojarski</em> na Podlesiu rajcy <strong>Grzegorzowi Guckiemu</strong> za <code>90 zł</code> (#140–#141), a tenże rajca zakupił jeszcze łąkę na Łokicinie od <strong>Szymona Starobratcika</strong> za <code>24 zł</code> (#144). Równolegle <strong>Jan Grymużek</strong> (syn śp. ławnika <strong>Jana Grymuzy</strong>, w asystencji stryja rajcy <strong>Stanisława Grymuzy</strong>) sprzedał grunt przy Fortce Lubelskiej za <code>20 zł</code> (#141) i uznał dług <code>260 zł</code> na wyderkaf szpitalny wobec <strong>Grzegorza Guckiego</strong> (#142–#143), a <strong>Anna Piotrowczykowa</strong> (obecnie żona <strong>Szymona Krzyżewskiego</strong>) skwitowała szwagra <strong>Michała Piotrowczyka</strong> z działu spadkowego na <code>60 zł</code> (#143–#144).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXIV: Sługa szlachecki Gromski, wyderkaf konwentu i procesy spadkowe z maja 1690 r. (skany 146–150)</h2>
          <div class="chapter-content">
            <p>Majowe sesje z <strong>1690 r.</strong> (<code>fol. 70r–72r</code>) przynoszą obdukcję ran chłopca służebnego <strong>Kazimierza Maślanczyka</strong> pobitego szablą przez szlachetnego <strong>Józefa Gromskiego</strong> sługę pana <strong>Gałczyńskiego</strong> (zgłoszoną przez wdowę po rajcy <strong>Marynę Orowiczównę</strong>, #146–#148), proces ks. <strong>Jana Rudnickiego</strong> promotora Bractwa Różańca Świętego i prokuratora Konwentu Kraśnickiego przeciw <strong>Karolowi Mrożowskiemu</strong> o <code>35 zł</code> wyderkafu (#147), submisję wdowy <strong>Katarzyny Wygnanowskiej</strong> (#148) oraz dwa duże procesy rodzinno-spadkowe: <strong>Macieja Kępki</strong> przeciw szwagrowi <strong>Adamowi Bębikowi</strong> i jego córkom o grunt na Podlesiu po śp. <strong>Jadwidze Kępiance</strong> (zasądzono <code>30 zł</code> spłaty, #149–#150) oraz <strong>Sebastiana Łopatki</strong> przeciw siostrze <strong>Mariannie Siwcowej</strong> o <code>30 zł</code> (#150).</p>
          </div>
        </article>'''

analytics_html"""

src = src.replace(chapters_anchor, new_chapters, 1)

cards_anchor = "        </article>'''\nmain_data_json"
assert cards_anchor in src, "Nie znaleziono kotwicy końca kart analitycznych"

new_cards = """        </article>
        <article class="analytic-card">
          <h2 class="card-title">⛪ 21. Bractwo Różańca Świętego i arendarz Jan Knotek (#128, #131–#132, #147)</h2>
          <div class="card-content">
            <p>Akta z <strong>1690 r.</strong> ukazują silną aktywność gospodarczą instytucji kościelnych: ks. prepozyt <strong>Stanisław Kępski</strong> dochodzi czynszów od arendarza <strong>Jana Knotka</strong> (#128), <strong>Katarzyna Bobla</strong> zapisuje rolę Bractwu Różańca Św. (#131), a ks. <strong>Jan Rudnicki</strong> egzekwuje <code>35 zł</code> wyderkafu (#147).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🩺 22. Żyd cyrulik Moszko i gość z Węgier Iwan Węgier (#137)</h2>
          <div class="card-content">
            <p>Karta z kwietnia <strong>1690 r.</strong> odnotowuje obdukcję ran żydowskiego cyrulika (<em>Chirurgus</em>) <strong>Moszka</strong> pobitego przez syna starego <strong>Wydora</strong> oraz protestację <strong>Marcina Piekarskiego</strong> przeciw <strong>Iwanowi Węgrowi</strong> z Królestwa Węgierskiego (#137).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🏡 23. Ekspansja gruntowa rajcy Guckiego i obligacja Grymużka (#136, #140–#144)</h2>
          <div class="card-content">
            <p>Wiosną <strong>1690 r.</strong> dawny rajca <strong>Stanisław Nawrocki</strong> sprzedał dwie niwy za <code>250 zł</code> (#136), rajca <strong>Grzegorz Gucki</strong> kupił łan <em>Bojarski</em> za <code>90 zł</code> (#140) i łąkę za <code>24 zł</code> (#144), a <strong>Jan Grymużek</strong> zabezpieczył na niwie <em>Kruczej</em> <code>260 zł</code> długu szpitalnego (#142).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">⚖️ 24. Spory spadkowe Kępka–Bębik i Łopatka–Siwcowa (#149–#150)</h2>
          <div class="card-content">
            <p>Sąd wójtowsko-ławniczy w obecności rady rozstrzygnął 24 V <strong>1690 r.</strong> spory o spłaty rodzinne po <code>30 zł</code> między <strong>Maciejem Kępką</strong> a <strong>Adamem Bębikiem</strong> oraz między <strong>Sebastianem Łopatką</strong> a <strong>Marianną Siwcową</strong> (#149–#150).</p>
          </div>
        </article>'''
main_data_json"""

src = src.replace(cards_anchor, new_cards, 1)

with open('generate_j25_html_part6_authentic.py', 'w', encoding='utf-8') as f:
    f.write(src)

print("Zapisano generate_j25_html_part6_authentic.py.")
