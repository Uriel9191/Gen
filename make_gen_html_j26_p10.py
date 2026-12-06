with open("generate_j26_html_part9_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

replacements = [
    ("main_data_j26_part9.json", "main_data_j26_part10.json"),
    ("gen_data_j26_part9.json", "gen_data_j26_part10.json"),
    ("Partie 1–9 (skany 1–225 z 835)", "Partie 1–10 (skany 1–250 z 835)"),
    (
        "Partie 1–9: skany 1–225 z 835 (metryki, okładka, fol. 1r–110v) • AP Lublin",
        "Partie 1–10: skany 1–250 z 835 (metryki, okładka, fol. 1r–123r) • AP Lublin",
    ),
    ("Rozdziały I–XXXVI", "Rozdziały I–XL"),
    ("Karty 1–36", "Karty 1–40"),
    ("36 kart analitycznych • 36 rozdziałów syntezy", "40 kart analitycznych • 40 rozdziałów syntezy"),
]

for old, new in replacements:
    assert old in src, f"Nie znaleziono kotwicy: {old}"
    src = src.replace(old, new)

extra_chapters = '''
        <article class="chapter-card">
          <h4>XXXVII. Składka styczniowa 1726 r. (cd.) i nowe migracje do Kraśnika (#226–#229)</h4>
          <p>Dokończenie składki z 29 stycznia 1726 r. (#226–#229) rejestruje podatników z Podwala, Piasku, Zarzecza oraz Gór i Podlesia. Obok licznych ulg dla pogorzelców i budujących się gospodarzy (Wojciech Zdyb, Józef Maziarczyk, Jan Raganek, Jan Bogutka) źródło notuje cenne informacje migracyjne i genealogiczne: pojawienie się na Budzyniu Kazimierza Janeczka (#226), przydomek Piotra Sorokowicza alias Kawki (#226) oraz adnotację o Grzegorzu Pycerzu na Zarzeczu, który „dopiero nastał do Kraśnika” (#228).</p>
        </article>
        <article class="chapter-card">
          <h4>XXXVIII. Pogłówne Marcowe i składka czerwcowa 1726 r. (#230–#237)</h4>
          <p>Dwukolumnowy „Regestr Pogłównego Marcowego 1726 Ano” (#230–#232) obejmuje wszystkie przedmieścia oraz wykaz ośmiu domów żydowskich zatrudniających chrześcijańskie kucharki (u Kochli, Rejzi, Berka Mularza, Feygi, Leybusia Chayki, Pinkwasa Wojciecha, Leybusia Ayzykowicza i Borucha Złukasza, #230). Z kolei składka z 29 czerwca 1726 r. za rezydencji Wawrzyńca Plaszczykiewicza (#233–#237) dokumentuje mniejsze stawki bieżące oraz kolejne straty pożarowe u Marcina Kępy i Jana Ćwieka.</p>
        </article>
        <article class="chapter-card">
          <h4>XXXIX. Kodykologia kart uszkodzonych i składka listopadowa 1726 r. (#238–#246)</h4>
          <p>W partiach kart 117–120 (#238–#245) zachowały się fizyczne uszkodzenia rękopisu (oderwane narożniki w Pogłównym Wrześniowym 1726 r. oraz w składce listopadowej za prezydencji Szymona Jankiewicza), a także dublet mikrofilmowy karty 119r (#241–#242). Mimo ubytków czytelne pozostają bezcenne glosy skarbowe: przy Kazimierzu Soleckim (#241) i Wojciechu Kozie (#245) odnotowano reklamacje „przeładowany”, wskazujące na odwołania od zbyt wysokiego wymiaru podatku.</p>
        </article>
        <article class="chapter-card">
          <h4>XL. Przejście do roku 1728: składka z 30 kwietnia 1728 r. za Jakuba Szwarga (#247–#250)</h4>
          <p>Od karty 121v (#247) księga przechodzi do roku 1728, otwierając składkę uchwaloną 30 kwietnia 1728 r. za rezydencji Jakuba Szwarga (#247–#250). W wykazie Miasta, Winiarzy, Piasku i Zarzecza utrwalono zgon Łukasza Starobracika (#248), pożar u Wojciecha Potężnego (#248) oraz intensywną falę odbudowy domów na przedmieściach (adnotacje „buduje się” m.in. przy Wawrzyńcu Lisowskim, Matyjaszu Nagórnym, Mikołaju Okuniu, Matyjaszu Tkaczu, Pawle Wiatraku i Wojciechu Bubaju).</p>
        </article>'''

anchor_chap = "        </article>'''\n\nanalytics_html"
assert anchor_chap in src, "Nie znaleziono kotwicy końca rozdziałów"
src = src.replace(anchor_chap, "        </article>" + extra_chapters + "'''\n\nanalytics_html")

extra_cards = '''
        <article class="analytic-card">
          <span class="badge-tag">Karta 37 • Skany #226–#229</span>
          <h4>Migracje 1726 r.: Grzegorz Pycerz i Budzyń</h4>
          <p>Adnotacja „dopiero nastał do Kraśnika” przy Grzegorzu Pycerzu na Zarzeczu, wzmianka o Kazimierzu Janeczku na Budzyniu i przydomek Sorokowicz alias Kawka.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 38 • Skany #230–#237</span>
          <h4>Pogłówne Marcowe i składka czerwcowa 1726 r.</h4>
          <p>Wykaz ośmiu domów żydowskich z kucharkami chrześcijańskimi (Kochla, Rejza, Feyga, Berek Mularz, Leybuś Chayka) oraz kwartalne rozliczenie z 29 VI 1726 r.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 39 • Skany #238–#246</span>
          <h4>Karty uszkodzone, dublet #241/#242 i skargi „przeładowany”</h4>
          <p>Analiza kodykologiczna oderwanych narożników fol. 117–120, identyfikacja dubletu fol. 119r oraz glosy „przeładowany” przy Soleckim i Kozie.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 40 • Skany #247–#250</span>
          <h4>Składka 30 IV 1728 r. i odbudowa Kraśnika</h4>
          <p>Przejście chronologiczne księgi do 1728 r. za rezydencji Jakuba Szwarga: zgony, pożary oraz fala odbudowy („buduje się”) w Mieście i na przedmieściach.</p>
        </article>'''

anchor_cards = "        </article>'''\nmain_data_json"
assert anchor_cards in src, "Nie znaleziono kotwicy końca kart"
src = src.replace(anchor_cards, "        </article>" + extra_cards + "'''\nmain_data_json")

with open("generate_j26_html_part10_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Utworzono generate_j26_html_part10_authentic.py.")
