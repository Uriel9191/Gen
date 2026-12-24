with open("generate_j24_html_part4_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

replacements = [
    ("main_data_j24_part4.json", "main_data_j24_part5.json"),
    ("gen_data_j24_part4.json", "gen_data_j24_part5.json"),
    ("Partie 1–4 (skany 1–100 z 339)", "Partie 1–5 (skany 1–125 z 339)"),
    ("Partie 1–4: skany 1–100 z 339 (fol. 1r–47v + metryki) • AP Lublin", "Partie 1–5: skany 1–125 z 339 (fol. 1r–60r + metryki) • AP Lublin"),
    ("Rozdziały I–XVI", "Rozdziały I–XX"),
    ("Karty 1–16", "Karty 1–20"),
    ("16 kart analitycznych • 16 rozdziałów syntezy", "20 kart analitycznych • 20 rozdziałów syntezy"),
]

for old, new in replacements:
    assert old in src, f"Nie znaleziono ciągu: {old}"
    src = src.replace(old, new)

new_chapters = """        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XVII: Zastaw Posuniaka, donacja Zdybła na Podlesiu i poręka dla Suchodolskiego (skany 101–106)</h2>
          <div class="chapter-content">
            <p>Otwarcie Partii 5 (<code>fol. 48v–50v</code>, #101–#106) przynosi dokumenty majątkowe z końca <strong>1758 r.</strong> i początku <strong>1759 r.</strong>: zastaw niwki na Podlesiu przez niepiśmiennego <strong>Adama Posuniaka</strong> na rzecz ławnika <strong>Szymona Krzeszowskiego</strong> za <code>32 złp</code> (#101), donację z ogrodem dla młodziana <strong>Sebastyana Zdybła</strong> na <code>50 złp</code> i zakup domku na Podlesiu od braci <strong>Antoniego i Jana Bogutów</strong> za <code>130 złp</code> (wraz z dubletem mikrofilmowym karty <code>fol. 49r</code> na #102–#103, #104), reces apelacji deputata <strong>Marcina Morela</strong> (#104) oraz asekurację pod wadium <code>100 złp</code> dla podstolego owruckiego <strong>Józefa Suchodolskiego</strong> z autografami wójta <strong>Michała Ignacego Krzywickiego</strong> i burmistrza <strong>Stanisława Bryszkiewicza</strong> (#105–#106).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XVIII: Protest chłopa ze Stróży, wyrok z „żupanem” i targ o niwkę (skany 107–112)</h2>
          <div class="chapter-content">
            <p>Skany #107–#112 (<code>fol. 51r–53v</code>, luty <strong>1759 r.</strong>) dokumentują gwałtowny konflikt rodzinny pracowitego <strong>Andrzeja Flisa</strong> ze wsi Stróży przeciw mieszczaninowi <strong>Matyaszowi Frudze</strong> (#107–#108), manifestację deputata <strong>Marcina Morela</strong> przeciw dawnemu rajcy <strong>Wojciechowi Potokowiczowi</strong> (#108), wyrok więzienia „za kłódkę” dla <strong>Stanisława Węgrzyna</strong> (#109), oryginalny dekret nakazujący <strong>Antoniemu Okoniowi</strong> sprawienie pobitemu <strong>Marcinowi Skowrońskiemu</strong> nowego żupana (#109–#110) oraz zeznania rajcy <strong>Grzegorza Pilińskiego</strong> i ławnika <strong>Jana Szubartowskiego</strong> o niedoszłym kupnie niwki za <code>40–50 złp</code> i <code>2 tynfy</code> litkupu (#111–#112).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XIX: Proces kryminalny o podpalenie Budzynia i „Dekret o Spalenie” z 1689 r. (skany 113–116)</h2>
          <div class="chapter-content">
            <p>Na kartach <code>fol. 54r–55v</code> (#113–#116) zachowała się unikalna siedemnastowieczna warstwa kryminalna z <strong>1–17 marca 1689 r.</strong> Przed połączonym sądem zamkowym (administrator dóbr kraśnickich <strong>Jakub Michał Łebowski</strong>) i miejskim (wójt <strong>Maciej Janaszkowic</strong>, prokonsul <strong>Stanisław Szymański</strong>, rajca <strong>Szymon Kosiński</strong>, pisarz <strong>Franciszek Maran Opalski</strong>) poddani z Budzynia <strong>Wojciech Gajowczyk</strong> i <strong>Szymon Bartoszek</strong> oskarżyli <strong>Marynę Mazurową</strong> (secundo voto <strong>Wojciechową Tokarczykową</strong>) o umyślne podłożenie ognia w poniedziałek zapustny z zemsty za dawne wydanie jej pierwszego męża <strong>Stanisława Mazura</strong>. Wobec niepełnego dowodu (<em>semi-plena probatio</em>) sąd wydał <em>Dekret o Spalenie</em> skazujący obwinioną na tortury (<em>ad extraordinarias quaestiones</em>) z zastrzeżeniem łaski dla Pani Dobrodziejki (#116).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XX: Spory obyczajowe w winiarni, spadek Chmarowiczowej i ukrop w karczmie Dawida (skany 117–125)</h2>
          <div class="chapter-content">
            <p>Zamykająca Partię 5 sekwencja (#117–#125, <code>fol. 56r–60r</code>) obejmuje akta z lat <strong>1755–1756</strong>: inkwizycję mistrza malarskiego <strong>Józefa</strong> przeciw żonie <strong>Stanisława Bryszkiewicza</strong> z zeznaniami winiarza <strong>Tomasza Łukasika</strong> o bójce kobiet w winiarni (#117–#119), inkwizycję <strong>Marcina Morela</strong> przeciw wójtowi <strong>Szymonowi Marszałkowskiemu</strong> z udziałem rajcy <strong>Antoniego Petrykowskiego</strong> (#119–#120), zeznania <strong>Wawrzyńca Jardzyka</strong>, <strong>Mikołaja Bączyka</strong>, <strong>Grzegorza Pilaszkiewicza</strong> i <strong>Jakuba Rozmarynowskiego</strong> o ostatniej woli <strong>Marianny Chmarowiczowej</strong> przekazującej sad i chałupę Morelowi (#121–#122, #125) oraz głośną sprawę oparzenia wrzącym ukropem karczmarza żydowskiego <strong>Dawida Majerowicza</strong> przez <strong>Jana Raka</strong> z Budzynia przy pożyczce <code>6 groszy</code> na piwo dla młynarza grobelnego <strong>Jakuba Siedleckiego</strong> (#123–#124).</p>
          </div>
        </article>'''"""

old_chapters_end = "        </article>'''\n\nanalytics_html"
assert old_chapters_end in src, "Nie znaleziono końca rozdziałów syntezy"
src = src.replace(old_chapters_end, new_chapters + "\n\nanalytics_html", 1)

new_cards = """        </article>
        <article class="analytic-card">
          <h2 class="card-title">🏠 17. Zastawy na Podlesiu i dublet fol. 49r (#101–#106)</h2>
          <div class="card-content">
            <p>Zastaw niwki <strong>Adama Posuniaka</strong> za <code>32 złp</code> (#101), zakup domku na Podlesiu przez <strong>Sebastyana Zdybła</strong> za <code>130 złp</code> (#102–#104, z dubletem mikrofilmowym <code>fol. 49r</code> na #102–#103) oraz poręka <code>100 złp</code> dla podstolego owruckiego <strong>Józefa Suchodolskiego</strong> (#105–#106).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🧥 18. Kara „sprawienia żupana” i litkup za niwkę (#107–#112)</h2>
          <div class="card-content">
            <p>Wyrok nakazujący <strong>Antoniemu Okoniowi</strong> sprawienie pobitemu <strong>Marcinowi Skowrońskiemu</strong> nowego żupana obok kary <code>7 grzywien</code> i więzienia „za kłódkę” (#109–#110) oraz relacja z targu o niwkę za <code>40–50 złp</code> i <code>2 tynfy</code> litkupu (#111–#112).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🔥 19. XVII-wieczny „Dekret o Spalenie” i tortury w procesie Budzynia (1689, #113–#116)</h2>
          <div class="card-content">
            <p>Połączony sąd zamkowy administratora <strong>Jakuba Michała Łebowskiego</strong> i miejski wójta <strong>Macieja Janaszkowica</strong> skazał w marcu 1689 r. <strong>Marynę Mazurową</strong> na tortury (<em>ad extraordinarias quaestiones</em>) w procesie o podpalenie wsi Budzyń (#113–#116).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🍺 20. Winiarnia kraśnicka, spadek Chmarowiczowej i ukrop w karczmie Dawida (#117–#125)</h2>
          <div class="card-content">
            <p>Akta z 1755–1756 r. odsłaniają realia kraśnickiej winiarni (#117–#119), procedurę zapisu dożywocia i pogrzebu chrześcijańskiego po <strong>Mariannie Chmarowiczowej</strong> (#121–#122, #125) oraz awanturę u karczmarza <strong>Dawida Majerowicza</strong> z udziałem młynarza grobelnego (#123–#124).</p>
          </div>
        </article>'''"""

old_cards_end = "        </article>'''\nmain_data_json"
assert old_cards_end in src, "Nie znaleziono końca kart analitycznych"
src = src.replace(old_cards_end, new_cards + "\nmain_data_json", 1)

with open("generate_j24_html_part5_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Utworzono generate_j24_html_part5_authentic.py")
