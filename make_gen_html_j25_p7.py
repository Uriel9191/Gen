# -*- coding: utf-8 -*-
with open('generate_j25_html_part6_authentic.py', 'r', encoding='utf-8') as f:
    src = f.read()

replacements = [
    ("main_data_j25_part6.json", "main_data_j25_part7.json"),
    ("gen_data_j25_part6.json", "gen_data_j25_part7.json"),
    ("Partie 1–6 (skany 1–150 z 179)", "100% Woluminu (skany 1–179 z 179)"),
    ("Partie 1–6: skany 1–150 z 179 (metryki, okładka, fol. 1r–72r) • AP Lublin", "Pełne Kompendium: skany 1–179 z 179 (100% — metryki, okładka, fol. 1r–85v) • AP Lublin"),
    ("Rozdziały I–XXIV", "Rozdziały I–XXVIII"),
    ("Karty 1–24", "Karty 1–28"),
    ("24 kart analitycznych • 24 rozdziały syntezy", "28 kart analitycznych • 28 rozdziałów syntezy"),
]

for old, new in replacements:
    assert old in src, f"Nie znaleziono kotwicy: {old}"
    src = src.replace(old, new)

chapters_anchor = "        </article>'''\n\nanalytics_html"
assert chapters_anchor in src, "Nie znaleziono kotwicy końca rozdziałów"

new_chapters = """        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXV: Dragoni kasztelana krakowskiego Andrzeja Potockiego i wyrok pod pręgierzem (skany 151–161)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 72v–77r</code> (29 V – 19 VI <strong>1690 r.</strong>) otwiera niezwykły zapis wojskowy: kapitan <strong>Stanisław Dąbrowski</strong> z regimentu dragońskiego kasztelana krakowskiego <strong>Andrzeja Potockiego</strong> zgłosił obdukcję ran żołnierza <strong>Jana Wiśniowskiego</strong> pobitego w gospodzie przez towarzyszy spod chorągwi pana <strong>Sieniawskiego</strong> (<strong>Marcina Korzeniowskiego</strong> i <strong>Marcina Koslińskiego</strong>, #151, #153; skan #152 jest drugim dubletem mikrofilmowym). W czerwcu sąd rozpatrzył skargę ubogiej <strong>Zofii Maroszkowej</strong> przeciw rajcy <strong>Stanisławowi Nawrockiemu</strong> i jego żonie <strong>Annie</strong> o <code>20 zł</code> (ostatecznie uwolnionych od przysięgi, #157–#158, #160) oraz wydał surowy wyrok kryminalny w sprawie o cudzołóstwo przeciw <strong>Jadwidze Gmiełowej</strong> i <strong>Krzysztofowi Zarzyckiemu</strong>: skazanie na chłostę pod pręgierzem i wygnanie z miasta (<em>banitio</em>), po czym <strong>Krzysztof Zarzycki</strong> złożył 16 VI <strong>1690 r.</strong> uroczystą przysięgę banity (#154, #159, #161).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXVI: Spadki Jasieńców i Bębików, dobra Konwentu oraz pozew przedmieszczan (skany 162–171)</h2>
          <div class="chapter-content">
            <p>W drugiej połowie czerwca <strong>1690 r.</strong> (<code>fol. 77v–82r</code>) sąd rozstrzygnął proces o trzecią część roli <em>Jasieńcowskiej</em> na rzecz <strong>Marianny Jasieńczówny</strong> przeciw <strong>Wojciechowi Dubajowi</strong> i <strong>Janowi Jasieńcowi</strong> (#162–#163, #168), sfinalizował ugodę rodzinną <strong>Adama Bębika</strong> z córkami <strong>Marianną Łukaszczykową</strong> i <strong>Anną Bębikówną</strong> oraz wujem <strong>Maciejem Kępką</strong> na <code>60 zł</code> (#163–#165), a połączony urząd radziecko-wójtowski (23 VI) zatwierdził sprzedaż roli <em>Szpakówki</em> przez przeora <strong>Stanisława Kobierskiego</strong> i ks. <strong>Jana Rudnickiego</strong> dla <strong>Tomasza Bębika</strong> za <code>20 zł</code> (#165) oraz wznowienie zapisu <code>200 zł</code> na <em>Niwce Kałmachowskiej</em> dla Konwentu (#167). Odnotowano także zbiorowy proces <strong>Magdaleny Janaszkiewiczowej</strong> i rajcy <strong>Pawła Słomkowskiego</strong> przeciw gromadzie przedmieszczan (#169), dział spadkowy dzieci śp. <strong>Jana Jasiołka</strong> (#170) oraz obrót wyderkafem <code>50 zł</code> <strong>Szpitala Św. Ducha</strong> (#171–#172).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXVII: Protestacja przeciw Synagodze, obdukcje sierpniowe i plaga szarańczy z 19 VIII 1690 r. (skany 172–175)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 82v–84r</code> (28 VII – 19 VIII <strong>1690 r.</strong>) dokumentują wizję szkód i obdukcję chłopca <strong>Jakuba Maryniaka</strong> zgłoszoną przez <strong>Tomasza Kopytkę</strong> przeciw <strong>Janowi Skarbowiczowi</strong> (#172–#173), niewypełniony nagłówek rzadkiego sporu Żyda <strong>Sendera</strong> przeciwko <strong>Synagodze Żydów Kraśnickich</strong> (1 VIII, #173), trzy obdukcje ran jednego dnia (<strong>Agnieszki Derakowej</strong> z córką <strong>Anną</strong>, <strong>Macieja Kałki</strong> i <strong>Łukasza Kilianka</strong>, #174) oraz końcową część testamentu z legatami na rolę <em>Kuśnierzówkę</em> (<code>200 zł</code>) i <code>10 zł</code> dla Szpitala (#175). Szczególną wartość kronikarską ma wpis na dole <code>fol. 84r</code> (#175) opisujący naocznie <strong>wielką plagę szarańczy</strong>, która 19 VIII <strong>1690 r.</strong> jak największa chmura ciągnęła przez dwa dni nad Kraśnikiem aż za Wisłę, czyniąc ogromne szkody w zbożu.</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXVIII: Ostatnie sesje września 1690 r., proces o tymfa oraz synteza całości woluminu Nr 14 (skany 176–179)</h2>
          <div class="chapter-content">
            <p>Księgę zamykają sesje z sierpnia i września <strong>1690 r.</strong> (<code>fol. 84v–85v</code>, #176–#178): proces <strong>Tomasza Piaseckiego</strong> przeciw <strong>Janowi Bębikowi</strong> o znalezionego na stole tymfa z zeznaniami <strong>Anny Marcinkowskiej [Bańki?]</strong> i <strong>Macieja Łojkowskiego</strong> (#176–#178), dług <code>12 zł</code> Żyda <strong>Jakuba Aronowicza</strong> (#176), kontumacja Żyda <strong>Mosiego Kopłowicza</strong> (#177), sprawa <strong>Zofii Mudzyny</strong> z <strong>Maciejem Pionikiem</strong> o śliwki oraz ostatni wpis o nieposzanowaniu matki <strong>Bębikowej</strong> (#178), po czym następuje metryka końcowa mikrofilmu nr <code>110406</code> z 3 XI <strong>1959 r.</strong> (#179). <strong>Synteza całości (179/179 skanów, 763 profile)</strong>: <em>Promptuarium Causarum</em> z lat <strong>1689–1690</strong> (wójt <strong>Walenty Florian Janaszkiewicz</strong>, rajcy <strong>Szymon Rosiński</strong>, <strong>Grzegorz Gucki</strong>, <strong>Paweł Słomkowski</strong>, <strong>Stanisław Grymuza</strong>) stanowi pełny obraz sądownictwa cywilnego i kryminalnego Kraśnika, relacji z Konwentem i Szpitalem Św. Ducha, współpracy cechowej z Janowem, obecności wojsk koronnych oraz codziennego życia przedmieść (Budzyń, Podlesie, Piaski) i okolicznych wsi (Wilkołaz, Suchynia, Pasieka, Głębocznica).</p>
          </div>
        </article>'''

analytics_html"""

src = src.replace(chapters_anchor, new_chapters, 1)

cards_anchor = "        </article>'''\nmain_data_json"
assert cards_anchor in src, "Nie znaleziono kotwicy końca kart analitycznych"

new_cards = """        </article>
        <article class="analytic-card">
          <h2 class="card-title">⚔️ 25. Dragoni kasztelana Andrzeja Potockiego w Kraśniku (#151–#153)</h2>
          <div class="card-content">
            <p>29 V <strong>1690 r.</strong> kapitan <strong>Stanisław Dąbrowski</strong> z regimentu dragońskiego kasztelana krakowskiego <strong>Andrzeja Potockiego</strong> zgłosił obdukcję ran żołnierza <strong>Jana Wiśniowskiego</strong> pobitego w gospodzie przez towarzystwo spod chorągwi pana <strong>Sieniawskiego</strong> (#151, #153; #152 dublet).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">⛓️ 26. Chłosta pod pręgierzem i banicja Krzysztofa Zarzyckiego (#154, #159, #161)</h2>
          <div class="card-content">
            <p>W sprawie o cudzołóstwo (<em>moechium</em>) z powództwa <strong>Jakuba Gmieły</strong> sąd skazał <strong>Jadwigę Gmiełową</strong> i <strong>Krzysztofa Zarzyckiego</strong> na chłostę pod pręgierzem i wygnanie z miasta; 16 VI <strong>1690 r.</strong> Zarzycki złożył przysięgę banity (#159, #161).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🦗 27. Plaga szarańczy nad Kraśnikiem z 19 sierpnia 1690 r. (#175)</h2>
          <div class="card-content">
            <p>Unikalny zapis kronikarski na <code>fol. 84r</code> (#175) dokumentuje naoczną relację o wielkiej chmurze szarańczy, która 19 VIII <strong>1690 r.</strong> przez dwa dni ciągnęła nad Kraśnikiem aż za Wisłę, niszcząc zboża.</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🕍 28. Spór Żyda Sendera z Synagogą i proces o tymfa (#173, #177–#179)</h2>
          <div class="card-content">
            <p>Księgę zamykają rzadki nagłówek protestacji Żyda <strong>Sendera</strong> przeciw <strong>Synagodze Żydów Kraśnickich</strong> (#173), proces <strong>Tomasza Piaseckiego</strong> z <strong>Janem Bębikiem</strong> o tymfa (#177–#178) oraz metryka mikrofilmu nr <code>110406</code> (#179) — <strong>100% woluminu (179/179 skanów, 763 profile)</strong>.</p>
          </div>
        </article>'''
main_data_json"""

src = src.replace(cards_anchor, new_cards, 1)

with open('generate_j25_html_part7_authentic.py', 'w', encoding='utf-8') as f:
    f.write(src)

print("Zapisano generate_j25_html_part7_authentic.py.")
