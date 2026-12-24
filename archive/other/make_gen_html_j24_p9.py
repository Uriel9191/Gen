with open("generate_j24_html_part8_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

replacements = [
    ("main_data_j24_part8.json", "main_data_j24_part9.json"),
    ("gen_data_j24_part8.json", "gen_data_j24_part9.json"),
    ("Partie 1–8 (skany 1–200 z 339)", "Partie 1–9 (skany 1–225 z 339)"),
    ("Partie 1–8: skany 1–200 z 339 (fol. 1r–96v + metryki) • AP Lublin", "Partie 1–9: skany 1–225 z 339 (fol. 1r–108v + metryki) • AP Lublin"),
    ("Rozdziały I–XXXII", "Rozdziały I–XXXVI"),
    ("Karty 1–32", "Karty 1–36"),
    ("32 karty analityczne • 32 rozdziałów syntezy", "36 kart analitycznych • 36 rozdziałów syntezy"),
    ("32 karty analityczne • 32 rozdziały syntezy", "36 kart analitycznych • 36 rozdziałów syntezy"),
]

for old, new in replacements:
    if old in src:
        src = src.replace(old, new)

assert "main_data_j24_part9.json" in src
assert "gen_data_j24_part9.json" in src
assert "Rozdziały I–XXXVI" in src
assert "Karty 1–36" in src

new_chapters = """        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXXIII: Wielki proces rodzinny Pilaszkiewiczów i obyczajowość dziewosłębów (skany 201–211, 216–217)</h2>
          <div class="chapter-content">
            <p>Otwarcie Partii 9 (<code>fol. 97r–101v, 104r–104v</code>, 23–30 V <strong>1759 r.</strong>) zdominowane jest przez wielowątkowy proces między <strong>Wawrzyńcem Pilaszkiewiczem</strong> a jego ojcem, burmistrzem <strong>Grzegorzem Pilaszkiewiczem</strong>, z udziałem braci <strong>Stanisława</strong> i <strong>Tomasza</strong> (#202–#203, #204–#205 dublet mikrofilmowy <code>fol. 98v</code>, #206–#211, #216–#217). Złożone pod przysięgą przed Krucyfiksem zeznania <strong>Kazimierza Młynarskiego</strong> (#206–#207) i <strong>Matyasza Pruzińskiego</strong> (#209–#210) dostarczają unikatowego obrazu staropolskich dziewosłębów, zrękowin u ojca panny młodej <strong>Mateusza Kramarza</strong>, obietnic posagu (<code>12 talarów bitych</code>, ogród i suknia) oraz sporu o dokumenty rodzinne przechowywane u starszego brata <strong>Tomasza</strong> (#216–#217).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXXIV: Bójka z karabinem u Marcowicza i Łaty oraz manifestacja przeciw wójtowi Krzywickiemu (skany 211–216)</h2>
          <div class="chapter-content">
            <p>Akta z 29–30 V <strong>1759 r.</strong> (<code>fol. 101v–104r</code>) obejmują niezwykle szczegółową obdukcję ran <strong>Andrzeja Marcowicza</strong> (#211–#212) oraz kontrmanifestację jego ojczyma, winiarza <strong>Bartłomieja Łaty</strong>, o porwanie się pasierba do nabitego karabinu i wyrwanie broni (#212–#213). Wyrok z 30 V 1759 r. (#214–#216) nakłada na ojczyma karę <code>7 grzywien</code>, a na pasierba dwie Msze Święte, nakaz ustąpienia z domu przed niedzielą i przeproszenia ojczyma w urzędzie. W tym samym czasie cechmistrz szewski <strong>Kazimierz Młynarski</strong> wniósł manifestację przeciw wójtowi kraśnickiemu <strong>Michałowi Ignacemu Krzywickiemu</strong> o uderzenie i wybicie laską z ławicy (#214), a ławnik <strong>Jan Szubertowski [Szubartowski]</strong> procesował się z rajcą <strong>Stanisławem Bryszkiewiczem</strong> o chałupkę przy młynie (#213–#214).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXXV: Sprawa szlachecka o zbiega Pastusiaka i deprekacja wobec ks. Kaptarskiego (skany 217–220)</h2>
          <div class="chapter-content">
            <p>Na kartach <code>fol. 104v–106r</code> (#217–#220) zapisano przyjęcie prawa miejskiego w Kraśniku przez <strong>Grzegorza Kowalskiego [Kowalczyka]</strong> (#217), proces szlachcica <strong>Wojciecha Judnickiego</strong>, administratora włości miecznika <strong>Łazęckiego</strong>, przeciw deputatowi <strong>Marcinowi Morelowi</strong> o zbiegłego parobka <strong>Wojciecha Pastusiaka</strong>, zakończony uroczystą rotą przysięgi Morela (#218–#219), a także głośną sprawę z <strong>8 VI 1759 r.</strong> o znieważenie duchownego <strong>JMci X. Kaptarskiego</strong>, w której pozwani <strong>Antoni Okoń</strong> oraz <strong>Marcin</strong>, <strong>Antoni</strong> i <strong>Michał Posuniakowie</strong> wraz z całym magistratem złożyli uroczystą deprekację (#219).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXXVI: Podział plonu z niwki Soteckiej, plenipotencja Szlomy i sukcesja Kowalczyków (skany 220–225)</h2>
          <div class="chapter-content">
            <p>Ostatnia sekwencja Partii 9 (<code>fol. 106r–108v</code>, 11 VI <strong>1759 r.</strong>) zawiera obdukcję cieśli <strong>Szymona Bieteckiego</strong> (#220–#221), plenipotencję starozakonnego <strong>Szlomy</strong> podpisaną po hebrajsku (#221–#222), spór burmistrza <strong>Łukasza Krzeszowskiego [Kreszowskiego]</strong> z deputatem <strong>Marcinem Morelem</strong> o areszt i zbiór z <em>niwki Soteckiej</em> zakończony wyrokiem podziału plonu w stosunku <code>1:2</code> i apelacją Morela do sądów najwyższych (#220, #222–#223), zeznania w sprawie kwatery <em>Jasińskowskiej</em> sięgające pamięcią <code>60 lat</code> wstecz (#221, #223–#224) oraz uregulowanie sukcesji <em>Stasiowskiej</em> między braćmi <strong>Grzegorzem</strong> i <strong>Franciszkiem Kowalczykami</strong> a <strong>Kazimierzem Tokarskim</strong> za spłatą <code>25 zł</code> (#224–#225).</p>
          </div>
        </article>'''"""

old_chapters_end = "        </article>'''\n\nanalytics_html"
assert old_chapters_end in src, "Nie znaleziono końca rozdziałów syntezy"
src = src.replace(old_chapters_end, new_chapters + "\n\nanalytics_html", 1)

new_cards = """        </article>
        <article class="analytic-card">
          <h2 class="card-title">💍 33. Staropolskie dziewosłęby i spór Pilaszkiewiczów (#202–#211, #216–#217)</h2>
          <div class="card-content">
            <p>Zeznania <strong>Kazimierza Młynarskiego</strong> (#206–#207) i <strong>Matyasza Pruzińskiego</strong> (#209–#210) opisują zrękowiny <strong>Wawrzyńca Pilaszkiewicza</strong> u <strong>Mateusza Kramarza</strong>, obietnicę <code>12 talarów bitych</code> i dublet mikrofilmowy <code>fol. 98v</code> (#204–#205).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🔫 34. Karabin w sporze rodzinnym i protest przeciw wójtowi Krzywickiemu (#211–#216)</h2>
          <div class="card-content">
            <p>Spór pasierba <strong>Andrzeja Marcowicza</strong> z ojczymem <strong>Bartłomiejem Łatą</strong> o pobicie i nabity karabin (#211–#216) sąsiaduje z rzadką manifestacją cechmistrza <strong>Kazimierza Młynarskiego</strong> przeciw wójtowi <strong>Michałowi Ignacemu Krzywickiemu</strong> (#214).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">⚖️ 35. Zbiegły poddany miecznika Łazęckiego i deprekacja ks. Kaptarskiemu (#218–#219)</h2>
          <div class="card-content">
            <p>Uroczysta rota przysięgi <strong>Marcina Morela</strong> w sprawie zbiegłego parobka <strong>Wojciecha Pastusiaka</strong> (#218–#219) oraz zbiorowe przeproszenie <strong>ks. Kaptarskiego</strong> przez magistrat i <strong>Posuniaków</strong> (#219).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🌾 36. Podział zbioru z niwki Soteckiej (1:2), podpis hebrajski i Urzędów (#221–#225)</h2>
          <div class="card-content">
            <p>Wyrok o podziale plonu między <strong>Łukaszem Krzeszowskim</strong> a <strong>Marcinem Morelem</strong> (#222–#223), podpis hebrajski <strong>Szlomy</strong> (#221–#222) oraz darowizna ojcowizny braci <strong>Kowalczyków</strong> z udziałem mieszczan urzędowskich (#224–#225).</p>
          </div>
        </article>'''"""

old_cards_end = "        </article>'''\nmain_data_json"
assert old_cards_end in src, "Nie znaleziono końca kart analitycznych"
src = src.replace(old_cards_end, new_cards + "\nmain_data_json", 1)

with open("generate_j24_html_part9_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Utworzono generate_j24_html_part9_authentic.py")
