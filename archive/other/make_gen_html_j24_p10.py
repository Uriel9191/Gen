with open("generate_j24_html_part9_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

replacements = [
    ("main_data_j24_part9.json", "main_data_j24_part10.json"),
    ("gen_data_j24_part9.json", "gen_data_j24_part10.json"),
    ("Partie 1–9 (skany 1–225 z 339)", "Partie 1–10 (skany 1–250 z 339)"),
    ("Partie 1–9: skany 1–225 z 339 (fol. 1r–108v + metryki) • AP Lublin", "Partie 1–10: skany 1–250 z 339 (fol. 1r–121r + metryki) • AP Lublin"),
    ("Rozdziały I–XXXVI", "Rozdziały I–XL"),
    ("Karty 1–36", "Karty 1–40"),
    ("36 kart analitycznych • 36 rozdziałów syntezy", "40 kart analitycznych • 40 rozdziałów syntezy"),
    ("36 kart analitycznych • 36 rozdziałów syntezy", "40 kart analitycznych • 40 rozdziałów syntezy"),
]

for old, new in replacements:
    if old in src:
        src = src.replace(old, new)

assert "main_data_j24_part10.json" in src
assert "gen_data_j24_part10.json" in src
assert "Rozdziały I–XL" in src
assert "Karty 1–40" in src

new_chapters = """        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXXVII: Areszty rodzinne Rachoniów z Morelem i sprzedaż browaru Irzakówny (skany 226–232)</h2>
          <div class="chapter-content">
            <p>Otwarcie Partii 10 (<code>fol. 109r–112r</code>, czerwiec <strong>1759 r.</strong>) ukazuje obdukcję <strong>Walentego Szafrańskiego</strong> przeciw cechmistrzowi <strong>Kazimierzowi Młynarskiemu</strong> (#226), kontynuację sporu <strong>Jakuba Jasińskiego</strong> z <strong>Grzegorzem Kowalczykiem</strong> o grunty <em>Stasiowskie</em> (#227, #230), areszt deputata <strong>Marcina Morela</strong> na domostwo szwagra <strong>Kazimierza Rachunia [Rachonia]</strong> (#228), sprzedaż połowy browaru przez starozakonną <strong>Chanę Irzakównę</strong> braciom <strong>Herszkowi</strong> i <strong>Szmulowi Leybusiewiczom</strong> za <code>90 zł</code> (#229) oraz wyrok <code>7 grzywien</code> na <strong>Łukasza Rymarczyka</strong> za pobicie pasierbicy <strong>Antoniego Pałki</strong> (#230–#232).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXXVIII: Instygator Zratkowski, młyny grobelne Bieteckiego i spór wójta z burmistrzem (skany 233–239)</h2>
          <div class="chapter-content">
            <p>Na kartach <code>fol. 112v–115v</code> (25–27 VI <strong>1759 r.</strong>) zapisano wyrok chroniący instygatora miejskiego <strong>Andrzeja Zratkowskiego</strong> przed dyfamacją ze strony <strong>Walentego Rachunia [Rachonia]</strong> (#233, #237) oraz wadium <code>14 grzywien</code> w sprawie tegoż z <strong>Marcinem Morelem</strong> (#236, #239). Równolegle <strong>Łukasz Pałka</strong> oskarżył młynarza grobelnego <strong>Jakuba Bieteckiego</strong> (#233–#234), starozakonna <strong>Feyga Słapianka</strong> procesowała się z dawnym rajcą <strong>Antonim Petrykowskim</strong> o naczynia browarne (#235–#236), a wójt <strong>Michał Krzywicki</strong> wniósł manifestację przeciw burmistrzowi <strong>Stanisławowi Krzeszowskiemu</strong> i <strong>Antoniemu Okoniowi</strong> (#238).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXXIX: Kotły blinowskie (79 i 45 funtów miedzi) oraz rewizja przeciwpożarowa kominów (skany 239–245)</h2>
          <div class="chapter-content">
            <p>Wpisy z końca listopada i grudnia <strong>1759 r.</strong> (<code>fol. 115v–118v</code>) przynoszą szczegółową rewizję miedzianych kotłów propinacji blinowskiej (<code>79 funtów</code> kocioł gorzałczany, <code>45 funtów</code> kocioł piwny) odebranych przez arendarza <strong>Abrachowicza Wolfa</strong> za dzierżawy skarbnika chełmskiego <strong>Brocha</strong> (#240), sprzedaż pół ćwierci pola na <em>Piaskach</em> za <code>21 zł</code> przez <strong>Annę z Tokarzów Myśliwcową</strong> (#241), spór ławnika <strong>Franciszka Jurandkiewicza</strong> z <strong>Benedyktem Kawką</strong> (#241–#242, #244) oraz unikatową rewizję przeciwpożarową kominów u <strong>Złoty</strong> i <strong>Majera Struskiego</strong> przeprowadzoną przez ławników <strong>Suliczyńskiego</strong> i <strong>Zadeta</strong> (#244).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XL: Kredyt batorski na 720 zł, dobra opata koprzywnickiego i białogłowa Ziomkowa (skany 245–250)</h2>
          <div class="chapter-content">
            <p>Ostatnia sekwencja Partii 10 (<code>fol. 118v–121r</code>) dokumentuje wyrok na <strong>Mikołaja Biegaya</strong> w sprawie czerwonego złotego (przeliczonego na <code>17 zł</code> + <code>12 zł</code> prowizji za 9 lat) dla dóbr chorążyny <strong>Łubieńskiej Wybranowskiej</strong> (#245), zeznanie <strong>Dominika Frankiewicza</strong> o spłacie trzech kart dłużnych (<code>720 zł</code>) przez <strong>Tomasza Michałka z Batorza</strong> na rzecz <strong>Szlomy Herszkowicza</strong> (#245–#246), zatarg <strong>Antoniego Bilskiego</strong> z Zakrzówka (poddany opata koprzywnickiego) z <strong>Janklem</strong> (#246–#248) oraz zeznania <strong>Tomasza</strong> i <strong>Stanisława Pilaszkiewiczów</strong> o białogłowie <strong>Ziomkowej</strong> i miarce mąki w domu burmistrza <strong>Grzegorza Pilaszkiewicza</strong> (#249–#250).</p>
          </div>
        </article>'''"""

old_chapters_end = "        </article>'''\n\nanalytics_html"
assert old_chapters_end in src, "Nie znaleziono końca rozdziałów syntezy"
src = src.replace(old_chapters_end, new_chapters + "\n\nanalytics_html", 1)

new_cards = """        </article>
        <article class="analytic-card">
          <h2 class="card-title">🍺 37. Sprzedaż browaru Chany Irzakówny i rodzina Rachoniów (#228–#229, #236)</h2>
          <div class="card-content">
            <p>Starozakonna <strong>Chana Irzakówna</strong> sprzedała połowę browaru za <code>90 zł</code> braciom <strong>Leybusiewiczom</strong> (#229), zaś spory <strong>Walentego Rachunia [Rachonia]</strong> ze szwagrem <strong>Marcinem Morelem</strong> zakończyły się wadium <code>14 grzywien</code> (#228, #236).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🔥 38. Rewizja przeciwpożarowa kominów i kotły z Blinowa (#240, #244)</h2>
          <div class="card-content">
            <p>Inwentarz kotłów blinowskich podaje wagę miedzi (<code>79</code> i <code>45 funtów</code>, #240), zaś ławnicy <strong>Suliczyński</strong> i <strong>Zadet</strong> przeprowadzili kontrolę grożących pożarem kominów u piekarza <strong>Złoty</strong> i <strong>Majera Struskiego</strong> (#244).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🪙 39. Kurs czerwonego złotego (17 zł) i skrypt batorski na 720 zł (#245–#246)</h2>
          <div class="card-content">
            <p>Dekret w sprawie dóbr chorążyny <strong>Łubieńskiej Wybranowskiej</strong> ustala wartość czerwonego złotego na <code>17 zł</code> (#245), a zeznanie <strong>Dominika Frankiewicza</strong> ujawnia rozliczenie trzech kart dłużnych na <code>720 zł</code> z Batorza (#246).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🏡 40. Dobra opata koprzywnickiego i sprawa Ziomkowej u Pilaszkiewiczów (#247–#250)</h2>
          <div class="card-content">
            <p>Zatarg poddanego z Zakrzówka <strong>Antoniego Bilskiego</strong> z <strong>Janklem</strong> (#246–#248) sąsiaduje z głośnym przesłuchaniem <strong>Tomasza</strong> i <strong>Stanisława Pilaszkiewiczów</strong> o obecność białogłowy <strong>Ziomkowej</strong> w domu ojca (#249–#250).</p>
          </div>
        </article>'''"""

old_cards_end = "        </article>'''\nmain_data_json"
assert old_cards_end in src, "Nie znaleziono końca kart analitycznych"
src = src.replace(old_cards_end, new_cards + "\nmain_data_json", 1)

with open("generate_j24_html_part10_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Utworzono generate_j24_html_part10_authentic.py")
