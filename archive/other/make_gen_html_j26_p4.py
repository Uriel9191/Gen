with open("generate_j26_html_part3_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

replacements = [
    ("main_data_j26_part3.json", "main_data_j26_part4.json"),
    ("gen_data_j26_part3.json", "gen_data_j26_part4.json"),
    ("Partie 1–3 (skany 1–75 z 835)", "Partie 1–4 (skany 1–100 z 835)"),
    (
        "Partie 1–3: skany 1–75 z 835 (metryki, okładka, fol. 1r–36v) • AP Lublin",
        "Partie 1–4: skany 1–100 z 835 (metryki, okładka, fol. 1r–48v) • AP Lublin",
    ),
    ("Rozdziały I–XII", "Rozdziały I–XVI"),
    ("Karty 1–12", "Karty 1–16"),
    ("12 kart analitycznych • 12 rozdziałów syntezy", "16 kart analitycznych • 16 rozdziałów syntezy"),
]

for old, new in replacements:
    assert old in src, f"Nie znaleziono kotwicy: {old}"
    src = src.replace(old, new)

extra_chapters = '''
        <article class="chapter-card">
          <h4>XIII. Przednówek 1720 r., nieruchomości na Piaskach i testament ustny (#77–#78, #82, #84, #90)</h4>
          <p>Skany z lata i jesieni 1720 r. dokumentują wyraźny wzrost cen zbóż przed zbiorami — w niedzielę przed św. Janem (23 VI 1720, #77) pszenica ozima miary lubelskiej osiągnęła cenę 10 fl., żyto 6 fl., a jęczmień, tatarka i owies po 5 fl. za korzec. Równolegle prowadzono liczne wyceny i transakcje nieruchomości: chałupę po Stanisławie i Annie Żyrawskich na Piaskach otaksowano na 80 złp. (#77–#78), Benedykta Szydłowskiego wprowadzono w chałupę po Janie Opatowskim według prawa magdeburskiego (#82), Józef Latorik sprzedał chałupę z ogrodem Janowi i Barbarze Nowakowiczom za 40 fl., a wdowa Marianna Petrykowska zbyła pustą chałupę za 12 złp. (#90). Szczególną wartość ma zeznanie sąsiada Jana Łukaszczyka o ustnej ostatniej woli Sobestyjana Palucha (zapis 18 fl. dla córki Maryny, #84).</p>
        </article>
        <article class="chapter-card">
          <h4>XIV. Handel jarmarczny w Bychawie, Gościeradowie i Goraju oraz incydenty w bramie (1720–1721)</h4>
          <p>Akta z drugiej połowy 1720 i jesieni 1721 r. ukazują szeroką sieć kontaktów handlowych Kraśnika z okolicznymi ośrodkami. Żydzi Jakub Gorajski i Lejzer Manela protestowali o rabunek skór baranich i królikowych na jarmarku w Bychawie (#80–#81), Chaim Hopkowicz dochodził zaginionego worka w drodze z Bychawy do Woli (#88–#90), Andrzej Satka spierał się z krawcem Janem Kordasiewiczem o zajście na jarmarku w Gościeradowie (#81–#82), a Wojciech Zardzik i Paweł Piątek zeznawali o kupcach gorajskich w Lublinie (#99–#100). Natomiast inkwizycja burmistrza Michała Żmigroda przeciw Jaśkowi Lewkowiczowi (#85–#86) odsłania kontrolę wjazdu kupców żydowskich w bramie miejskiej.</p>
        </article>
        <article class="chapter-card">
          <h4>XV. Kancelaria, spory synagogalne i dublet karty 45r w roku 1721 (#92–#95)</h4>
          <p>Na skanie #92 rozpoczynają się wpisy z roku 1721 (z powtórzonym dubletem mikrofilmowym tej samej karty na #93). Wśród nich wyróżnia się oskarżenie Żyda Wolfa Józefowicza o wyrwanie karty z aktu radzieckiego kraśnickiego i ucieczkę z pismem (#92, #94) oraz protestacja Moszka Jakubowicza przeciw starszym synagogi kraśnickiej Lejzorowi Dawidowiczowi i Pinkusowi Szymonowiczowi o bezprawne rzucenie klątwy i wywołanie w bóżnicy mimo ochrony dzierżawcy (#95).</p>
        </article>
        <article class="chapter-card">
          <h4>XVI. Dyscyplina obyczajowa, Bractwo Różańcowe i konwent kraśnicki (X–XI 1721, #96–#100)</h4>
          <p>Jesień 1721 r. przyniosła procesy o naruszenie norm religijnych i rodzinnych. Zakrystian Jakub Giziński z ramienia proboszcza konwentu kraśnickiego ks. Antoniego Zamoyskiego oskarżył bednarza Macieja Zagórskiego o znieważenie księdza i kazania bożego jakoby heretyka (w obecności świadków, m.in. rajcy Macieja Rzążewskiego i dziada szpitalnego Szymona Kaźmierskiego, #96–#98). Z kolei Tomasza Kujdę za pobicie rodzonej matki skazano na karę pokutną 2 funtów wosku do Bractwa Najświętszej Panny Różańcowej i 4 niedziele więzienia (#97).</p>
        </article>'''

anchor_chapters = "        </article>'''\n\nanalytics_html"
assert anchor_chapters in src, "Nie znaleziono kotwicy końca rozdziałów"
src = src.replace(anchor_chapters, "        </article>" + extra_chapters + "'''\n\nanalytics_html")

extra_cards = '''
        <article class="analytic-card">
          <span class="badge-tag">Karta 13 • Skany #77–#78, #82, #84, #90</span>
          <h4>Przednówek 1720 r., prawo magdeburskie i testament ustny</h4>
          <p>Skok ceny pszenicy do 10 fl. w czerwcu 1720 r., taksa chałupy Żyrawskich (80 złp.), intromisja Szydłowskiego według prawa magdeburskiego oraz zapis ustny Palucha (18 fl. dla córki Maryny).</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 14 • Skany #80–#81, #85–#86, #88–#90, #99–#100</span>
          <h4>Szlak jarmarczny: Bychawa, Gościeradów, Goraj i Lublin</h4>
          <p>Procesy o rabunki na jarmarkach i drogach handlowych regionu oraz zeznania o kontroli kupców żydowskich w bramie miejskiej Kraśnika za burmistrza Michała Żmigroda.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 15 • Skany #92–#95</span>
          <h4>Rok 1721: wyrwana karta z akt i klątwa w bóżnicy</h4>
          <p>Zidentyfikowano dublet mikrofilmowy karty 45r (#93), oskarżenie Wolfa Józefowicza o wyrwanie karty z aktu radzieckiego oraz protestację Moszka Jakubowicza o klątwę synagogalną.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 16 • Skany #96–#98</span>
          <h4>Konwent kraśnicki, ks. Antoni Zamoyski i Bractwo Różańcowe</h4>
          <p>Proces bednarza Macieja Zagórskiego o znieważenie kazania przed proboszczem ks. Antonim Zamoyskim oraz wyrok 2 funtów wosku dla Bractwa Różańcowego na Tomasza Kujdę.</p>
        </article>'''

anchor_cards = "        </article>'''\nmain_data_json"
assert anchor_cards in src, "Nie znaleziono kotwicy końca kart"
src = src.replace(anchor_cards, "        </article>" + extra_cards + "'''\nmain_data_json")

with open("generate_j26_html_part4_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Utworzono generate_j26_html_part4_authentic.py.")
