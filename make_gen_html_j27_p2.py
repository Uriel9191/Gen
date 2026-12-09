from pathlib import Path

src = Path("/home/ubuntu/workspace/Gen/generate_j27_html_part1_authentic.py").read_text(encoding="utf-8")

replacements = [
    ("main_data_j27_part1.json", "main_data_j27_part2.json"),
    ("gen_data_j27_part1.json", "gen_data_j27_part2.json"),
    ("Partia 1 (skany 1–25 z 157)", "Partie 1–2 (skany 1–50 z 157)"),
    (
        "Partia 1: skany 1–25 z 157 (metryki, okładka, fol. 1r–11v) • AP Lublin",
        "Partie 1–2: skany 1–50 z 157 (metryki, okładka, fol. 1r–24r) • AP Lublin",
    ),
    ("Rozdziały I–IV", "Rozdziały I–VIII"),
    ("Karty 1–4", "Karty 1–8"),
    ("4 karty analityczne • 4 rozdziały syntezy", "8 kart analityczne • 8 rozdziałów syntezy"),
]

for old, new in replacements:
    assert old in src, f"Brak kotwicy: {old}"
    src = src.replace(old, new)

chapters_p2 = '''
        <article id="rozdzial-5" class="chapter-card">
          <h3>Rozdział V. Kredyt lubelsko-kraśnicki, spory obyczajowe i najście u krawca Szmula (II–III 1701, #26–#30)</h3>
          <p>Początek Partii 2 (<code>fol. 12r–14r</code>, #26–#30) dokumentuje intensywny obrót kredytowy między kupcami żydowskimi z Lublina i Kraśnika a mieszczanami: Icek z Lublina dochodził <code>160 zł</code> od Stanisława Berkiewicza, Izrael <code>70 zł</code> i <code>130 zł</code> od Macieja Parzyki, a Szmul z Lublina długu od Szymona Krotkiego (#26, #30). Równolegle sąd rozstrzygnął głośną protestację z <strong>28 II 1701 r.</strong> Jana Damraza przeciw ludziom z Wilkołaza o najście w domu żydowskiego krawca Szmula (#28) oraz skargę Pawła i Macieja Nowaków przeciw Marynie Nowackiej i Stanisławowi Lubelskiemu o życie bez małżeństwa (#29).</p>
          <p>W tej samej grupie akt znalazły się też kontumacja Katarzyny Nowackiej na <code>14</code> grzywien z powództwa burmistrza Wojciecha Grzymałowskiego i jego żony Teresy (#27, #30), spór o warsztat tkacki Jana Tułaszka ze Stanisławem Słotą (#30) oraz egzekucja dekretu przeciw arendarzowi Pinchasowi Dawidowiczowi na rzecz Józefa Macaka (#29).</p>
        </article>
        <article id="rozdzial-6" class="chapter-card">
          <h3>Rozdział VI. Narodziny nowej fundacji sióstr Obserwantek św. Klary pod patronatem Zamoyskich (III 1701, #31–#37)</h3>
          <p>Akta z początku marca <strong>1701 r.</strong> (<code>fol. 14v–17v</code>, #31–#37) otwierają kwitacje długów (Lejbuś Markowicz kwituje Wojciecha Skibkę z <code>24 zł</code> i Pawła Kłopota z <code>15 zł</code>, #31), taksa towaru w sekwestrze Pawła Słomkowskiego na <code>30 zł</code> w domu Maryanki (#34) oraz inkwizycje i dylacje między Pawłem Kłopotem a Andrzejem Gzymkiem (#33–#34).</p>
          <p>Największą wartość historyczną mają wpisy z <strong>8 marca 1701 r.</strong> (#35–#37, <code>fol. 16v–17v</code>), dokumentujące wykup gruntów pod <strong>nową fundację klasztorną Konwentu Panien Zakonnych Reguły Obserwantek św. Klary</strong> w Kraśniku z woli podskarbinej wielkiej koronnej <strong>Anny z Gnińskich Zamoyskiej</strong> i na osobę ksieni <strong>Ludwiki Salomei Zamoyskiej</strong>: młynarz grzebienny Bartłomiej Kłak z żoną Dorotą oraz synami Tomaszem i Andrzejem sprzedali połowę półłanka roli <em>Jachowski</em> za <code>240 zł</code> (#35–#36), a Tomasz Łosiek z Maryną de gente Łopasiową rolę i ogród za rzeką na Zarzyce za <code>220 zł</code> (#36–#37).</p>
        </article>
        <article id="rozdzial-7" class="chapter-card">
          <h3>Rozdział VII. Spory przed Wielkanocą, pobicie przy młynie i chałupa na Podlesiu (III 1701, #38–#44)</h3>
          <p>Sesje z 11–14 marca <strong>1701 r.</strong> (<code>fol. 18r–21r</code>, #38–#44) przynoszą wyroki w sprawach Szypka Dawidowicza przeciw Kazimierzowi Koszykowiczowi o <code>28 zł</code> (#39), protestację z 10 III 1701 r. Żyda Cyrla przeciw budzyńskiemu młynarzowi Sobkowi o pobicie przy młynie o miarkę zboża (#40), spory o <code>4 zł</code> Matyasza Zaleskiego z Piotrem Żmindą oraz o <code>12 zł</code> na chatce na Podwalu Jana Stawińskiego z wdową Elżbietą Władyszkową (#41).</p>
          <p>Na <code>fol. 20r–20v</code> (#42–#43) Paweł Abel i Anna sprzedali grunt z chałupą na przedmieściu Podlesie (między Stanisławową Parzyczyną a Stanisławem i Szymonem Połokowiczami) Kazimierzowi Połokowiczowi i Katarzynie Łypikowej za <code>110 zł</code>, a na #44 zapisano inkwizycję Matyasza Wadziana, Marcina Kępki i Ewy Sosnkowiczowej oraz dekret Matyasza Olszyńskiego z Tomaszem Kopciem.</p>
        </article>
        <article id="rozdzial-8" class="chapter-card">
          <h3>Rozdział VIII. Konflikt Dalmaczyków z Barankowiczami, kolejny zakup dla Obserwantek i komplanacja na Górach (III 1701, #45–#50)</h3>
          <p>Końcowa grupa skanów Partii 2 (<code>fol. 21v–24r</code>, #45–#50) zamyka proces o zniesławienie wytoczony przez Wojciecha i Beatę Dalmaczyków przeciw ławnikowi Janowi Barankowiczowi, jego żonie i córce Agnieszce (z wyznaczoną rotą przysięgi oczyszczającej przed Krucyfiksem, #45–#46), a także notuje ostrą protestację rezydenta Adama Połokowicza przeciw burmistrzowi Wojciechowi Grzymałowskiemu o zniewagę na urzędzie (#46–#47).</p>
          <p>Dnia <strong>15–16 marca 1701 r.</strong> (#47–#50) młynarz Kazimierz Jasieński z Anną Olkowską sprzedali dom z placem w Kraśniku Stanisławowi i Annie Luterkom za <code>130 zł</code> (#47), Grzegorz Piotrkowski z Ewą Bogdańską sprzedali ćwierć roli ksieni Ludwice Salomei Zamoyskiej dla Obserwantek za <code>160 zł</code> (#48) — w oba nabytki urząd dokonał intromisji (#49–#50). Partię zamyka komplanacja sąsiedzka o zbiory z gruntu Widorowska na Górach zawarta w domu Jana Barankowicza przy udziale wójta Piasków Marcina Rymarczyka, Jakuba Lisa, Pawła Kępki i Jakuba Młynarczyka pod zakładem <code>14</code> grzywien (#50).</p>
        </article>'''

cards_p2 = '''
        <div class="card">
            <div class="card-header"><span>Karta 5 • Skany #26–#30 (II–III 1701)</span><span class="tag">Kredyt / Wilkołaz</span></div>
            <p><strong>Zakres:</strong> <code>fol. 12r–14r</code>. Sprawy kredytowe Żydów lubelskich Icka i Szmula (<code>160 zł</code>, <code>70 zł</code>, <code>130 zł</code>); protestacja Jana Damraza z 28 II 1701 r. przeciw ludziom z Wilkołaza o pobicie u krawca Szmula (#28); spór o warsztat tkacki (#30) oraz kontumacja Katarzyny Nowackiej na <code>14</code> grzywien (#30).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 6 • Skany #31–#37 (III 1701)</span><span class="tag">Fundacja Obserwantek</span></div>
            <p><strong>Zakres:</strong> <code>fol. 14v–17v</code>. Kwitacja Lejbusia Markowicza (#31); taksa u Maryanki na <code>30 zł</code> (#34); wykup gruntów z 8 III 1701 r. przez podskarbinę Annę Zamoyską dla ksieni Ludwiki Salomei Zamoyskiej i nowej fundacji Konwentu Obserwantek św. Klary w Kraśniku: rola Jachowski B. Kłaka (<code>240 zł</code>, #35–#36) i rola na Zarzyce T. Łosieka (<code>220 zł</code>, #36–#37).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 7 • Skany #38–#44 (III 1701)</span><span class="tag">Młyn / Podlesie</span></div>
            <p><strong>Zakres:</strong> <code>fol. 18r–21r</code>. Dekret Szypka Dawidowicza na <code>28 zł</code> (#39); protestacja Żyda Cyrla z 10 III 1701 r. przeciw młynarzowi budzyńskiemu Sobkowi o pobicie przy młynie (#40); sprzedaż chałupy na Podlesiu przez Pawła Abla Kazimierzowi Połokowiczowi za <code>110 zł</code> (#42–#43).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 8 • Skany #45–#50 (III 1701)</span><span class="tag">Intromisje / Góry</span></div>
            <p><strong>Zakres:</strong> <code>fol. 21v–24r</code>. Rota przysięgi Agnieszki Barankowiczówny (#46); sprzedaż domu K. Jasieńskiego Luterkom za <code>130 zł</code> (#47); sprzedaż ćwierci roli Grzegorza Piotrkowskiego Obserwantkom za <code>160 zł</code> (#48) z intromisjami urzędowymi (#49–#50) oraz komplanacja o grunty Widorowska na Górach (#50).</p>
        </div>'''

anchor_chap = "        </article>'''\n\nanalytics_html"
assert anchor_chap in src, "Brak kotwicy rozdziałów"
src = src.replace(anchor_chap, chapters_p2 + "\n" + anchor_chap, 1)

anchor_cards = "        </div>'''\nmain_data_json"
assert anchor_cards in src, "Brak kotwicy kart"
src = src.replace(anchor_cards, cards_p2 + "\n" + anchor_cards, 1)

Path("/home/ubuntu/workspace/Gen/generate_j27_html_part2_authentic.py").write_text(src, encoding="utf-8")
print("Zapisano generate_j27_html_part2_authentic.py")
