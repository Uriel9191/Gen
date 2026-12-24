with open('generate_j22_html_part3_authentic.py', 'r', encoding='utf-8') as f:
    src = f.read()

src = src.replace("main_data_j22_part3.json", "main_data_j22_part4.json")
src = src.replace("gen_data_j22_part3.json", "gen_data_j22_part4.json")
src = src.replace("Partie 1–3 (skany 1–75 z 143)", "Partie 1–4 (skany 1–100 z 143)")
src = src.replace(
    "Partie 1–3: skany 1–75 z 143 (fol. 1v–52v + metryki) • AP Lublin",
    "Partie 1–4: skany 1–100 z 143 (fol. 1v–68r + metryki) • AP Lublin"
)

monografia_p4 = """        </article>
        <article class="card" style="padding: 1.5rem;">
          <h3>XIII. Obrachunki mas spadkowych Sebastiana Szubartowskiego i Jana Frankiewicza (1802–1807)</h3>
          <p>Skany <strong>#76–#83</strong> oraz czystopis <strong>#97–#99</strong> zawierają trzy redakcje wielkiego obrachunku wójta <strong>Błażeja Chruścielewskiego</strong> z likwidacji majątku po zmarłych <strong>Sebastianie Szubartowskim</strong> i <strong>Janie Frankiewiczu</strong> (domostwo sprzedane <strong>Jakóbowi Gąsce</strong> za 4050 złp, winiarnia za 405 złp, pięć niwek, stodoła, kocioł gorzałczany i ruchomości — pełny pobór 8087 złp, czysta percepta 6480 złp 13 gr).</p>
        </article>
        <article class="card" style="padding: 1.5rem;">
          <h3>XIV. Spory opiekunów i sukcesorów: Franowski, Szwedzki i Tomasz Szubartowski (1802–1807)</h3>
          <p>Skany <strong>#84–#91</strong> dokumentują spór o zaległy kapitał i 5% prowizji za ponad 9 lat: suplikę <strong>Tomasza Szubartowskiego</strong> (31 III 1802), kontrobrachunki opiekuna <strong>Franciszka Franowskiego</strong> (28 VI 1802, powiększające wydatek do 9100 złp 23 gr i wskazujące na pogrzeb <strong>Barbary Frankiewiczowej</strong> z 17 III 1798 r.), rozliczenia z <strong>Jakóba Gąski</strong> oraz działy dla córek <strong>Drążana</strong> i dzieci <strong>Sebastiana Majewskiego</strong>.</p>
        </article>
        <article class="card" style="padding: 1.5rem;">
          <h3>XV. Rejestr polsko-hebrajski i suplika pospólstwa Kraśnika o palet furażowy (ok. 1795–1802)</h3>
          <p>Na skanie <strong>#94</strong> wójt <strong>Błażej Chruścielewski</strong> i prezydent <strong>Józef Paszkiewicz</strong> w imieniu całego pospólstwa błagają dziedzica o przejęcie przez skarb pański paletu na 54 korce owsa i 200 pudów siana wobec wydania już ponad 2000 złp na prowianty. Skan <strong>#95</strong> zawiera rzadki dwujęzyczny rejestr polsko-hebrajski wierzycieli żydowskich (349 złp), a skan <strong>#96</strong> poświadcza wypłatę 263 złp 15 gr <strong>Abramowi Herszkowiczowi</strong>.</p>
        </article>
        <article class="card" style="padding: 1.5rem;">
          <h3>XVI. Proces Maryanny z Bańków Szubartowskiej z 1792 r. i genealogia Szubartowskich</h3>
          <p>Skan <strong>#100</strong> (<em>fol. 68r</em>) przynosi kluczowy akt sądowy z 1792 r.: <strong>Maryanna z Bańków</strong>, wdowa po <strong>Janie Szubartowskim</strong> i matka <strong>Sebastiana Szubartowskiego</strong> (który w 1787 r. poślubił <strong>Barbarę z Musiów [?]</strong>), w asystencji opiekuna <strong>Franciszka Baraniewicza [Barankiewicza?]</strong> pozywa <strong>Jana i Barbarę Frankiewiczów</strong> o ruinę gospodarczą dóbr i samowolne opuszczenie miasta po jarmarku bychawskim.</p>
        </article>'''"""

analytics_p4 = """        </article>
        <article class="card" style="padding: 1.5rem;">
          <h3>13. Bilans mas spadkowych Szubartowskiego i Frankiewicza (1802–1807)</h3>
          <p>Zestawienie kolejnych redakcji obrachunków (8 IV 1802, 28 VI 1802, 16 XI 1807) pokazuje ewolucję salda <strong>Błażeja Chruścielewskiego</strong>: od 1285 złp 22,5 gr z prowizją w 1802 r. do 394 złp 9,5 gr przy uwzględnieniu dodatkowych wypłat w obecności opiekuna <strong>Franciszka Szwedzkiego</strong> w 1807 r. (#76–#83, #97–#99).</p>
        </article>
        <article class="card" style="padding: 1.5rem;">
          <h3>14. Sieć wierzycieli chrześcijańskich i żydowskich Kraśnika (poz. 1–50)</h3>
          <p>Rejestry wydatków (#77–#78, #80–#81, #92–#93, #95, #98) ujawniają dziesiątki transakcji kredytowych i zastawnych: od <strong>Symchowej Żydówki</strong> (koraliki i księgi), <strong>Berka Krawca</strong> (gorset i czapka), <strong>Leyby Arendarza Gorzeladowskiego</strong> (kapota) po <strong>Konwent Kraśnicki</strong> (210 złp) i <strong>Mikołaja Ziembę</strong> (obrazy do licytacji).</p>
        </article>
        <article class="card" style="padding: 1.5rem;">
          <h3>15. Ciężary furażowe miasta i dwujęzyczna księgowość (ok. 1795–1802)</h3>
          <p>Suplika pospólstwa (#94) dokumentuje kryzys demograficzno-majątkowy mieszczan zmuszonych do opuszczania domów i placów z powodu rekwizycji wojskowych. Dwujęzyczny wykaz polsko-hebrajski (#95) stanowi cenne świadectwo równoległego obiegu dokumentacji rachunkowej w gminie kraśnickiej.</p>
        </article>
        <article class="card" style="padding: 1.5rem;">
          <h3>16. Genealogia kręgu Szubartowskich, Bańków i Frankiewiczów (1787–1807)</h3>
          <p>Powiązanie akt z lat 1792–1807 (#76–#100) pozwala zrekonstruować trzy pokolenia rodziny: <strong>Jana Szubartowskiego</strong> i <strong>Maryannę z Bańków</strong>, ich syna <strong>Sebastiana</strong> oraz jego żonę <strong>Barbarę z Musiów [?]</strong>, a także powiązania z rodzinami <strong>Bańków</strong>, <strong>Frankiewiczów</strong>, <strong>Drążanów</strong> i <strong>Majewskich</strong>.</p>
        </article>'''"""

assert "        </article>'''\n\nanalytics_html" in src or "        </article>'''\nanalytics_html" in src, "Brak markera monografii!"
if "        </article>'''\n\nanalytics_html" in src:
    src = src.replace("        </article>'''\n\nanalytics_html", monografia_p4 + "\n\nanalytics_html", 1)
else:
    src = src.replace("        </article>'''\nanalytics_html", monografia_p4 + "\nanalytics_html", 1)

assert "        </article>'''\nmain_data_json" in src, "Brak markera analytics!"
src = src.replace("        </article>'''\nmain_data_json", analytics_p4 + "\nmain_data_json", 1)

with open('generate_j22_html_part4_authentic.py', 'w', encoding='utf-8') as f:
    f.write(src)

print("Utworzono generate_j22_html_part4_authentic.py.")
