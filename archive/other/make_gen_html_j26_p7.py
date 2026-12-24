with open("generate_j26_html_part6_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

replacements = [
    ("main_data_j26_part6.json", "main_data_j26_part7.json"),
    ("gen_data_j26_part6.json", "gen_data_j26_part7.json"),
    ("Partie 1–6 (skany 1–150 z 835)", "Partie 1–7 (skany 1–175 z 835)"),
    (
        "Partie 1–6: skany 1–150 z 835 (metryki, okładka, fol. 1r–73r) • AP Lublin",
        "Partie 1–7: skany 1–175 z 835 (metryki, okładka, fol. 1r–85v) • AP Lublin",
    ),
    ("Rozdziały I–XXIV", "Rozdziały I–XXVIII"),
    ("Karty 1–24", "Karty 1–28"),
    ("24 karty analityczne • 24 rozdziały syntezy", "28 kart analitycznych • 28 rozdziałów syntezy"),
]

for old, new in replacements:
    assert old in src, f"Nie znaleziono kotwicy: {old}"
    src = src.replace(old, new)

extra_chapters = '''
        <article class="chapter-card">
          <h4>XXV. Winiarnia Marianki Szymonowiczowej, bóżnica i podział ogrodu Bogutów (III–IV 1723, #151–#155)</h4>
          <p>Wiosną 1723 r. sąd wójtowski rozstrzygał liczne spory kredytowe żydowskiej winiarki Marianki Szymonowiczowej (z Agnieszką Szymańską o odrobek długu 33 fl. w winiarni oraz z Janem Grymuzą, Jakubem Trojanowskim i Jakubem Zyskiem z nakazem przysięgi w bóżnicy na rodał, #152–#153). W kwietniu tegoż roku stryjeczni bracia Andrzej i Jan Bogutowie dokonali urzędowego podziału ogrodu Bogucińskiego po zmarłych krewnych (#154), a spór o zadanie bękarctwa wymagał aż kwerendy metrykalnej (#162–#163).</p>
        </article>
        <article class="chapter-card">
          <h4>XXVI. Cech szewski w Bramie Krakowskiej i inwestycje miejskie rezydencji (IV–V 1723, #156–#163)</h4>
          <p>Głośny proces Szymona Dudkowskiego przeciw cechmistrzowi szewskiemu Mikołajowi Okuniowi o zniewagę i poniewieranie tablicy po Żydach w karczmie zakończył się skazaniem cechmistrzów na 3 dni więzienia w Bramie Krakowskiej i 6 grzywien (#156–#157). Bezcenny protokół przekazania rezydencji z 25 V 1723 r. przez Jakuba Gizińskiego Wawrzyńcowi Plaszczykowi (#163) dokumentuje stan miejskich prac obronnych: wzniesienie parkanu od drogi Rzeczyckiej aż po Basztę Bażynową, rozpoczęcie naprawy drogi za Bramą Krakowską oraz renowację bębna miejskiego za rezydencji Szymona Jankiewicza.</p>
        </article>
        <article class="chapter-card">
          <h4>XXVII. Sprawy kryminalne lata 1723 r.: kanonik Chrapowski i szlachcic Wesołowski (VI–VII 1723, #164–#172)</h4>
          <p>Lato 1723 r. przyniosło dramatyczne obdukcje i inkwizycje. W obdukcji z 15 VI 1723 r. (#166) opisano porąbanie siekierą żydowskiego garncarza Rubinka Moskowicza przez kanonika regularnego kraśnickiego ks. Piotra Chrapowskiego w obecności deputata starostwa Adama Sokołowicza. W lipcu natomiast szczegółowe zeznania czterech świadków (#170–#172) ujawniły burdę szlachcica Wesołowskiego pod mydlarnią wójtowską, gdzie pobił syna wójtowego żelazną szyną z zapasa, a następnie w karczmie Boruchowej Herszkowiczowej ranił gospodynię pałaszem i targał za brodę jej syna Josia.</p>
        </article>
        <article class="chapter-card">
          <h4>XXVIII. Targi Śródopostne 1722–1723 i spory majątkowe lipca 1723 r. (#173–#175)</h4>
          <p>Na karcie 85r (#174) zachowało się unikalne zestawienie cen rynkowych zbóż („Targi Śródopostne in Anno 1722” oraz „Item in Anno 1723”), pozwalające porównać drożyznę pszenicy ozimej (wzrost z 4 fl. 12 gr do 4 fl. 18 gr), żyta (z 2 fl. 20 gr do 3 fl.), grochu (z 3 fl. 14 gr do 4 fl.) i owsa (z 1 fl. 10 gr do 1 fl. 20 gr). Ostatnie karty partii zamykają spory obyczajowo-gospodarcze: wycena zagryzionych przez świnię indyków Moszka Rubinka (#173), groźby podpalenia w sporze o arendę (#174) oraz kwitacja z roli Troyczakowskiej wartości 114 fl. (#175).</p>
        </article>'''

anchor_chap = "        </article>'''\n\nanalytics_html"
assert anchor_chap in src, "Nie znaleziono kotwicy końca rozdziałów"
src = src.replace(anchor_chap, "        </article>" + extra_chapters + "'''\n\nanalytics_html")

extra_cards = '''
        <article class="analytic-card">
          <span class="badge-tag">Karta 25 • Skany #151–#155</span>
          <h4>Winiarnia Marianki Szymonowiczowej i podział ogrodu Bogutów</h4>
          <p>Nakaz odrobienia długu w winiarni żydowskiej, przysięga w bóżnicy na rodał, taksa półłanku na Krzyżule (140 fl.) i dział ogrodu Bogucińskiego.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 26 • Skany #157, #162–#163</span>
          <h4>Więzienie w Bramie Krakowskiej i Baszta Bażynowa</h4>
          <p>Skazanie cechmistrzów szewskich na więzienie w Bramie Krakowskiej oraz protokół budowy parkanu do Baszty Bażynowej i naprawy bębna miejskiego.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 27 • Skany #166, #170–#172</span>
          <h4>Kanonik Chrapowski w garncarni i zajazd Wesołowskiego</h4>
          <p>Obdukcja ran Rubinka Moskowicza zadanych siekierą przez kanonika regularnego oraz inkwizycja o napaść szlachcica Wesołowskiego pod mydlarnią i w karczmie.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 28 • Skany #173–#175</span>
          <h4>Targi Śródopostne 1722–1723 i taksa roli Troyczakowskiej</h4>
          <p>Porównawcza tabela cen 6 gatunków zbóż na targach śródopostnych w Kraśniku (1722–1723) oraz kwitacja z roli Troyczakowskiej (114 fl.).</p>
        </article>'''

anchor_cards = "        </article>'''\nmain_data_json"
assert anchor_cards in src, "Nie znaleziono kotwicy końca kart"
src = src.replace(anchor_cards, "        </article>" + extra_cards + "'''\nmain_data_json")

with open("generate_j26_html_part7_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Utworzono generate_j26_html_part7_authentic.py.")
