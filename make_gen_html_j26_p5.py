with open("generate_j26_html_part4_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

replacements = [
    ("main_data_j26_part4.json", "main_data_j26_part5.json"),
    ("gen_data_j26_part4.json", "gen_data_j26_part5.json"),
    ("Partie 1–4 (skany 1–100 z 835)", "Partie 1–5 (skany 1–125 z 835)"),
    (
        "Partie 1–4: skany 1–100 z 835 (metryki, okładka, fol. 1r–48v) • AP Lublin",
        "Partie 1–5: skany 1–125 z 835 (metryki, okładka, fol. 1r–60v) • AP Lublin",
    ),
    ("Rozdziały I–XVI", "Rozdziały I–XX"),
    ("Karty 1–16", "Karty 1–20"),
    ("16 kart analitycznych • 16 rozdziałów syntezy", "20 kart analitycznych • 20 rozdziałów syntezy"),
]

for old, new in replacements:
    assert old in src, f"Nie znaleziono kotwicy: {old}"
    src = src.replace(old, new)

extra_chapters = '''
        <article class="chapter-card">
          <h4>XVII. Wszyty fascykuł spadkowy wójta Witalisa Taraszkiewicza (1698–1699, #101–#115)</h4>
          <p>Niezwykłym odkryciem kodykologicznym Partii 5 jest zachowany między kartami z 1721 r. starszy fascykuł sądowy z lat 1698–1699 (fol. 49r–55v, z dubletem mikrofilmowym #103), dokumentujący wykonanie dekretu Trybunału Miast Państwa Zamojskiego w sprawie masy spadkowej po zmarłym wójcie kraśnickim Witalisie Taraszkiewiczu. Między córkami zmarłego — Katarzyną Nowacką (żoną podwojciego urzędowskiego Wojciecha Nowackiego) a Teresą Grzymałowską (żoną ławnika i deputata Wojciecha Grzymałowskiego) — przeprowadzono przed sądem miejskim szczegółowy spis sreber, szat, broni, bydła i zapasów zbóż.</p>
          <p>Inwentarz zawiera unikatowe dane o kulturze materialnej elity mieszczańskiej końca XVII w.: czapka sobola (18 zł), kontusz falendyszowy podbity popielicami (66 zł 20 gr), kobierce gdańskie i wrocławskie (70 zł), wyroby cynowe (200 zł) oraz darowizny naczyń gdańskich i żywego inwentarza dla Ojców Reformatów w Lublinie (#104–#106).</p>
        </article>
        <article class="chapter-card">
          <h4>XVIII. Bilans 7702 zł długów, medycyna i rachunki folwarczne (1695–1699, #107–#115)</h4>
          <p>Druga część fascykułu Taraszkiewicza (#107–#114) przedstawia pełne rozliczenie kosztów pogrzebu wójta (1439 zł), legatów pobożnych dla Kościoła Kraśnickiego (240 zł na aparaty i 200 zł dla Bractwa), Szpitala Kraśnickiego (360 zł) oraz wierzytelności wobec Kasztelanowej Lwowskiej (2400 zł za arendę), szlachty, mieszczan i Żydów (doktor z Opatowa 40 zł, żydowski doktor kraśnicki 134 zł, cyrulik żydowski 20 zł) — do łącznej sumy 7702 zł. Uzupełniają ją czteroletnie rachunki folwarczne (Percepta i Expensa za lata 1695–1698) z wyszczególnieniem zbiorów zbóż i płac czeladzi folwarcznej.</p>
        </article>
        <article class="chapter-card">
          <h4>XIX. Powrót do akt 1721–1722: rynek nieruchomości, taksa i kontrola sklepów (#116–#120)</h4>
          <p>Od skanu #116 (fol. 56r) księga powraca do głównego ciągu protokołów z lat 1721–1722. Obok spraw dyscyplinarnych (odpieczętowanie sklepu Chaima, protestacja kanonika regularnego ks. Tomasza Wiardowskiego przeciw Adamowi Sokołowiczowi, #116) odnotowano tu sprzedaż roli Kudrelowskiej Józefowi Zardzikowi za 55 złp. (#117), konsens dzierżawcy Andrzeja Boryszowskiego na sprzedaż placu Żmigrodzkiego przy Bramie Lubelskiej Samuelowi Kopłowiczowi i Chaimowi za 250 złp. (#118) oraz intromisję placu przy domu Jarosławskiego za 100 zł wraz z marcową taksą zboża z 1721 r. (żyto 2 fl. 20 gr, pszenica 6–7 fl., #119).</p>
        </article>
        <article class="chapter-card">
          <h4>XX. Cech szewski, pomiary na Zarzeczu i kontrakt cyrulika Lachmana (XI–XII 1722, #121–#125)</h4>
          <p>Końcowe karty Partii 5 dokumentują życie społeczne i zawodowe końca 1722 r.: protestację starszych cechu szewskiego Jana Grymuzy i Łukasza Wieczorkowicza przeciw Kazimierzowi Soleckiemu (#122), pomiar ról Ryczywołkowskiej i Jazorykowskiej na Zarzeczu (po 6 ćwierci) przez burmistrza Szymona Frankiewicza i ławnika Jakuba Zyska (#123), oskarżenia o czary w sporze Stanisława Zielonka z Wojciechem Zardzikiem (#121, #123), spory Babek Szpitalnych o krowę (#123–#124) oraz niezwykle ciekawy wyrok w sprawie Żyda cyrulika Lachmana Jakubowicza o 36 zł honorarium za wyleczenie nogi Wawrzyńca Pękalki (#125).</p>
        </article>'''

anchor_chapters = "        </article>'''\n\nanalytics_html"
assert anchor_chapters in src, "Nie znaleziono kotwicy końca rozdziałów"
src = src.replace(anchor_chapters, "        </article>" + extra_chapters + "'''\n\nanalytics_html")

extra_cards = '''
        <article class="analytic-card">
          <span class="badge-tag">Karta 17 • Skany #101–#106</span>
          <h4>Wszyty fascykuł z 1698 r.: spadek wójta W. Taraszkiewicza</h4>
          <p>Odkrycie starszego protokołu z 1698 r. (z dubletem #103): podział sreber, kontusza podbitego popielicami, kobierców gdańskich i darowizn dla Reformatów w Lublinie.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 18 • Skany #107–#115</span>
          <h4>Bilans 7702 zł pasywów i rachunki folwarku (1695–1699)</h4>
          <p>Pełna księgowość pośmiertna (1439 zł pogrzebu, 2400 zł długu Kasztelanowej Lwowskiej, opłaty dla doktorów z Opatowa i Kraśnika) oraz 4-letnie bilanse krescencji.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 19 • Skany #116–#120</span>
          <h4>Brama Lubelska (250 złp.) i spadek cen zboża w 1721 r.</h4>
          <p>Konsens dzierżawcy Boryszowskiego na plac Żmigrodzki, sprzedaż roli Kudrelowskiej (55 złp.) oraz marcowa taksa 1721 r. pokazująca spadek ceny żyta do 2 fl. 20 gr.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 20 • Skany #121–#125</span>
          <h4>Cech szewski, pomiary na Zarzeczu i cyrulik Lachman</h4>
          <p>Protestacja starszych cechu szewskiego, wymierzenie 6 ćwierci na Zarzeczu, proces o zarzut czarów oraz wyrok o warunkowe honorarium lekarskie (36 zł) dla cyrulika.</p>
        </article>'''

anchor_cards = "        </article>'''\nmain_data_json"
assert anchor_cards in src, "Nie znaleziono kotwicy końca kart"
src = src.replace(anchor_cards, "        </article>" + extra_cards + "'''\nmain_data_json")

with open("generate_j26_html_part5_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Utworzono generate_j26_html_part5_authentic.py.")
