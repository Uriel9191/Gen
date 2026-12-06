with open("generate_j26_html_part1_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

# Podmiana źródeł JSON i metadanych Partii 1 -> Partie 1–2
replacements = [
    ("main_data_j26_part1.json", "main_data_j26_part2.json"),
    ("gen_data_j26_part1.json", "gen_data_j26_part2.json"),
    ("Partia 1 (skany 1–25 z 835)", "Partie 1–2 (skany 1–50 z 835)"),
    (
        "Partia 1: skany 1–25 z 835 (metryki, okładka, fol. 1r–11r) • AP Lublin",
        "Partie 1–2: skany 1–50 z 835 (metryki, okładka, fol. 1r–23v) • AP Lublin",
    ),
    ("Rozdziały I–IV", "Rozdziały I–VIII"),
    ("Karty 1–4", "Karty 1–8"),
    ("4 karty analityczne • 4 rozdziały syntezy", "8 kart analitycznych • 8 rozdziałów syntezy"),
]

for old, new in replacements:
    assert old in src, f"Nie znaleziono kotwicy: {old}"
    src = src.replace(old, new)

extra_chapters = '''
        <article class="chapter-card">
          <h4>V. Przysięgi na rodał, synagoga kraśnicka i gospodarka miejska (1719–1720)</h4>
          <p>Skany #30–#31, #36, #38 i #49–#50 odsłaniają funkcjonowanie sądownictwa żydowskiego w Kraśniku. W sporach z mieszczanami i szlachtą (m.in. Józefem Mulikiem z Urzędowa) starsi synagogi kraśnickiej wydawali dekrety zatwierdzane przez dzierżawcę klucza kraśnickiego Andrzeja Boryszowskiego, a przysięgi składano w bóżnicy na rodał według roty saskiej (Berek Moszkowicz, Jakob Ickowicz, Icko Moszkowicz, Jakub Józefowicz z ojcem Józefem). Równolegle 18 VII 1719 r. z woli Ordynata ekonom Ordynacji Zamojskiej aresztował Rabina Synagogi Kraśnickiej w domu Błażowskiego.</p>
          <p>Życie gospodarcze miasta dokumentuje taksa zbożowa z czerwca 1719 r. (#27), w której zapisano ceny siedmiu zbóż (od owsa po 2 fl. 20 gr do pszenicy ozimej po 9 fl. 15 gr za korzec), proces szynkownika Leybusia przeciw liniarzowi Mikołajowi Klinowskiemu o zły słód i 2 półachtelki piwa (#47–#48) oraz skazanie piwowara Andrzeja Boguty za warzenie piwa w święto św. Macieja (#44).</p>
        </article>
        <article class="chapter-card">
          <h4>VI. Nieruchomości, kontrakty i sąsiedztwo przedmieść (1719)</h4>
          <p>Wśród wpisów majątkowych Partii 2 wyróżnia się sprzedaż domu z komorą i sklepu na rogu rynku przez Mariannę Saprę Lewkowiczową i Józefowiczównę Żydowi Berdowi za 400 zł (#27) oraz sprzedaż domu z chałupą i ogrodem przy drodze na Podlesie (między ogrodami Grzegorza i Tomasza Kempy) przez Andrzeja Bogutę i Jadwigę Dzikównę Reginie Soleckiej za 55 złp. (#45).</p>
          <p>Na skanie #32 zachowały się również cenne asekuracje podatkowe i dzierżawne z własnoręcznymi znakami krzyża niepiśmiennych mieszczan: Wawrzyniec Stasica powrócił na Przedmieście Piaski, zobowiązując się do ponoszenia ciężarów skarbowych i miejskich od wiosny 1720 r., a Marcin Wardęga oddał rolę na 3 lata Antoniemu Sajdzikowi.</p>
        </article>
        <article class="chapter-card">
          <h4>VII. Konflikty urzędowe, spory jarmarczne i porządek publiczny (1719)</h4>
          <p>Lato i jesień 1719 r. przyniosły napięcia między przedstawicielami władz Kraśnika i sąsiedniego Urzędowa: burmistrz urzędowski Andrzej Prusieński procesował się z Szymonem Iwanickim o pograbienie sukman na jarmarku kraśnickim (#36–#38), a w samym Kraśniku toczyły się spory między Kazimierzem Barankiewiczem, burmistrzem Kazimierzem Soleckim, Szymonem Frankiewiczem, Michałem Żmigrodem i pisarzem Mikołajem Okoniem (#30, #33, #39, #42, #47).</p>
          <p>Częste obdukcje ran i protestacje o najścia gospód (m.in. sprawa Jana Chudzika u Żyda Rubinka na #29, bójki dragonów u Żyda Józefa Janika na #39, protestacja Jana Grymuzy o 19 zł na #43) pokazują praktykę karania grzywnami na kościół św. Ducha, więzieniem oraz vadiami na naprawę murów miejskich.</p>
        </article>
        <article class="chapter-card">
          <h4>VIII. Otwarcie roku 1720 i Trybunał Miast Państwa Zamojskiego (#49–#50)</h4>
          <p>Na przełomie 1719 i 1720 r. burmistrz Szymon Frankiewicz z pisarzem Janem Kordasiewiczem przeprowadzili rewizję winnic (#48). Pierwsze karty z 1720 r. przynoszą uniwersał zwołujący Trybunał Miast Państwa Zamojskiego na 26 I 1720 r. w Zamościu (#50), spory długowe Żyda Lachmana i Rejzy z Barankiewiczami (#49–#50), zapis konia gniadego na jarmark do Biłgoraja (#49–#50) oraz zeznania z Rzeczycy Ziemiańskiej.</p>
        </article>'''

anchor_chapters = "        </article>'''\n\nanalytics_html"
assert anchor_chapters in src, "Nie znaleziono kotwicy końca rozdziałów"
src = src.replace(anchor_chapters, "        </article>" + extra_chapters + "'''\n\nanalytics_html")

extra_cards = '''
        <article class="analytic-card">
          <span class="badge-tag">Karta 5 • Skany #27, #45</span>
          <h4>Rynek nieruchomości i taksa zbóż (1719)</h4>
          <p>Dwie kluczowe transakcje nieruchomości (400 zł za dom z komorą i sklep na rogu rynku oraz 55 złp. za dom przy drodze na Podlesie) zestawiono z czerwcową taksą siedmiu gatunków zbóż na targu kraśnickim.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 6 • Skany #30–#31, #36, #49</span>
          <h4>Bóżnica kraśnicka i przysięgi na rodał</h4>
          <p>Analiza procedury przysiąg synagogalnych według roty saskiej za zgodą dzierżawcy Andrzeja Boryszowskiego oraz zapisu o areszcie Rabina Synagogi Kraśnickiej z 18 VII 1719 r.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 7 • Skany #32, #36–#48</span>
          <h4>Przedmieścia, cechy i kontakty z Urzędowem</h4>
          <p>Powrót Wawrzyńca Stasicy na Piaski, ugody rzemieślnicze (krawiec Szymon Jankiewicz i bednarz Mateusz Zagórski), proces o słód i piwo (Leybuś vs Mikołaj Klinowski) oraz spory jarmarczne z Urzędowem.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 8 • Skany #48–#50</span>
          <h4>Przełom 1719/1720 i Trybunał Zamojski</h4>
          <p>Rewizja winnic z grudnia 1719 r., uniwersał na Trybunał Miast Państwa Zamojskiego (26 I 1720) oraz sprawy kredytowe Lachmana i Rejzy przeciw podwójciemu Janowi Barankiewiczowi.</p>
        </article>'''

anchor_cards = "        </article>'''\nmain_data_json"
assert anchor_cards in src, "Nie znaleziono kotwicy końca kart"
src = src.replace(anchor_cards, "        </article>" + extra_cards + "'''\nmain_data_json")

with open("generate_j26_html_part2_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Utworzono generate_j26_html_part2_authentic.py.")
