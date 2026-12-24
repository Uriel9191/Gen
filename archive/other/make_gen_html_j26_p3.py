with open("generate_j26_html_part2_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

replacements = [
    ("main_data_j26_part2.json", "main_data_j26_part3.json"),
    ("gen_data_j26_part2.json", "gen_data_j26_part3.json"),
    ("Partie 1–2 (skany 1–50 z 835)", "Partie 1–3 (skany 1–75 z 835)"),
    (
        "Partie 1–2: skany 1–50 z 835 (metryki, okładka, fol. 1r–23v) • AP Lublin",
        "Partie 1–3: skany 1–75 z 835 (metryki, okładka, fol. 1r–36v) • AP Lublin",
    ),
    ("Rozdziały I–VIII", "Rozdziały I–XII"),
    ("Karty 1–8", "Karty 1–12"),
    ("8 kart analitycznych • 8 rozdziałów syntezy", "12 kart analitycznych • 12 rozdziałów syntezy"),
]

for old, new in replacements:
    assert old in src, f"Nie znaleziono kotwicy: {old}"
    src = src.replace(old, new)

extra_chapters = '''
        <article class="chapter-card">
          <h4>IX. Uniwersał Ordynata Zamojskiego i komisje długowe początku 1720 r. (#52, #56)</h4>
          <p>Początek 1720 r. dokumentuje bezpośrednie zarządzanie dobrami klucza kraśnickiego i bożowskiego przez Ordynację Zamojską. Na skanie #56 wpisano oryginalny uniwersał Ordynata Tomasza Józefa Zamojskiego z 15 I 1720 r. (z adnotacją o pieczęci <em>Locus Sigilli</em> i opłacie lutowego 1 fl. 21 gr), wzywający gromady obu kluczy do wywózki drzewa na staw pod folwarkiem wyżnickim. Równolegle na skanie #52 zachowała się oblata aresztu pieniędzy J.P. Szymona Bojskiego z komisji 1719 r., wyszczególniająca wierzytelności sześciu mieszczan i Żydów (od 6 fl. dla krawca Szymona Frankiewicza po 115 fl. dla Tomasza Tokarza i 64 fl. dla Pinkusa Dawidowicza).</p>
        </article>
        <article class="chapter-card">
          <h4>X. Taksy rynkowe 1720 r., szkody majątkowe i budownictwo mieszczańskie (#57, #59, #70)</h4>
          <p>Partia 3 dostarcza wyjątkowo precyzyjnych danych cenowych z wiosny i lata 1720 r. Taksa produkcji piwno-gorzałczanej na #57 wylicza koszty surowców i robocizny do łącznej sumy 24 fl., natomiast czerwcowa i marcowa taksa zboża na Niedzielę Środopostną 10 III 1720 r. (#59) odnotowuje ceny sześciu zbóż miary lubelskiej (pszenica ozima 8 złp., jara 6–7 złp., żyto 4 złp. 15–20 gr, jęczmień 5 złp.–5 złp. 10 gr, tatarka 5 złp., owies 3 złp.).</p>
          <p>Wyceny szkód i nieruchomości uzupełnia taksa klaczy Antoniego Sajdzika zabitej drzewem w lesie (50 złp., #57–#58) oraz szczegółowa taksa chałupy i ogrodu nieboszczyka Sobestyjana Palucha na 12 fl. wraz z przybudówką Mikołaja Okonia (sienka z komorą, piec chlebowy, okna i drzwi) na 14 fl. — łącznie 26 fl. (#70).</p>
        </article>
        <article class="chapter-card">
          <h4>XI. Śledztwo w Stróży o zabójstwo Mikołaja Błaszczyka (III–IV 1720, #59, #62–#64)</h4>
          <p>Centralnym procesem kryminalnym Partii 3 jest śledztwo w sprawie śmiertelnego pobicia Mikołaja Błaszczyka. Po pośmiertnych oględzinach ciała 14 III 1720 r. przez deputację mieszczan i wójtów z Kraśnika, Wyżnicy, Gór i Podlesia oraz Rudy (#59), z woli miecznika nowogrodzkiego i ekonoma Samuela Kiersznowskiego przeprowadzono 19 IV 1720 r. we dworze w Stróży inkwizycję (#62–#64). Zeznania trzech świadków (Marcina Soboty, Sobestyjana Górnika i Piotra Misiaka) odtwarzają przebieg awantury przy gorzałce w karczmie stróskiej i wskazują Kazimierza Woźnicę jako bezpośredniego sprawcę pobicia.</p>
        </article>
        <article class="chapter-card">
          <h4>XII. Zbiorowa bójka Stróża–Klinów i obecność landwójta zamojskiego (#67–#75)</h4>
          <p>Czerwiec 1720 r. przyniósł wielowątkowy spór między mieszkańcami Klinowa i Stróży a rodziną Wawrzyńca Kozy. Zbiorowa obdukcja z 5 VI 1720 r. (#68) oraz zeznania świadków z bójki u karczmarki Marianki (#69–#70, #72) zakończyły się surowym wyrokiem sądu w Stróży (#73–#74): nałożeniem na Kozów 100 grzywien za rany, 50 grzywien na zamek oraz indywidualnych nawiązek dla Matyjasza Sołtysika, Jana Gąsiora, Wojciecha Kozła i Wojciecha Gumiennego. Ostatni skan partii (#75) dokumentuje inkwizycję landwójta zamojskiego Jana Pawła Dyby w sprawie dyfamacji jego urzędu.</p>
        </article>'''

anchor_chapters = "        </article>'''\n\nanalytics_html"
assert anchor_chapters in src, "Nie znaleziono kotwicy końca rozdziałów"
src = src.replace(anchor_chapters, "        </article>" + extra_chapters + "'''\n\nanalytics_html")

extra_cards = '''
        <article class="analytic-card">
          <span class="badge-tag">Karta 9 • Skany #52, #56</span>
          <h4>Uniwersał Ordynata i areszt komisyjny (I 1720)</h4>
          <p>Wpis uniwersału Tomasza Józefa Zamojskiego z 15 I 1720 r. o wywózce drzewa pod folwark wyżnicki oraz oblata aresztu długów Szymona Bojskiego na rzecz 6 wierzycieli.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 10 • Skany #57, #59, #70</span>
          <h4>Ceny zbóż, produkcja piwna i taksa chałupy (1720)</h4>
          <p>Marcowa taksa 6 zbóż miary lubelskiej, kalkulacja kosztów warzenia i gorzelnictwa (24 fl.) oraz szczegółowa wycena chałupy Palucha z przybudówką Mikołaja Okonia (26 fl.).</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 11 • Skany #59, #62–#64</span>
          <h4>Śledztwo kryminalne w Stróży (śmierć M. Błaszczyka)</h4>
          <p>Pełna dokumentacja oględzin pośmiertnych i zeznań trzech świadków we dworze w Stróży z woli ekonoma Samuela Kiersznowskiego w sprawie śmiertelnego pobicia przez Kazimierza Woźnicę.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 12 • Skany #67–#75</span>
          <h4>Bójka Klinów–Koza (150 grzywien kar) i landwójt Dyba</h4>
          <p>Zbiorowa obdukcja i wyrok stróski przeciw Wawrzyńcowi Kozie z synami, spory spadkowe Sadowskiego i Żyrawskiego oraz inkwizycja landwójta zamojskiego Jana Pawła Dyby.</p>
        </article>'''

anchor_cards = "        </article>'''\nmain_data_json"
assert anchor_cards in src, "Nie znaleziono kotwicy końca kart"
src = src.replace(anchor_cards, "        </article>" + extra_cards + "'''\nmain_data_json")

with open("generate_j26_html_part3_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Utworzono generate_j26_html_part3_authentic.py.")
