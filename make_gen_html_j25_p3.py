with open("generate_j25_html_part2_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

replacements = [
    ("main_data_j25_part2.json", "main_data_j25_part3.json"),
    ("gen_data_j25_part2.json", "gen_data_j25_part3.json"),
    ("Partie 1–2 (skany 1–50 z 179)", "Partie 1–3 (skany 1–75 z 179)"),
    ("Partie 1–2: skany 1–50 z 179 (metryki, okładka, fol. 1r–22r) • AP Lublin", "Partie 1–3: skany 1–75 z 179 (metryki, okładka, fol. 1r–33v) • AP Lublin"),
    ("Rozdziały I–VIII", "Rozdziały I–XII"),
    ("Karty 1–8", "Karty 1–12"),
    ("8 kart analitycznych • 8 rozdziałów syntezy", "12 kart analitycznych • 12 rozdziałów syntezy"),
]

for old, new in replacements:
    if old in src:
        src = src.replace(old, new)

assert "main_data_j25_part3.json" in src
assert "gen_data_j25_part3.json" in src
assert "Rozdziały I–XII" in src
assert "Karty 1–12" in src

new_chapters = """        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział IX: Kwitacje lubelskie i ugoda spadkowa przyrodnich braci Wójcika i Nowaczków (skany 51–57)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 22v–25v</code> (lipiec <strong>1689 r.</strong>) otwiera kwitacja mieszczanina lubelskiego <strong>Stanisława Grzebieniowicza</strong> i jego żony <strong>Agnieszki</strong> (wdowy po <strong>Marcinie Łazowskim</strong>) (#51). Z 6 VII 1689 r. pochodzi potrójna ugoda spadkowa po zmarłej <strong>Katarzynie Kobyłowej</strong>, w ramach której bracia przyrodni <strong>Tomasz Wójcik</strong>, <strong>Jan Nowaczek</strong> i <strong>Jakub Nowaczek</strong> wzajemnie pokwitowali się z domu, chałupki i ról (#55–#56). Równolegle toczyły się spory majątkowe rodziny <strong>Wardęgów</strong> (#53, #56–#57), wyrok przeciw <strong>Szymonowi Krągowskiemu</strong> i <strong>Pawłowi Ziomeczkowi</strong> o spasienie zboża (#54) oraz sprawa <strong>Szymona Turka</strong> i <strong>Agnieszki Jurkówny</strong> przeciw <strong>Stanisławowi Taraszkowi</strong> (#57).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział X: Śledztwo budzyńskie Jana Sado, bójka z Żydem Rubinkiem i rektor szkoły (skany 58–65)</h2>
          <div class="chapter-content">
            <p>Skany #58–#65 (<code>fol. 26r–28v</code>, w tym dublety mikrofilmowe kart <code>fol. 26r</code> na #58–#59 i <code>fol. 28r</code> na #63–#64) ukazują wyrok w sprawie spadkowej sukcesorów <strong>Tomasza Lionika</strong> (#58–#59), szczegółowe śledztwo w sprawie zgubienia pieniędzy w drodze z Budzynia przez <strong>Jana Sado</strong> (zeznania <strong>Krzysztofa Sado</strong> i <strong>Stanisława Skubika</strong>, #60), obdukcję ran <strong>Szymona Paszyki</strong> (#61), bójkę <strong>Marcina Rymarczyka</strong> z Żydem <strong>Rubinkiem</strong> o jęczmień (#63–#64) oraz bezcenną wzmiankę z 29 VII 1689 r. o rektorze szkoły <strong>Wojciechu Bernatowiczu</strong> dochodzącym <code>13 zł</code> za dzwonne od <strong>Śmigłowej</strong> i zbiorowym procesie włodarzza ze Stróży <strong>Jana Badzika</strong> przeciw mieszczanom kraśnickim (#65).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XI: Obdukcje z sierpnia 1689 r., proces szlachcica z Radomyśla i kontumacje (skany 66–70)</h2>
          <div class="chapter-content">
            <p>Na kartach <code>fol. 29r–31r</code> (sierpień–wrzesień <strong>1689 r.</strong>) odnotowano obdukcje ran <strong>Mateusza Siwca</strong> pobitego przez <strong>Jana Koszyka</strong> z Budzynia oraz <strong>Macieja Lotta alias Koszyka</strong> (#66), sprawę wdowy <strong>Elżbiety Łyskówny</strong> z Batorza przeciw Żydowi <strong>Szmulowi Lejbowiczowi</strong> wraz z niewypełnionym nagłówkiem testamentu <strong>Stanisława Błaucza</strong> (#67), proces Żyda <strong>Erszka Lejbowicza</strong> przeciw szlachcicowi <strong>Taborowi</strong> z Radomyśla o kradzież koni (#68), manifestację szlachcica <strong>Pawła Morawskiego</strong> z żoną <strong>Katarzyną Dudekówną</strong> (#69) oraz dekret na <code>24 zł</code> między <strong>Jakubem Rymarczykowiczem</strong> a <strong>Marcinem Szymanowczykiem</strong> (#69–#70).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XII: Jesienne burdy jarmarczne, pojedynek szlachecki i napaść na rajcę Guckiego (skany 71–75)</h2>
          <div class="chapter-content">
            <p>Ostatnia sekwencja Partii 3 (<code>fol. 31v–33v</code>, koniec września – 7 X <strong>1689 r.</strong>) przynosi serię gwałtownych zajść z okresu jarmarków św. Michała i św. Franciszka: zeznania w sprawie <strong>Pezyka</strong> z <strong>Kępą</strong> (#71–#72), spór seniora ławników <strong>Pawła Słomkowskiego</strong> z <strong>Mateuszem Lisiem</strong> o łąkę (#72), wzajemne obdukcje szewca <strong>Sebastiana Dudkowicza</strong> i Żyda <strong>Lewka</strong> pobitych w gospodzie (#73), manifestację szlachcica <strong>Wolskiego</strong> przeciw szlachcicowi <strong>Aleksandrowi Trzcieńskiemu</strong> o zranienie szablą na jarmarku (#74), obdukcję <strong>Stanisława Deraka</strong> (#74) oraz dramatyczną protestację rajcy <strong>Grzegorza Guckiego</strong> ciężko pobitego na ulicy przez urodzonego <strong>Jana Błędowskiego</strong> (#75).</p>
          </div>
        </article>'''"""

old_chapters_end = "        </article>'''\n\nanalytics_html"
assert old_chapters_end in src, "Nie znaleziono końca rozdziałów syntezy"
src = src.replace(old_chapters_end, new_chapters + "\n\nanalytics_html", 1)

new_cards = """        </article>
        <article class="analytic-card">
          <h2 class="card-title">🤝 9. Potrójna ugoda spadkowa Wójcika i braci Nowaczków (#55–#56)</h2>
          <div class="card-content">
            <p>Przyrodni bracia <strong>Tomasz Wójcik</strong>, <strong>Jan Nowaczek</strong> i <strong>Jakub Nowaczek</strong> wzajemnie pokwitowali się przed urzędem wójtowskim ze spadku po matce <strong>Katarzynie Kobyłowej</strong> (#55–#56).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🎓 10. Rektor szkoły Wojciech Bernatowicz i gromada ze Stróży (#65)</h2>
          <div class="card-content">
            <p>Sesja z <strong>29 VII 1689 r.</strong> dokumentuje roszczenie rektora szkoły <strong>Wojciecha Bernatowicza</strong> o <code>13 zł</code> za dzwonne oraz zbiorowy pozew włodarzza <strong>Jana Badzika</strong> ze Stróży przeciw mieszczanom kraśnickim (#65).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🐎 11. Proces Żyda Erszka ze szlachcicem z Radomyśla i kontumacje (#68–#70)</h2>
          <div class="card-content">
            <p>Niewierny <strong>Erszko Lejbowicz</strong> pozwał przed sąd miejski szlachcica <strong>Tabora z Radomyśla</strong> o kradzież koni (#68), a seria kontumacji Żyda <strong>Wydora</strong> objęła kilku zadłużonych mieszczan (#69–#70).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">⚔️ 12. Pojedynek szlachecki na jarmarku i pobicie rajcy Guckiego (#73–#75)</h2>
          <div class="card-content">
            <p>Akta z początku października <strong>1689 r.</strong> odnotowują zranienie szablą szlachcica <strong>Wolskiego</strong> przez <strong>Aleksandra Trzcieńskiego</strong> (#74) oraz ciężkie pobicie rajcy <strong>Grzegorza Guckiego</strong> przez <strong>Jana Błędowskiego</strong> (#75).</p>
          </div>
        </article>'''"""

old_cards_end = "        </article>'''\nmain_data_json"
assert old_cards_end in src, "Nie znaleziono końca kart analitycznych"
src = src.replace(old_cards_end, new_cards + "\nmain_data_json", 1)

with open("generate_j25_html_part3_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Utworzono generate_j25_html_part3_authentic.py")
