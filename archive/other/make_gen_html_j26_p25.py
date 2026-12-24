from pathlib import Path

src_path = Path("/home/ubuntu/workspace/Gen/generate_j26_html_part24_authentic.py")
dst_path = Path("/home/ubuntu/workspace/Gen/generate_j26_html_part25_authentic.py")

text = src_path.read_text(encoding="utf-8")

replacements = [
    ("main_data_j26_part24.json", "main_data_j26_part25.json"),
    ("gen_data_j26_part24.json", "gen_data_j26_part25.json"),
    ("Partie 1–24 (skany 1–600 z 835)", "Partie 1–25 (skany 1–625 z 835)"),
    (
        "Partie 1–24: skany 1–600 z 835 (metryki, okładka, fol. 1r–294r) • AP Lublin",
        "Partie 1–25: skany 1–625 z 835 (metryki, okładka, fol. 1r–305v) • AP Lublin",
    ),
    ("Rozdziały I–XCVI", "Rozdziały I–C"),
    ("Karty 1–96", "Karty 1–100"),
    (
        "96 kart analitycznych • 96 rozdziałów syntezy",
        "100 kart analitycznych • 100 rozdziałów syntezy",
    ),
]

for old, new in replacements:
    assert old in text, f"Brak kotwicy: {old}"
    text = text.replace(old, new)

new_chapters = """        </article>
        <article id="rozdzial-97" class="chapter-card">
          <h3>Rozdział XCVII. Kwitacja Tyrawskiego, zrzeczenie Mendla Abramowicza i śródpostna taksa zbóż 1732 r. (#601–#607)</h3>
          <p>Otwarcie Partii 25 (<code>fol. 294v–297r</code>) rozpoczyna kwitacja z własnoręcznym podpisem Tomasza Tyrawskiego dla Ozyjasza Moszkowicza na 62 zł 15 gr oraz akt zrzeczenia się Mendla Abramowicza na rzecz braci Dawida i Jankla oraz szwagra Zelika, opatrzony podpisem hebrajskim (#601, #603; przy czym skan #602 jest dubletem mikrofilmowym karty <code>fol. 294v</code>).</p>
          <p>Na #603–#605 toczyły się spory Antoniego i Anny Nowackich z młynarzem Stanisławem Wilczyńskim (rany zadane nożem w palec) oraz Mikołaja Nowaczka z Wawrzyńcem Drąsiem o zgnojenie żyta. Na <code>fol. 296v</code> (#606) wpisano urzędową taksę <em>«Targ Śrzodopostny każdego Zboża miarą Lubelską»</em> z Niedzieli Laetare 1732 r. (pszenica 9 zł, żyto 6 zł, groch 8 zł, jęczmień 4 zł, tatarka 4 zł 10 gr, owies 2 zł 10 gr) oraz dylacje Stanisława Wolańczyka i Tomasza Trojczaka (#606–#607).</p>
        </article>
        <article id="rozdzial-98" class="chapter-card">
          <h3>Rozdział XCVIII. Dublet fol. 297v, interwencja ekonoma Samuela Wierzbowskiego i intromisja cechu kuśnierskiego (#608–#615)</h3>
          <p>Kolejna sekwencja (<code>fol. 297v–300v</code>, z dubletem mikrofilmowym <code>fol. 297v</code> na #608–#609) ukazuje intensywną działalność sądu wiosną 1732 r. Na #610 Kazimierz Barankowicz i Agnieszka Czorówna sprzedali niwkę szafrankowską Grzegorzowi Rzepce i Małgorzacie Zdybiównie za 20 zł, a na #611–#612 wdowa Niewierna Maryanka dochodziła szeregu wierzytelności (od Michała Grymuzy, sukcesorów Kazimierza Solickiego, Mikołaja Skangi i Andrzeja Zdybiowicza).</p>
          <p>Wpis #612–#613 dokumentuje protestację Esterki Boruchowej przeciw pasierbowi Leybusiowi Boruchowiczowi o złamanie dekretu ekonoma generalnego Ordynacji Zamojskiej Samuela Wierzbowskiego ze Szczebrzeszyna. Z kolei na #613 Michał i Jadwiga Posoniakowie otrzymali ogródek pod łaźnią żydowską, a na #614–#615 cech kuśnierski (z wójtem Wawrzyńcem Pilaszkiewiczem na czele) uzyskał intromisję na niwkę Pajczowską z tytułu 50 zł legowanych przez Wojciecha Łozę.</p>
        </article>
        <article id="rozdzial-99" class="chapter-card">
          <h3>Rozdział XCIX. Spory jarmarczne rzemieślników, rozliczenia Szymona Marszałka i święto św. Jana Nepomucena (#616–#620)</h3>
          <p>Na kartach <code>fol. 301r–303r</code> Benedykt Świątkowski rozliczał długi i przemyta z burmistrzem Szymonem Marszałkiem (m.in. 44 zł i 49 zł dla Pana Janickiego, #616). Wpis #618 przynosi wyjątkowy dekret jarmarczny z udziałem przyjezdnych rzemieślników — Jędrzeja Leśniowskiego z Radomyśla [lub Radomia] z synem Mateuszem oraz Józefa Okrasińskiego z Urzędowa — nakazujący zgodę przy półgarcu gorzałki i ofierze na Mszę Świętą pod wadium 15 grzywien na wszystkich jarmarkach i odpustach.</p>
          <p>Tę samą kartę zdobi nagłówek sesji z dnia św. Jana Nepomucena 1732 r. (#618). Sekwencję zamykają wyroki w sprawach Szymona Tokarskiego przeciw Kazimierzowi Pilaszkiewiczowi (#619), Stanisława Relianka przeciw Wojciechowi Jardzykowi o 30 snopów żyta oraz intromisja ogródka Pańskiego przy murze miejskim dla Hercka Eliaszowicza i Basi Lewkowiczówny za 15 zł (#620).</p>
        </article>
        <article id="rozdzial-100" class="chapter-card">
          <h3>Rozdział C. Nadanie winiarni bez wpisu w księgach wieczystych, kradzież wołu wojewodzińskiego i intromisja z rozkazu Samuela Wierzbowskiego (#621–#625)</h3>
          <p>Kończące Partię 25 karty (<code>fol. 303v–305v</code>, maj 1732 r.) zawierają bezcenne świadectwa funkcjonowania kancelarii i gospodarki miejskiej. Na #621 urząd nadał wieczyście Ickowi Mendlowiczowi i Hodyce Jarosławskiej winiarnię za furtką przy łaźni żydowskiej po Icku Jarosławskim, ponieważ mimo kwerendy w kilku księgach wieczystych nie odnaleziono wcześniejszego zapisu. Na #622 Pinkwas i Maryanka oskarżyli młynarza Stanisława Wilka i Marcina Chudzika o słód i gorzałkę.</p>
          <p>Wyjątkowe znaczenie ma inkwizycja z instancji pisarza urzędowskiego Marcina Golińskiego (#623) w sprawie zabłąkanego wołu ze stada Wojewody Kijowskiego, sprzedanego przez Jana Rodzonka i Wojciecha Jardzyka Żydowi Abramkowi. Partię wieńczy intromisja domu Eliasza Moszkowicza i Chany Ickówny za 240 zł (#625), do którego na mocy rozkazu dziedzica i ekonoma generalnego Samuela Wierzbowskiego przydano kawałek placu przy domu Chaima Ickowicza.</p>
        </article>'''

analytics_html"""

anchor_chapters = "        </article>'''\n\nanalytics_html"
assert anchor_chapters in text, "Brak kotwicy rozdziałów"
text = text.replace(anchor_chapters, new_chapters, 1)

new_cards = """        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 97. Dublety mikrofilmowe fol. 294v i fol. 297v oraz podpis hebrajski (#601–#603, #608–#609)</h3>
            <span class="badge">Kodykologia i dyplomatyka</span>
          </div>
          <p>W Partii 25 zidentyfikowano dwa dublety mikrofilmowe: skan <code>#602</code> powtarza <code>fol. 294v</code> (#601), a skan <code>#609</code> powtarza <code>fol. 297v</code> (#608). Na <code>fol. 294v</code> znajduje się autograf Tomasza Tyrawskiego, a na <code>fol. 295r</code> (#603) własnoręczny podpis Mendla Abramowicza w alfabecie hebrajskim.</p>
          <p><strong>Znaczenie badawcze:</strong> Dwujęzyczne potwierdzenia w jednej księdze miejskiej stanowią bezpośredni dowód równoprawnego honorowania podpisów hebrajskich przez urząd kraśnicki.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 98. Targ śródpostny 1732 r. miarą lubelską i stabilność cen zbóż (#606)</h3>
            <span class="badge">Gospodarka i metrologia</span>
          </div>
          <p>W Niedzielę Laetare 1732 r. (<code>fol. 296v</code>, #606) urząd zapisał cennik <em>Targu Śrzodopostnego każdego Zboża miarą Lubelską</em>: pszenica ozima i jara po 9 zł, żyto ozime i jare po 6 zł, groch po 8 zł, jęczmień po 4 zł, tatarka po 4 zł 10 gr, owies po 2 zł 10 gr.</p>
          <p><strong>Porównanie z 1728 r.:</strong> Ceny głównych zbóż (pszenica 9 zł, żyto 6 zł) utrzymały się na poziomie z 1728 r. (#546), przy lekkim spadku cen grochu (z 9 do 8 zł), jęczmienia (z 4 zł 20 gr do 4 zł) i owsa (z 3 zł do 2 zł 10 gr).</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 99. Rzemieślnicy zamiejscowi na jarmarkach i kult św. Jana Nepomucena (#618)</h3>
            <span class="badge">Handel i religijność</span>
          </div>
          <p>Dekret z <code>fol. 302r</code> (#618) rozstrzygnął spór jarmarczny między przyjezdnymi kramarzami — Jędrzejem i Mateuszem Leśniowskimi z Radomyśla [lub Radomia] oraz Józefem Okrasińskim z Urzędowa — gwarantując swobodę handlu na wszystkich jarmarkach i odpustach pod wadium 15 grzywien.</p>
          <p><strong>Nowy kult:</strong> W tym samym akcie z 1732 r. widnieje nagłówek sesji sądowej w święto św. Jana Nepomucena (kanonizowanego zaledwie trzy lata wcześniej, w 1729 r.).</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 100. Kwerenda w księgach wieczystych oraz nadzór Samuela Wierzbowskiego (#612, #621, #625)</h3>
            <span class="badge">Kancelaria i Ordynacja</span>
          </div>
          <p>Na <code>fol. 303v</code> (#621) urząd dokonał kwerendy w kilku księgach miejskich wieczystych w poszukiwaniu tytułu własności winiarni po Icku Jarosławskim, po czym nadał ją Ickowi Mendlowiczowi i Hodyce Jarosławskiej z czynszem widerkaufowym dla Michała Posoniaka.</p>
          <p><strong>Rola ekonoma generalnego:</strong> Akty #612 i #625 potwierdzają bezpośredni nadzór Samuela Wierzbowskiego, ekonoma generalnego całej Ordynacji Zamojskiej, zarówno nad dekretami kahalnymi, jak i nad przydziałem placów miejskich.</p>
        </article>'''
main_data_json"""

anchor_cards = "        </article>'''\nmain_data_json"
assert anchor_cards in text, "Brak kotwicy kart analitycznych"
text = text.replace(anchor_cards, new_cards, 1)

dst_path.write_text(text, encoding="utf-8")
print("Wygenerowano generate_j26_html_part25_authentic.py")
