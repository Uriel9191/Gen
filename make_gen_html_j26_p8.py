with open("generate_j26_html_part7_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

replacements = [
    ("main_data_j26_part7.json", "main_data_j26_part8.json"),
    ("gen_data_j26_part7.json", "gen_data_j26_part8.json"),
    ("Partie 1–7 (skany 1–175 z 835)", "Partie 1–8 (skany 1–200 z 835)"),
    (
        "Partie 1–7: skany 1–175 z 835 (metryki, okładka, fol. 1r–85v) • AP Lublin",
        "Partie 1–8: skany 1–200 z 835 (metryki, okładka, fol. 1r–98r) • AP Lublin",
    ),
    ("Rozdziały I–XXVIII", "Rozdziały I–XXXII"),
    ("Karty 1–28", "Karty 1–32"),
    ("28 kart analitycznych • 28 rozdziałów syntezy", "32 karty analityczne • 32 rozdziały syntezy"),
]

for old, new in replacements:
    assert old in src, f"Nie znaleziono kotwicy: {old}"
    src = src.replace(old, new)

extra_chapters = '''
        <article class="chapter-card">
          <h4>XXIX. Inwestycje miejskie jesieni 1723 r., taksa żupana i spór o alkoholizm (#177–#183)</h4>
          <p>Protokół przekazania rezydencji z 6 IX 1723 r. przez Wawrzyńca Plaszczykiewicza Adamowi Wilczyńskiemu (#177) ukazuje bieżące prace komunalne: zwiezienie 40 sztuk drzewa do młyna, podmurowanie bramy miejskiej na rogach oraz wyprawienie dwóch podwód do Zamościa. Z tego samego okresu pochodzi szczegółowa taksa zastawionego u Leybusia Boruchowicza żupana barszczowego (16 fl. wobec długu 15 fl., #181) oraz precedensowy wyrok sądu obojga kraśnickiego przeciw Mateuszowi i Teresie Zagórskim (#183), zakazujący im pijaństwa pod karą czterech niedziel plag.</p>
        </article>
        <article class="chapter-card">
          <h4>XXX. Sądy nad obyczajowością i czcią, kontrakty budowlane i spadki (X–XI 1723, #186–#192)</h4>
          <p>Jesień 1723 r. przynosi niezwykle wyraziste wyroki chroniące porządek społeczny i cześć osobistą. W sprawie żydowskiego mieszkańca Berka Moskowicza przeciw Andrzejowej Śmigrowej sąd radziecki skazał pozwaną na publiczne przeprosiny na klęczkach przy ludziach (#191). W sferze gospodarczej uwagę zwraca kontrakt ciesielski Matyjasza Kidacza i Marcina Grodzińskiego na budowę winiarni Maryanki Moskowiczowej za 32 fl. (#187) oraz dekret spadkowy między wdową Krzysiową Tryczakową a jej zięciem Szymonem Młynarczykiem o podział ruchomości po zmarłej córce (#192).</p>
        </article>
        <article class="chapter-card">
          <h4>XXXI. Czynsz wieczysty konwentu, zbrojne napaści i awantura z dragonami JKM (XII 1723, #193–#197)</h4>
          <p>Grudzień 1723 r. dokumentuje kluczowe transakcje i konflikty na styku miasta, klasztoru i wojska. W obecności starszych kahału Boruch Herszkowicz i Halka Kopłowa zapisali na swym domostwie roczny czynsz wieczysty 3 fl. 15 gr od kapitału 50 fl. na rzecz konwentu kanoników regularnych (#195). Na przełomie roku doszło natomiast do głośnej bójki w szynku Leybusia Aizykowicza (#196–#198): po grze w karty „po tynfie” kapral dragonii JKM Piotr Kaczerowicz pobił szpadą kowala Gabryela Hendla i jego żonę, oskarżając ich o kradzież woreczka z pięcioma czerwonymi złotymi.</p>
        </article>
        <article class="chapter-card">
          <h4>XXXII. Przełom roku 1724: komplanacja kowala Gabriela Hänsela i pisarstwo Andrzeja Lasowskiego (#198–#200)</h4>
          <p>Nowy rok 1724 otwiera uroczysta komplanacja z 3 I 1724 r. (#198–#199), w której kapral Kaczerowicz wypłacił cyrulikowi 8 fl. i Hendlowi z żoną 18 fl. za cierpliwość (z własnoręcznym niemieckim podpisem kowala: „Gabriel Hänsel”). Ostatni skan partii (#200, 17 I 1724) rejestruje intromisję ogródka Podlaszkiewiczowskiego nabytego przez winiarkę Maryankę za 13 fl. oraz pierwszy występ Andrzeja Lasowskiego w funkcji pisarza miejskiego.</p>
        </article>'''

anchor_chap = "        </article>'''\n\nanalytics_html"
assert anchor_chap in src, "Nie znaleziono kotwicy końca rozdziałów"
src = src.replace(anchor_chap, "        </article>" + extra_chapters + "'''\n\nanalytics_html")

extra_cards = '''
        <article class="analytic-card">
          <span class="badge-tag">Karta 29 • Skany #177, #181, #183</span>
          <h4>Młyn, bramy miejskie, taksa żupana i zakaz pijaństwa</h4>
          <p>40 sztuk drzewa do młyna i podmurowanie bramy w rezydencji Plaszczykiewicza, taksa żupana barszczowego (16 fl.) oraz wyrok antyalkoholowy dla Zagórskich.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 30 • Skany #187, #191–#192</span>
          <h4>Przeprosiny na klęczkach i kontrakt budowy winiarni</h4>
          <p>Wyrok sądu radzieckiego na korzyść Berka Moskowicza przeciw Śmigrowej, umowa na budowę winiarni za 32 fl. oraz podział wyprawy po zmarłej żonie.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 31 • Skany #195–#197</span>
          <h4>Czynsz konwentu kanoników i gra w karty z dragonami JKM</h4>
          <p>Zapis czynszu wieczystego 3 fl. 15 gr od 50 fl. przez Borucha Herszkowicza oraz inkwizycja o grę w karty i pobicie kowala Hendla przez kaprala dragonów.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 32 • Skany #198–#200</span>
          <h4>Autograf „Gabriel Hänsel” i nowy pisarz Andrzej Lasowski</h4>
          <p>Komplanacja kowala Hendla z kapralem Kaczerowiczem (26 fl. zadośćuczynienia), kupno ogrodu przez winiarkę Maryankę (13 fl.) i debiut pisarza Lasowskiego.</p>
        </article>'''

anchor_cards = "        </article>'''\nmain_data_json"
assert anchor_cards in src, "Nie znaleziono kotwicy końca kart"
src = src.replace(anchor_cards, "        </article>" + extra_cards + "'''\nmain_data_json")

with open("generate_j26_html_part8_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Utworzono generate_j26_html_part8_authentic.py.")
