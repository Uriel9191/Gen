with open("generate_j26_html_part5_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

replacements = [
    ("main_data_j26_part5.json", "main_data_j26_part6.json"),
    ("gen_data_j26_part5.json", "gen_data_j26_part6.json"),
    ("Partie 1–5 (skany 1–125 z 835)", "Partie 1–6 (skany 1–150 z 835)"),
    (
        "Partie 1–5: skany 1–125 z 835 (metryki, okładka, fol. 1r–60v) • AP Lublin",
        "Partie 1–6: skany 1–150 z 835 (metryki, okładka, fol. 1r–73r) • AP Lublin",
    ),
    ("Rozdziały I–XX", "Rozdziały I–XXIV"),
    ("Karty 1–20", "Karty 1–24"),
    ("20 kart analitycznych • 20 rozdziałów syntezy", "24 karty analityczne • 24 rozdziały syntezy"),
]

for old, new in replacements:
    assert old in src, f"Nie znaleziono kotwicy: {old}"
    src = src.replace(old, new)

extra_chapters = '''
        <article class="chapter-card">
          <h4>XXI. Łaźnia żydowska, handel korzeniami i kradzież 500 zł (XII 1722, #128–#135)</h4>
          <p>Grudzień 1722 r. przyniósł niezwykle plastyczny obraz codzienności i obrotu towarowo-pieniężnego w Kraśniku. W procesie Moszkowej Rubinkowej przeciw Dorocie Groszkowej o awanturę w łaźni żydowskiej (#128) poświadczono funkcjonowanie tej instytucji w mieście, natomiast spór Moszka Moszkowicza z Janową Zardzykową o zaginiony w kramnicy funt goździków wartości 15 zł 15 gr (#130) ukazuje ceny luksusowych przypraw korzennych. W tym samym miesiącu Wulf Mendlowicz oskarżył szwagra Moszka Szymonowicza o kradzież 500 zł w dobrej monecie z komory podczas jarmarku (#134–#135).</p>
        </article>
        <article class="chapter-card">
          <h4>XXII. Spory na Zarzeczu: wójt Marcin Kempa vs Stanisław Biegaj (XII 1722, #127, #131–#132)</h4>
          <p>Jednym z najobszerniej udokumentowanych konfliktów końca 1722 r. jest zatarg między wójtem na Zarzeczu Marcinem Kempą a Stanisławem Biegajem o podburzanie przedmieszczan podczas targu i przy podwodach zamojskich. Po przesłuchaniu sześciu świadków z obu stron (w tym Żyda Berka Moszkowicza, #131) sąd ukarał zarówno Biegaja (7 grzywien na zakrystię, kaplicę Różańcową i sąd oraz 3 dni więzienia), jak i Kempę (5 grzywien i 2 dni więzienia za niepohamowanie słów żony, #132).</p>
        </article>
        <article class="chapter-card">
          <h4>XXIII. Wyroki obyczajowe i karne początku 1723 r.: chłosta i wyświecenie (#136–#145)</h4>
          <p>Początek roku 1723 (#136) odznacza się surowością wyroków karnych. Za recydywę cudzołóstwa sąd radziecki skazał Ewę Woźniakównę na 50 plag na wszystkich czterech rogach miasta i wyświecenie (wypędzenie) z Kraśnika, podczas gdy Adama Tokarczyka ukarano grzywnami i 3 dniami więzienia (#139). W głośnej sprawie kradzieży koła z wozu przez Wojciecha Zardzika i jego parobka Stanisława Łuczka (#143–#145) skazano winnego na publiczne odniesienie koła w dzień targowy w asyście czterech mężów z urzędu, wosk do kościoła św. Ducha i 4 niedziele więzienia.</p>
        </article>
        <article class="chapter-card">
          <h4>XXIV. Topografia Podwala przy Bramie Lubelskiej i przesłuchania wiosny 1723 r. (#145–#150)</h4>
          <p>Wiosna 1723 r. przynosi dwie ważne intromisje ogrodów podmiejskich: ogródka Gołębiowskiego za Bramą Lubelską na Podwalu przy Baszcie za 9 zł (#145) oraz ogródka Lubinkowskiego między ogrodem szpitalnym a winiarnią Ickową za 20 zł (#150). Równolegle na karcie #149 zachował się rzadki protokół z przesłuchania więźnia Grzegorza Kempy i konfrontacji ze świadkiem Kazimierzem Gorczyczką, zakończonej przyznaniem się do kradzieży ze stajni.</p>
        </article>'''

anchor_chapters = "        </article>'''\n\nanalytics_html"
assert anchor_chapters in src, "Nie znaleziono kotwicy końca rozdziałów"
src = src.replace(anchor_chapters, "        </article>" + extra_chapters + "'''\n\nanalytics_html")

extra_cards = '''
        <article class="analytic-card">
          <span class="badge-tag">Karta 21 • Skany #128, #130, #134–#135</span>
          <h4>Łaźnia żydowska, goździki i kradzież 500 zł (XII 1722)</h4>
          <p>Poświadczenie łaźni żydowskiej w Kraśniku, wycena funta goździków na 15 zł 15 gr oraz proces o kradzież 500 zł w dobrej monecie z komory Wulfa Mendlowicza.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 22 • Skany #127, #131–#132</span>
          <h4>Konflikt na Zarzeczu: wójt Marcin Kempa vs S. Biegaj</h4>
          <p>Sześciu świadków zatargu przy podwodach zamojskich na targu oraz wyrok rozdzielający kary pieniężne na zakrystię, kaplicę Różańcową i sąd.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 23 • Skany #139, #143–#145</span>
          <h4>Wyświecenie z miasta i publiczna pokuta na targu (I–III 1723)</h4>
          <p>Wyrok 50 plag na 4 rogach miasta i banicji dla Ewy Woźniakówny za recydywę cudzołóstwa oraz nakaz publicznego odniesienia skradzionego koła przez Wojciecha Zardzika.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 24 • Skany #145, #149–#150</span>
          <h4>Podwale przy Baszcie (9 zł) i konfrontacja więźnia G. Kempy</h4>
          <p>Intromisje ogródków Gołębiowskiego przy Baszcie i Lubinkowskiego przy winiarni Ickowej oraz protokół konfrontacji więźnia Grzegorza Kempy przed deputacją sądu.</p>
        </article>'''

anchor_cards = "        </article>'''\nmain_data_json"
assert anchor_cards in src, "Nie znaleziono kotwicy końca kart"
src = src.replace(anchor_cards, "        </article>" + extra_cards + "'''\nmain_data_json")

with open("generate_j26_html_part6_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Utworzono generate_j26_html_part6_authentic.py.")
