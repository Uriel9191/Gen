with open("generate_j24_html_part2_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

replacements = [
    ("main_data_j24_part2.json", "main_data_j24_part3.json"),
    ("gen_data_j24_part2.json", "gen_data_j24_part3.json"),
    ("Partie 1–2 (skany 1–50 z 339)", "Partie 1–3 (skany 1–75 z 339)"),
    ("Partie 1–2: skany 1–50 z 339 (fol. 1r–23v + metryki) • AP Lublin", "Partie 1–3: skany 1–75 z 339 (fol. 1r–35r + metryki) • AP Lublin"),
    ("Rozdziały I–VIII", "Rozdziały I–XII"),
    ("Karty 1–8", "Karty 1–12"),
    ("8 kart analitycznych • 8 rozdziałów syntezy", "12 kart analitycznych • 12 rozdziałów syntezy"),
]

for old, new in replacements:
    assert old in src, f"Nie znaleziono ciągu: {old}"
    src = src.replace(old, new)

new_chapters = """        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział IX: Konflikt cechu bednarskiego, chłosta i ugoda mularzy Pastuszków (skany 51–56)</h2>
          <div class="chapter-content">
            <p>Skany #51–#56 (<code>fol. 24r–26v</code>) dokumentują narastające napięcia w elicie Kraśnika we wrześniu <strong>1757 r.</strong>: starszy radca i cechmistrz bednarski <strong>Antoni Petrykowski</strong> z braćmi cechowymi <strong>Jędrzejem Marcinkiewiczem</strong> i <strong>Tomaszem Bednarzem</strong> zaprotestowali przeciw prezydentowi <strong>Łukaszowi Kruszowskiemu</strong> o zniesławienie cechu (#51–#52), a spór ławników <strong>Franciszka Barankiewicza</strong> i <strong>Szymona Kruszowskiego</strong> odesłano do Trybunału Zamojskiego (#53). Z 23–26 września 1757 r. pochodzą rękojmia niepiśmiennych <strong>Matyasza Frugi</strong> i <strong>Walentego Jorgiela</strong> (#54), wyrok chłosty miejskiej dla <strong>Wawrzyńca Posuniaka</strong> za zuchwałą kontumację (#55) oraz ugoda mularza <strong>Antoniego Pastuszka</strong> z ojcem <strong>Krzysztofem Pastuszkiem</strong> pod wadium <code>15 grzywien</code> (#56).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział X: Spory obyczajowe w ratuszu i sąsiedzka sprawa Pawłowskich (skany 57–63)</h2>
          <div class="chapter-content">
            <p>Na kartach <code>fol. 27r–30r</code> (#57–#63) zapisano protestację <strong>Antoniego Piryka</strong> przeciw <strong>Pawłowi Bieńkowi</strong> o pobicie cepami i szkody w kapuście (#57–#58), gwałtowną remanifestację ławnika <strong>Jana Szubartowskiego</strong> przeciw burmistrzowi i pisarzowi <strong>Stanisławowi Pryszkiewiczowi</strong> o publiczne obelgi jego małżonki (#59–#60) oraz inkwizycje w sprawie kłótni w ogrodzie między teściową <strong>Krzysztofową Pawłowską</strong> a synową <strong>Antoniową Pawłowską</strong> o marchew i trawę dla krów (zeznania <strong>Józefa Czaplińskiego</strong>, <strong>Apolonii Kwiatkowskiej</strong> i <strong>Katarzyny Czaplińskiej</strong>, #61–#63).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XI: Sąd kahalny w sprawie dukatów z Włostowic i proces o roje pszczół (skany 64–70)</h2>
          <div class="chapter-content">
            <p>Wyjątkową wartość źródłową ma protestacja z października 1757 r. (#64–#65) złożona przez arendarzy żydowskich z dóbr ks. Czartoryskiego: <strong>Lewka Iruckowicza</strong> z Włostowic, <strong>Kalmana Ardana</strong> z Wólki Brzosteckiej i <strong>Josia Jurowicza</strong> przeciwko kraśniczaninowi <strong>Majerowi Chaponowiczowi</strong> o przechowywanie skradzionych <code>16 czerwonych złotych</code> — dokument poświadcza współdziałanie sądu <strong>Starszych Kahalnych Kraśnika</strong> z sądem miejskim. Skany #66–#70 przynoszą natomiast głośny proces <strong>Józefa Pyszki</strong> przeciw <strong>Antoniemu Wilczyńskiemu</strong> o dwa roje pszczół (z apelacją do Trybunału Zamojskiego i dubletem mikrofilmowym karty <code>fol. 33r</code> na skanach #69–#70).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XII: Kontrole przeciwpożarowe i pomówienie wójta o diabły (skany 71–75)</h2>
          <div class="chapter-content">
            <p>Ostatnia sekwencja Partii 3 (#71–#75, w tym dublet mikrofilmowy karty <code>fol. 33v</code> na #71–#72) obejmuje obdukcję małoletniego syna cechmistrza <strong>Antoniego Okonia</strong> pobitego kijem przez <strong>Jakuba Wróbla</strong> (#71), spory w cechu szewskim między <strong>Kazimierzem Młynarskim</strong> a <strong>Szymonem Kruszowskim</strong> (#71–#73), urzędowe wizje zdezelowanych i grożących pożarem domków po <strong>Janie Bogucie</strong> i <strong>Aleksandrze Bujarskim</strong> z 20 X 1757 r. (#74) oraz manifestację wójta <strong>Michała Krzywickiego</strong> przeciw burmistrzowi <strong>Szymonowi Kańkiewiczowi</strong> o pomówienie przed panem Chrzanowskim o „częstowanie diabłami” (#74–#75).</p>
          </div>
        </article>'''"""

old_chapters_end = "        </article>'''\n\nanalytics_html"
assert old_chapters_end in src, "Nie znaleziono końca rozdziałów syntezy"
src = src.replace(old_chapters_end, new_chapters + "\n\nanalytics_html", 1)

new_cards = """        </article>
        <article class="analytic-card">
          <h2 class="card-title">🪵 9. Spory cechów i kara chłosty za kontumację z IX 1757 r. (#51–#56)</h2>
          <div class="card-content">
            <p>Konflikt cechu bednarskiego z prezydentem <strong>Łukaszem Kruszowskim</strong> (#51–#52), wyrok chłosty miejskiej dla <strong>Wawrzyńca Posuniaka</strong> (#55) oraz ugoda mularzy <strong>Pastuszków</strong> (#56) ukazują dyscyplinę miejską w 1757 r.</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">✡️ 10. Sąd Starszych Kahalnych Kraśnika i arendarze z Włostowic (#64–#65)</h2>
          <div class="card-content">
            <p>Sprawa o skradzione <code>16 dukatów</code> między arendarzami z dóbr Czartoryskich a <strong>Majerem Chaponowiczem</strong> (#64–#65) dokumentuje procedurę przysięgi w synagodze i relacje jurysdykcyjne kahału z magistratem.</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🐝 11. Prawo bartne w mieście i dublety mikrofilmowe (#66–#72)</h2>
          <div class="card-content">
            <p>Proces <strong>Józefa Pyszki</strong> o dwa roje pszczół (#66–#69) zakończył się apelacją do Trybunału Zamojskiego, a audyt kodykologiczny ujawnił dwa kolejne dublety mikrofilmowe: <code>fol. 33r</code> (#69–#70) i <code>fol. 33v</code> (#71–#72).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🔥 12. Inspekcje przeciwpożarowe i pomówienie wójta o diabły (#74–#75)</h2>
          <div class="card-content">
            <p>Wizje domków bez kominów z 20 X 1757 r. (#74) ilustrują miejską prewencję pożarową, zaś manifestacja wójta <strong>Michała Krzywickiego</strong> przeciw burmistrzowi <strong>Szymonowi Kańkiewiczowi</strong> (#75) dotyczy rzadkiego zarzutu „częstowania diabłami”.</p>
          </div>
        </article>'''"""

old_cards_end = "        </article>'''\nmain_data_json"
assert old_cards_end in src, "Nie znaleziono końca kart analitycznych"
src = src.replace(old_cards_end, new_cards + "\nmain_data_json", 1)

with open("generate_j24_html_part3_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Utworzono generate_j24_html_part3_authentic.py")
