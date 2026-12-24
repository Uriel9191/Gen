with open("generate_j24_html_part6_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

replacements = [
    ("main_data_j24_part6.json", "main_data_j24_part7.json"),
    ("gen_data_j24_part6.json", "gen_data_j24_part7.json"),
    ("Partie 1–6 (skany 1–150 z 339)", "Partie 1–7 (skany 1–175 z 339)"),
    ("Partie 1–6: skany 1–150 z 339 (fol. 1r–72r + metryki) • AP Lublin", "Partie 1–7: skany 1–175 z 339 (fol. 1r–85r + metryki) • AP Lublin"),
    ("Rozdziały I–XXIV", "Rozdziały I–XXVIII"),
    ("Karty 1–24", "Karty 1–28"),
    ("24 karty analityczne • 24 rozdziałów syntezy", "28 kart analitycznych • 28 rozdziałów syntezy"),
]

for old, new in replacements:
    if old not in src and old == "24 karty analityczne • 24 rozdziałów syntezy":
        old = "24 karty analityczne • 24 rozdziały syntezy"
        new = "28 kart analitycznych • 28 rozdziałów syntezy"
    assert old in src, f"Nie znaleziono ciągu: {old}"
    src = src.replace(old, new)

new_chapters = """        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXV: Konflikt Nowaka i Ćwieka z Pełkami oraz proces Majera Lewkowicza (skany 151–157)</h2>
          <div class="chapter-content">
            <p>Otwarcie Partii 7 (<code>fol. 72v–75v</code>, #151–#157) zamyka spór rodzinny <strong>Grzegorza Pilaszkiewicza</strong> z synami <strong>Tomaszem i Wawrzyńcem</strong> (#151) oraz dokumentuje wielowątkową bójkę między <strong>Mikołajem Nowakiem</strong> i <strong>Wojciechem Ćwiekiem</strong> a braćmi <strong>Łukaszem i Wojciechem Pełkami</strong> (#151–#153, #157). Na tych samych kartach zapisano sprawę starozakonnego <strong>Majera Lewkowicza</strong> przeciw <strong>Matyaszowi Syce</strong> o wybicie okna i naczyń glinianych (#152–#153), kondemnatę z prawa magdeburskiego na <strong>Antoniego Panka</strong> (<code>7+7 grzywien</code>, #155), areszt pieniędzy za wołu od poddanego <strong>Jakuba Wyrzyckiego</strong> oraz obdukcję ran <strong>Sebestyana Szweda</strong> ze wsi Urzędowa (#156–#157).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXVI: Napaść Posuniaków na cechmistrza Młynarskiego i donacje Ćwików (skany 158–165)</h2>
          <div class="chapter-content">
            <p>Skany #158–#165 (<code>fol. 76r–79v</code>) łączą protokoły z <strong>1756–1759 r.</strong>: inkwizycję <strong>Marcina Morela</strong> przeciw <strong>Walentemu Rachoniowi</strong> o wołu (#158), barwną relację o napaści <strong>Adama, Wawrzyńca i Michała Posuniaków</strong> na cechmistrza <strong>Kazimierza Młynarskiego</strong> w gospodzie i rozdarciu futra (#159, #161), donację placu <strong>Bartłomieja Łatki</strong> przy okopie kupca <strong>Haima Jakubowicza</strong> za <code>60 złp</code> (#162), sprzedaż niwki przez wdowę <strong>Zofię Ćwikową</strong> i jej dzieci na rzecz <strong>Marcina Jajczyka</strong> za <code>100 złp</code> (#162–#163) oraz spór <strong>Sebestyana Piątkowskiego</strong> z <strong>Józefem Kozą</strong> o sznur roli na stawisku (#164–#165).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXVII: Bójka z udziałem chłopów ze Stróży i Rzeczycy oraz kustosz ks. Wirner (skany 166–171)</h2>
          <div class="chapter-content">
            <p>Na kartach <code>fol. 80r–82v</code> (#166–#171) zapisano akty z <strong>1760 r.</strong>: głośną sprawę pobicia obywatela <strong>Andrzeja Bratkowskiego</strong> przez <strong>Stefana Biegaja</strong> i <strong>Szymona Franka</strong> przy tumulcie chłopów ze Stróży i Rzeczycy (#166, #171), interrogatoria kustosza Kanoników Regularnych Laterańskich ks. <strong>Smirza Wirnera</strong> oraz młodziana <strong>Jana Tokarza</strong> w sprawie <code>20 złp</code> długu po nieboszczyku Janie Tokarzu na chacie Wolakowskiej (#167–#169), spór sąsiedzki <strong>Michała Posuniaka</strong> z <strong>Szymonem Nowackim</strong> o rzucanie kamieniami (#168–#169) oraz zeznania w sprawie tenutariusza OO. Franciszkanów <strong>Walentego Zakrzewskiego</strong> (#170).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXVIII: Sukcesja lubelska oraz testament Łucji Sobeckiej i dekret Trybunału (skany 172–175)</h2>
          <div class="chapter-content">
            <p>Zamykająca Partię 7 sekwencja (#172–#175, <code>fol. 83r–85r</code>) dokumentuje sprawę sukcesyjną siostrzenicy z Lublina i pochówek <strong>Pastuszki</strong> (#172), obdukcję <strong>Macieja Reychty</strong> syna <strong>Jadwigi Dutkowskiej</strong> (#172) oraz kluczowy proces o testament zmarłej <strong>Łucji Kazimierzowej Sobeckiej</strong> (#173–#175). Sąd przywołał dawny dekret Trybunału Koronnego zakazujący mieszczanom nieuprawnionych zapisów dóbr podległych kościołowi farnemu, a z powodu braku akceptacji testamentu przez zwierzchność (<strong>Rzewuskiego</strong>) opiekę nad ciałem i długiem pogrzebowym <code>40 złp</code> wobec <strong>Wojciecha Busia</strong> przejęły siostra zmarłej <strong>Jadwiga Potokowiczowa</strong> i <strong>Szymon Szajowski</strong> (#174–#175).</p>
          </div>
        </article>'''"""

old_chapters_end = "        </article>'''\n\nanalytics_html"
assert old_chapters_end in src, "Nie znaleziono końca rozdziałów syntezy"
src = src.replace(old_chapters_end, new_chapters + "\n\nanalytics_html", 1)

new_cards = """        </article>
        <article class="analytic-card">
          <h2 class="card-title">⚖️ 25. Kontumacja z prawa magdeburskiego i sprawa Majera Lewkowicza (#152–#157)</h2>
          <div class="card-content">
            <p>Kondemnata na <strong>Antoniego Panka</strong> (<code>7+7 grzywien</code>, #155) powołuje się wprost na prawo magdeburskie, a sprawa <strong>Majera Lewkowicza</strong> (#152–#153) dokumentuje ochronę mienia żydowskich mieszkańców przed wybiciem okien i naczyń.</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🧥 26. Napaść na cechmistrza Młynarskiego i transakcje na stawisku (#159–#165)</h2>
          <div class="card-content">
            <p>Zeznania <strong>Wojciecha Stacha</strong> (#159, #161) odtwarzają bójkę braci <strong>Posuniaków</strong> z cechmistrzem <strong>Kazimierzem Młynarskim</strong>, zaś donacja <strong>Zofii Ćwikowej</strong> (#162–#163) i sprawa <strong>Sebestyana Piątkowskiego</strong> (#164–#165) naświetlają rynek niwek.</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">⛪ 27. Kustosz ks. Smircz Wirner i tenutariusz OO. Franciszkanów (#167–#170)</h2>
          <div class="card-content">
            <p>W aktach z 1760 r. występują obydwa klasztory kraśnickie: Kanonicy Regularni Laterańscy (kustosz ks. <strong>Smircz Wirner</strong>, #167) oraz dobra OO. Franciszkanów (tenutariusz <strong>Walenty Zakrzewski</strong>, #170).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">📜 28. Dekret Trybunału Koronnego i testament Łucji Sobeckiej (#173–#175)</h2>
          <div class="card-content">
            <p>Sprawa schedy po <strong>Łucji Kazimierzowej Sobeckiej</strong> (#173–#175) odsłania kontrolę zwierzchności dworskiej i Ordynacji Zamoyskiej nad ważnością testamentów mieszczańskich oraz spłatę <code>40 złp</code> długu pogrzebowego.</p>
          </div>
        </article>'''"""

old_cards_end = "        </article>'''\nmain_data_json"
assert old_cards_end in src, "Nie znaleziono końca kart analitycznych"
src = src.replace(old_cards_end, new_cards + "\nmain_data_json", 1)

with open("generate_j24_html_part7_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Utworzono generate_j24_html_part7_authentic.py")
