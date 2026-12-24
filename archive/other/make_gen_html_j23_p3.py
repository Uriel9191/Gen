with open("generate_j23_html_part2_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

replacements = [
    ("main_data_j23_part2.json", "main_data_j23_part3.json"),
    ("gen_data_j23_part2.json", "gen_data_j23_part3.json"),
    ("Partie 1–2 (skany 1–50 z 360)", "Partie 1–3 (skany 1–75 z 360)"),
    ("Partie 1–2: skany 1–50 z 360 (fol. 1r–23v + metryki) • AP Lublin", "Partie 1–3: skany 1–75 z 360 (fol. 1r–37r + metryki) • AP Lublin"),
    ("Rozdziały I–VIII", "Rozdziały I–XII"),
    ("Karty 1–8", "Karty 1–12"),
    ("8 kart analitycznych • 8 rozdziałów syntezy", "12 kart analitycznych • 12 rozdziałów syntezy"),
]

for old, new in replacements:
    assert old in src, f"Nie znaleziono ciągu: {old}"
    src = src.replace(old, new)

new_chapters = """        </article>
        <article class="synteza-card">
          <h3>IX. Poręczenie za zbiegłego Jana Grudniewicza i rozliczenie z Lublinem (1684)</h3>
          <p>W listopadzie i grudniu 1684 r. przed sądem wójtowskim rozegrała się sprawa długu zbiegłego Jana Grudniewicza, syna Bartłomieja Grudniewicza (#53, #55, #64). Pięciu mieszczan kraśnickich (Paweł Słomka, Wojciech Bęben [Bębenik?], Wojciech Kominkowic, Jakub Młynarczyk, Wojciech Lisiński [Łysiński?]) poręczyło spłatę 40 złp wierzycielowi z Lublina Andrzejowi Laskowskiemu [Łyskowskiemu?], ustanawiając plenipotentem rajcę Stanisława Nawrockiego, co zakończyło się kwitacją Andrzeja Szyszkowskiego (szwagra Jana Grudniewicza) z 13 grudnia 1684 r.</p>
        </article>
        <article class="synteza-card">
          <h3>X. Konflikty kredytowe i obdukcje z udziałem żydowskich mieszkańców Kraśnika (1684)</h3>
          <p>Karty fol. 25v–31v ukazują liczne spory między mieszczanami a Żydami kraśnickimi: protestacje Sebastiana Studzińskiego [Studzika?] przeciwko Markowi Chaimowi i zbiegłemu Mendlowi o zastaw za 5 złp, lichwę (2 złp i 5 tynfów) oraz pobicie kijem (#60–#63, #67), sprawę lokatora Józefa Rzeźnika u szewca Wojciecha Boczkowica (#55–#56, #64–#65), pobicie woźnego Jana Srebnickiego przez Jakuba Rzeźnika (#59) oraz obdukcję ran Jakuba Lazarowica, zięcia Marka Starego (#67).</p>
        </article>
        <article class="synteza-card">
          <h3>XI. Proces kryminalny Szymona Rygata i wyrok na Macieja Pionika (1684)</h3>
          <p>W drugiej połowie grudnia 1684 r. sąd rozpatrywał proces Szymona Rygata (syna Dymka), oskarżonego przez Wojciecha Oleśkę i jałmużnika Aleksandra o nocną kradzież zboża, chust i słoniny ze szpitala kraśnickiego (#65–#69). Rozpoznanie śladów lewego buta bez podkowy, częściowe przyznanie się i wskazanie Dziada Stanisława doprowadziły do rozważenia tortur i zatrzymania Rygata w więzieniu. Wcześniej Maciej Pionik został skazany na wosk do fary, grzywnę, przeprosiny i 4 dni wieży za zniewagę Ćwikliny (#53, #56–#57).</p>
        </article>
        <article class="synteza-card">
          <h3>XII. Śmiertelne pobicia Wawrzyńca Maja z Rzeczycy i czeladnika Jakuba oraz powrót do akt 1674 r.</h3>
          <p>Pod koniec grudnia 1684 r. na instancję proboszcza ks. Zygmunta Żelazowskiego spisano obdukcję śmiertelnie pobitego na Rynku przez szlachtę (Łowicki, Sobieszczańscy, Nagórka) poddanego Wawrzyńca Maja ze wsi Rzeczycy (#70–#71). Ponadto zachowała się skarga Maryny Szatkowej i Wojciecha Szotka oraz obdukcja śmiertelnych ran czeladnika Jakuba, zabitego siekierą przez przedmieszczanina Jakuba Łysa (#72–#74). Skan #75 (fol. 37r) cofa chronologię księgi do stycznia 1674 r. (wyderkaufy Leyby Żyda, dekrety o długi 6–7 złp).</p>
        </article>'''"""

old_chapters_end = "        </article>'''\n\nanalytics_html"
assert old_chapters_end in src, "Nie znaleziono końca rozdziałów syntezy"
src = src.replace(old_chapters_end, new_chapters + "\n\nanalytics_html", 1)

new_cards = """        </article>
        <article class="analytics-card">
          <h3>9. Poręczenia i kwitacje między Kraśnikiem a Lublinem</h3>
          <p>Sprawa Jana Grudniewicza (#53, #55, #64) dokumentuje solidarność pięciu mieszczan kraśnickich ręczących za 40 złp długu wobec wierzyciela lubelskiego oraz rolę rajców (Stanisław Nawrocki, Matyasz Pielaszkowic) w rozliczeniach pozamiejskich.</p>
        </article>
        <article class="analytics-card">
          <h3>10. Kredyt zastawny, lichwa i spory sąsiedzkie</h3>
          <p>Zeznania świadków (Sadzik, Partika, Kabak, Mandemberk) w sprawie Sebastiana Studzika (#60–#63, #67) pokazują praktykę drobnych zastawów (5 złp, kwarta gorzałki), pobierania lichwy oraz napięcia wokół zbiegłych dłużników (Mendel Żyd).</p>
        </article>
        <article class="analytics-card">
          <h3>11. Kryminalistyka i wymiar sprawiedliwości (Szymon Rygat, Łyś)</h3>
          <p>Proces Szymona Rygata (#65–#69) ujawnia wczesnonowożytną metodę śledczą (identyfikacja odcisku lewego buta bez podkowy), a sprawy Jakuba Łysa (#72–#74) oraz pobicia Wawrzyńca Maja (#70–#71) dokumentują szczegółowe obdukcje ran śmiertelnych.</p>
        </article>
        <article class="analytics-card">
          <h3>12. Skład sędziowski i chronologia księgi (1683–1684 i powrót do 1674)</h3>
          <p>Akta z jesieni i zimy 1684 r. poświadczają urząd wójta Ubalda Janaszkowica, podwojskiego Pawła Słomkowskiego, ławnika i pisarza Sebastiana Balusowica oraz woźnych Jana Srebnickiego, Marcina Pietruszy i Andrzeja Puki; na fol. 37r (#75) księga przechodzi do wpisów z 1674 r.</p>
        </article>'''"""

old_cards_end = "        </article>'''\nmain_data_json"
assert old_cards_end in src, "Nie znaleziono końca kart analitycznych"
src = src.replace(old_cards_end, new_cards + "\nmain_data_json", 1)

with open("generate_j23_html_part3_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Utworzono generate_j23_html_part3_authentic.py")
