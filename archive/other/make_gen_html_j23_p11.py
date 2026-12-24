with open("generate_j23_html_part10_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

replacements = [
    ("main_data_j23_part10.json", "main_data_j23_part11.json"),
    ("gen_data_j23_part10.json", "gen_data_j23_part11.json"),
    ("Partie 1–10 (skany 1–250 z 360)", "Partie 1–11 (skany 1–275 z 360)"),
    ("Partie 1–10: skany 1–250 z 360 (fol. 1r–125r + metryki) • AP Lublin", "Partie 1–11: skany 1–275 z 360 (fol. 1r–137v + metryki) • AP Lublin"),
    ("Rozdziały I–XL", "Rozdziały I–XLIV"),
    ("Karty 1–40", "Karty 1–44"),
    ("40 kart analitycznych • 40 rozdziałów syntezy", "44 karty analityczne • 44 rozdziały syntezy"),
]

for old, new in replacements:
    assert old in src, f"Nie znaleziono ciągu: {old}"
    src = src.replace(old, new)

new_chapters = """        </article>
        <article class="synteza-card">
          <h3>XLI. Konflikt wójta Ubalda Janaszkowicza ze Starszymi Synagogi i apelacja do Turobina (IX 1678)</h3>
          <p>Skany #254–#257 oraz #260–#261 (fol. 127r–130v) dokumentują bezprecedensowy spór między wójtem kraśnickim Ubaldem Janaszkowiczem a krawcem żydowskim Szmerem oraz Starszymi Synagogi Kraśnickiej. Po bójce na folwarku wójtowskim i na Rynku obie strony przeprowadziły urzędowe obdukcje ran: rajcy Paweł Chmarowic i Maciej Pielaszkiewicz oraz ławnicy oglądali pobitego chłopca i białogłowę na folwarku (#256), zaś w obecności podstarościego Jakuba Sobieszowskiego obdukowano lewe biodro Szmera (#257). Kulminacją była uroczysta protestacja wójta z 26 września 1678 r. przed połączonym Sądem Radzieckim i Ławniczym przeciwko Starszym Synagogi o podburzenie tłumu i zaniesienie skargi do obcego magistratu w Turobinie (#260–#261).</p>
        </article>
        <article class="synteza-card">
          <h3>XLII. Kontynuacja akt z 1678 r.: rzemieślnicy, młynarz ze Stróży i Bractwo Różańcowe</h3>
          <p>Skany #258–#265 (fol. 129r–132v) zamykają rok 1678 w tej części księgi. Krawiec Wawrzyniec Zychowicz procesuje się z szewcem Wojciechem Oleśkim (#258, #262), ławnicy obdukują rany Błażeja młynarza ze wsi Stróży (#263) oraz sługi Jakuba Sosnowskiego (#262), a młynarz Bartłomiej Wilk zostaje skazany na klatkę lub 3 grzywny za pobicie syna Wojciecha Bartoszka (#264–#265). Ważnym zapisem wyznaniowym jest dekret dla O. Augustyna, prezydenta Bractwa Różańcowego, zasądzający spłatę 50 złp wyderkafu przez wdowę Katarzynę Zdebkową i jej syna Tomasza (#263–#264).</p>
        </article>
        <article class="synteza-card">
          <h3>XLIII. Inwentarz pośmiertny burmistrza Michała Dubielewicza (1676)</h3>
          <p>Skany #266–#267 (fol. 133r–133v) przenoszą narrację do 1676 r. Po sprawie mieszczanina łowickiego Walentego Rudzieły o spadek po Michale Dubielewiczu (#266) następuje obszerny dwukolumnowy inwentarz dóbr leżących i ruchomych spisany po śmierci burmistrza Michała Dubielewicza na wniosek wdowy Zofii Dubielewiczowej i podpisany przez bedellusa Franciszka Barankiewicza (#267). Dokument wylicza zabudowania (chlew, obórka), zapasy zboża, narzędzia oraz ogrody graniczące z Janem Zieleniewskim i Jakubem Krawczykiem.</p>
        </article>
        <article class="synteza-card">
          <h3>XLIV. Jesień 1674 r.: procesy wyderkafowe Konwentu Kraśnickiego i „dwanaście Młynarzów Braci”</h3>
          <p>Od fol. 134r (#268–#275) księga cofa się do jesieni 1674 r. Po obdukcji ran wdowy Tokarzowej (#268), sporze Piotra Kołodzieja z Piotrem Winiarzem (#269) oraz procesie ławnika Grzegorza Foxa przeciw Bartoszowi Sukiennikowi o zrycie 10 grzęd i pobicie syna (#270–#271), skany #271–#273 dokumentują masową akcję egzekucyjną Konwentu Kraśnickiego o zaległe czynsze wyderkafowe przeciw mieszczanom (m.in. Foxowi, Barankiewiczowi na 30 złp, Raciborkowicowi na 30 złp, Sówce na 6 złp) oraz manifestację kaznodziei klasztornego przeciw Pawłowi Różyńskiemu (#273). Partię zamykają zeznania z listopada 1674 r. o dobyciu szabli przeciw rajcy Stanisławowi Nawrockiemu u Żyda Moszka (#274–#275) oraz burdzie w karczmie Marka Chai z udziałem solidarnej grupy młynarzy („jest nas dwanaście Młynarzów Braci”, #275).</p>
        </article>'''"""

old_chapters_end = "        </article>'''\n\nanalytics_html"
assert old_chapters_end in src, "Nie znaleziono końca rozdziałów syntezy"
src = src.replace(old_chapters_end, new_chapters + "\n\nanalytics_html", 1)

new_cards = """        </article>
        <article class="analytics-card">
          <h3>41. Konflikt jurysdykcyjny wójta z kahałem i apelacja do Turobina (1678)</h3>
          <p>Spór Ubalda Janaszkowicza ze Szmerem Krawcem i Starszymi Synagogi (#254–#257, #260–#261) ujawnia próby odwoływania się kahału kraśnickiego do sąsiednich akt miejskich w Turobinie, uznane przez magistrat za naruszenie własnej jurysdykcji.</p>
        </article>
        <article class="analytics-card">
          <h3>42. Kontynuacja akt Bractwa Różańcowego i rzemiosła (1678)</h3>
          <p>Wyderkaf 50 złp Bractwa Różańcowego na ćwierci roli Zdebków (#263–#264) oraz spory krawców, szewców i młynarzy (w tym Błażeja ze Stróży, #263) dokumentują powiązania kredytowe i korporacyjne miasta z zapleczem wiejskim.</p>
        </article>
        <article class="analytics-card">
          <h3>43. Inwentarz pośmiertny burmistrza Michała Dubielewicza (1676)</h3>
          <p>Dwukolumnowy inwentarz z 1676 r. (#267) stanowi cenne źródło do kultury materialnej i stanu posiadania elity urzędniczej Kraśnika drugiej połowy XVII w.</p>
        </article>
        <article class="analytics-card">
          <h3>44. Masowe procesy wyderkafowe Konwentu (1674) i bractwo młynarzy</h3>
          <p>Seria pozwów Konwentu Kraśnickiego z X–XI 1674 r. (#271–#273) ukazuje skalę zadłużenia mieszczan z tytułu wyderkafów klasztornych, a zeznanie podwojskiego Liska (#275) poświadcza silną solidarność grupy młynarzy kraśnickich.</p>
        </article>'''"""

old_cards_end = "        </article>'''\nmain_data_json"
assert old_cards_end in src, "Nie znaleziono końca kart analitycznych"
src = src.replace(old_cards_end, new_cards + "\nmain_data_json", 1)

with open("generate_j23_html_part11_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Utworzono generate_j23_html_part11_authentic.py")
