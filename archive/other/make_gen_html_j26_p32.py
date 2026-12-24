from pathlib import Path

src = Path("/home/ubuntu/workspace/Gen/generate_j26_html_part31_authentic.py").read_text(encoding="utf-8")

replacements = [
    ("main_data_j26_part31.json", "main_data_j26_part32.json"),
    ("gen_data_j26_part31.json", "gen_data_j26_part32.json"),
    ("Partie 1–31 (skany 1–775 z 835)", "Partie 1–32 (skany 1–800 z 835)"),
    (
        "Partie 1–31: skany 1–775 z 835 (metryki, okładka, fol. 1r–380r) • AP Lublin",
        "Partie 1–32: skany 1–800 z 835 (metryki, okładka, fol. 1r–393r) • AP Lublin",
    ),
    ("Rozdziały I–CXXIV", "Rozdziały I–CXXVIII"),
    ("Karty 1–124", "Karty 1–128"),
    ("124 karty analityczne • 124 rozdziały syntezy", "128 kart analitycznych • 128 rozdziałów syntezy"),
]

for old, new in replacements:
    assert old in src, f"Brak kotwicy: {old}"
    src = src.replace(old, new)

chapters_p32 = '''
        <article id="rozdzial-125" class="chapter-card">
          <h3>Rozdział CXXV. Koniec procesu o czary, szkody w koniach i spółka handlowa z Opola (II–III 1737, #776–#784)</h3>
          <p>Początek partii zamyka zrąb akt z lutego i marca 1737 r. Na #776 zapadł wyrok w sprawie o zadanie czarostwa przeciw kotlarzowi Janowi Fissierowi: świadek <strong>Jan Skrzypek</strong> z Rzeczycy Księżej został skazany na 4 funty wosku do zakrystii i kaplicy Różańcowej oraz zakład 10 grzywien. W kolejnych dekretach (#777–#781) sąd rozpatrzył pograbienie poduszek u Berka Moszkowicza przez Kazimierza Barankowicza, okaleczenie klaczy pod Pniewem (Andrzej Rymarczyk i Sebastyan Kozaczek vs Andrzej Rymarz Piotrowczyk), rozliczenia spadkowo-pogrzebowe (Tokarczykowie, Zdybowie) oraz taksę majątku po Wojciechu Lesiu (para koni za 32 zł, wóz i sukmana siwa dla Szapsy Lewkowicza i Berka).</p>
          <p>Osobną grupę tworzą akta gospodarcze z marca 1737 r. (#781–#784): ugoda arendarzy ze Szłomą Słomowiczem na czele z młynarzem grzebiennym Jakubem przy obecności administratora <strong>Macieja Kamińskiego</strong> na 8 korcy i 2 ćwierci wymiaru chlebowego rocznie, rozliczenie handlu opolskiego (453 zł kapitału, prowizje żydowskie, łączny rachunek 857 zł 3 gr) między Benedyktem Strzałkowskim a Stanisławem Myśliwcem oraz sprzedaż 8 zagonów niwki Buczyńskiej przez burmistrza Szymona Marszałka i Małgorzatę Frankiewiczównę Szymonowi Szankiewiczowi za 24 zł.</p>
        </article>

        <article id="rozdzial-126" class="chapter-card">
          <h3>Rozdział CXXVI. Wszyta składka z lat 1728–1729: nadania gruntów, sukcesja Kwiatków i bójka u Lejbusia (#785–#791)</h3>
          <p>Od #785 (fol. 385r) księga zawiera wszytą składkę starszych akt z lat <strong>1728–1729</strong>. Otwiera ją nadanie z 1728 r. opuszczonego ogródka <em>Osietkowski</em> za furtką ku stokom i łaźni żydowskiej Dominikowi Młynarskiemu i Maryannie przez urząd złożony (Kasper Frankiewicz, wójt Wawrzyniec Pilaszkiewicz, Adam Wilczyński, Maciej Rurzyński, Andrzej Sadowski). Karty z listopada 1729 r. (#786–#787) dokumentują proces spadkowy Szymona i Pawła Kwiatków przeciw Wojciechowi Kozie o majątek po Stanisławie Kwiatku i bezpotomnie zmarłej Zofii Jardzikównie.</p>
          <p>W tej samej składce zachowały się obdukcje i inkwizycje z listopada 1729 r. (#788–#791): głośna bójka w szynku Lejbusia Boruchowicza, gdzie bracia Mikołaj i Wojciech Kawkowie oraz Mikołaj Gzymek pobili kijem Łukasza Wójcika, zeznanie Stanisława Kilianka o znieważeniu żony Antoniego Wilgockiego przez Jana Fijałkowskiego na cmentarzu przy robieniu świec brackich oraz proces między braćmi stryjecznymi Andrzejem i Janem Bogutami.</p>
        </article>

        <article id="rozdzial-127" class="chapter-card">
          <h3>Rozdział CXXVII. Długi trzydziestopięcioletnie, komplanacja Kwiatka z Kozą i otwarcie roku 1730 (XII 1729 – I 1730, #792–#795)</h3>
          <p>Grudniowe zapisy 1729 r. (#792–#794) przynoszą komplanację Łukasza Wójcika z Wojciechem Kawką, proces Kazimierza Kacimierskiego przeciw Szymonowi Truśkawce o 45 zł długu za zboże sprzed 35 lat według karty Kazimierza Żagańskiego oraz ugodę z 13 grudnia 1729 r. między Pawłem Kwiatkiem a Wojciechem Kozą (zwrot klaczy, 20 zł na Trzech Króli 1730 r., sprzętów rolniczych oraz zapis 10 zł dla syna Jędrzeja Jardzika).</p>
          <p>Na #795 (fol. 390v) po taksie trzech krów z folwarku wyżnickiego przez rzeźnika urzędowskiego Józefa Bniackiego (16 XII 1729 r.) otwiera się uroczysty nagłówek <strong>Novus Annus 1730</strong>: sprawa Lachmana Komowicza i Lejby Rędzanego z Janem Barankowiczem o 50 zł i 27 zł długu z przysięgą w bożnicy na rodał, wyrok kontumacyjny na Balcera Kacimierskiego za pobicie Michała Kępki i syna oraz początek obdukcji ran Jakuba Tokarczyka.</p>
        </article>

        <article id="rozdzial-128" class="chapter-card">
          <h3>Rozdział CXXVIII. Pożar kamienicy Wilkotarskiego i spalenie zwojów Tory, bójka na weselu oraz złoty sznurek gdański (I 1730, #796–#800)</h3>
          <p>Styczniowe akta z 1730 r. (#796–#798) rzucają unikalne światło na życie codzienne i religijne gminy żydowskiej w Kraśniku. W zeznaniach świadków pożaru domu Wilkotarskiego i Herszka Lejbusiowicza (Szymon Dudek, Andrzej Sadowicz, Franciszek Przybyłowski, strażnik miejski Wojciech Rojek i żołnierz z Otrocza Grzegorz Kasprowicz) oraz w oświadczeniach Herszka Lejbusiowicza i Zajdla Kopłowicza opisano zniszczenie w ogniu przechowywanych w domu zwojów <em>Dziesięciorga Bożego Przykazania</em> (Tory) oraz rzeczy z dwóch zamkniętych skrzyń.</p>
          <p>Końcowe skany partii (#798–#800) rejestrują awanturę na weselu u Pełki Dawidowicza, gdzie siostra Młynarka Gniewna i jej mąż młynarz grzebienny pobili podatkowego pisarza kompanii rotmistrza Abduty — Jakuba Tokarczyka (w sprawie manifestował Pan Janicki), dekret przeciw Stanisławowi Mędalowi za bezpodstawną rewizję domu Józefa Ołochowskiego oraz zeznania o przeszukaniu parobka Ignacego, u którego w kieszeni znaleziono złoty sznurek gdański.</p>
        </article>'''

cards_p32 = '''
        <div class="card">
            <div class="card-header"><span>Karta 125 • Skany #776–#784 (II–III 1737)</span><span class="tag">Czary / Handel opolski</span></div>
            <p><strong>Zakres:</strong> fol. 380v–384v. Wyrok w procesie o czary (Jan Skrzypek skazany na 4 funty wosku); proces o złamanie nogi klaczy pod Pniewem; taksa majątku po Wojciechu Lesiu (32 zł za konie); ugoda arendarzy z młynarzem Jakubem przy administratorze M. Kamińskim (8 korcy 2 ćw.); rozliczenie spółki opolskiej B. Strzałkowskiego i S. Myśliwca (857 zł 3 gr); sprzedaż zagonów niwki Buczyńskiej za 24 zł.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 126 • Skany #785–#791 (1728–XI 1729)</span><span class="tag">Wklejka 1728–1729</span></div>
            <p><strong>Zakres:</strong> fol. 385r–388v. Nadanie ogródka Osietkowski Dominikowi Młynarskiemu (1728 r.); inkwizycja i dekret o sukcesję po Stanisławie Kwiatku i Zofii Jardzikównie; bójka Łukasza Wójcika z braćmi Kawkami i M. Gzymkiem u Lejbusia Boruchowicza; znieważenie żony A. Wilgockiego na cmentarzu oraz wyrok między braćmi Bogutami.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 127 • Skany #792–#795 (XII 1729 – I 1730)</span><span class="tag">Komplanacje / Rok 1730</span></div>
            <p><strong>Zakres:</strong> fol. 389r–390v. Sprawa K. Kacimierskiego z Sz. Truśkawką o 45 zł długu sprzed 35 lat; komplanacja P. Kwiatka z W. Kozą (klacz, 20 zł, sprzęty); taksa krów z folwarku wyżnickiego przez rzeźnika J. Bniackiego; nagłówek <em>Novus Annus 1730</em> i dekret Lachmana Komowicza z Janem Barankowiczem (przysięga na rodał).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 128 • Skany #796–#800 (I 1730)</span><span class="tag">Pożar / Sznurek gdański</span></div>
            <p><strong>Zakres:</strong> fol. 391r–393r. Inkwizycja o pożar domu Wilkotarskiego i Herszka Lejbusiowicza oraz spalenie zwojów <em>Dziesięciorga Bożego Przykazania</em> (Zajdel Kopłowicz); pobicie pisarza kompanii Jakuba Tokarczyka na weselu u Pełki Dawidowicza; niesłuszna rewizja u J. Ołochowskiego; rewizja parobka Ignacego ze złotym sznurkiem gdańskim.</p>
        </div>'''

anchor_chap = "        </article>'''\n\nanalytics_html"
assert anchor_chap in src, "Brak kotwicy rozdziałów"
src = src.replace(anchor_chap, chapters_p32 + "\n" + anchor_chap, 1)

anchor_cards = "        </article>'''\nmain_data_json"
assert anchor_cards in src, "Brak kotwicy kart"
src = src.replace(anchor_cards, cards_p32 + "\n" + anchor_cards, 1)

Path("/home/ubuntu/workspace/Gen/generate_j26_html_part32_authentic.py").write_text(src, encoding="utf-8")
print("Zapisano generate_j26_html_part32_authentic.py")
