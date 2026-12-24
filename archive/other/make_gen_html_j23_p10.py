with open("generate_j23_html_part9_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

replacements = [
    ("main_data_j23_part9.json", "main_data_j23_part10.json"),
    ("gen_data_j23_part9.json", "gen_data_j23_part10.json"),
    ("Partie 1–9 (skany 1–225 z 360)", "Partie 1–10 (skany 1–250 z 360)"),
    ("Partie 1–9: skany 1–225 z 360 (fol. 1r–112v + metryki) • AP Lublin", "Partie 1–10: skany 1–250 z 360 (fol. 1r–125r + metryki) • AP Lublin"),
    ("Rozdziały I–XXXVI", "Rozdziały I–XL"),
    ("Karty 1–36", "Karty 1–40"),
    ("36 kart analitycznych • 36 rozdziałów syntezy", "40 kart analitycznych • 40 rozdziałów syntezy"),
]

for old, new in replacements:
    assert old in src, f"Nie znaleziono ciągu: {old}"
    src = src.replace(old, new)

new_chapters = """        </article>
        <article class="synteza-card">
          <h3>XXXVII. Dział spadkowy na Zarzeczu i konflikt braci Wardeszków (IV–VII 1679)</h3>
          <p>Skany #226–#229 (fol. 113r–114v) dokumentują sprawę spadkową synów zmarłego Andrzeja Wardeszki na przedmieściu Zarzeczu. Deputowani rajcy Paweł Chmarowic i Jakub Młoczanowski w obecności sześciu przedmieszczan podzielili półłanek roli (obciążony długiem kościelnym 62 złp), zabudowania (izbę, piekarnię, stodołę) oraz narzędzia rolnicze między Jakuba i Wojciecha Wardeszków (#226). Po odrzuceniu działu przez Wojciecha (#227) spór przerodził się w gwałtowne najście z siekierą na dom brata przez Jakuba, za co sąd skazał go 21 lipca 1679 r. na 2 tygodnie klatki, 10 grzywien winy pańskiej i 3 grzywny zadośćuczynienia (#228).</p>
        </article>
        <article class="synteza-card">
          <h3>XXXVIII. Przejście do protokołów z 1678 r.: obrót nieruchomościami przy ul. Lubelskiej</h3>
          <p>Od fol. 115r (#230–#250) księga zawiera protokoły Sądu Wójtowsko-Ławniczego z 1678 r. Wpisy #232–#233 i #235 przynoszą dwa ważne kontrakty kupna-sprzedaży przy ul. Lubelskiej spisane w domu wójta Ubalda/Wojciecha Janaszkowicza: Wawrzyniec i Barbara Zychowiczowie sprzedają swój dom (obok Grzegorza Guckiego) kraśnickim Żydom Herszkowi Wigdorowiczowi i Majerowi Józefowiczowi za 70 złp (#232–#233), a Anna Grymuzianka z mężem Maciejem Gotarczykiem sprzedaje dom (obok szewca Wojciecha Kaglika) Janowi i Katarzynie Rzepkom za 170 złp w obecności starego rajcy Marcina Milka i ławników (#235).</p>
        </article>
        <article class="synteza-card">
          <h3>XXXIX. Spór o gorzelnictwo i zapis pogrzebowy na Konwent Kraśnicki (IX–XI 1678)</h3>
          <p>Akta jesieni 1678 r. ukazują powiązania gospodarcze i religijne miasta: Piotr Kołodziej procesuje się z Żydem Markiem Chaią o 20 złp na garniec gorzałczany i 33 złp na budowę słodowni (#244–#245, #250), a szewcy, tkacze (Stanisław Grotka, #234) i rzeźnicy (Szczepanik, #235) pojawiają się w sporach o długi i odzież. Szczególną wartość ma relacja ławnika Sebastiana Bałuszowica (#240) o 50 złp pozostawionych przez zmarłą Niebieską z Budzynia u Michała Hubilowicza i podstarościego Jakuba Sobieszowskiego na mszę i pochówek w Konwencie Kraśnickim.</p>
        </article>
        <article class="synteza-card">
          <h3>XL. Proces spadkowy rodziny Chudzików i rozliczenie masy spadkowej (X 1678)</h3>
          <p>Skany #242–#243 i #245–#247 przedstawiają pełny przebieg procesu spadkowego dzieci zmarłego Wawrzyńca Chudzika Seniora (Wojciecha, Katarzyny, Jadwigi oraz przybyłej aż z Krakowa zamężnej siostry Maryny) przeciwko bratu przyrodniemu Janowi Chudzikowi o wspólny domek na przedmieściu. Sąd wójtowski dokonał ścisłego rachunku czynszów i nakładów (z 42 złp 20 gr arendy po potrąceniu kosztów naprawy i pogrzebu pozostało 32 złp czystej masy spadkowej), zasądzając po 8 złp dla każdego z czworga sukcesorów pod kuratelą Tomasza Oparowskiego i Sebastiana Mazurka (#246–#247).</p>
        </article>'''"""

old_chapters_end = "        </article>'''\n\nanalytics_html"
assert old_chapters_end in src, "Nie znaleziono końca rozdziałów syntezy"
src = src.replace(old_chapters_end, new_chapters + "\n\nanalytics_html", 1)

new_cards = """        </article>
        <article class="analytics-card">
          <h3>37. Szczegółowy dział spadkowy na Zarzeczu (Wardeszkowie, 1679)</h3>
          <p>Inwentarz działowy z 24 kwietnia 1679 r. (#226–#228) ukazuje precyzyjny podział półłanku, izby, piekarni, stodoły, narzędzi rolniczych oraz długu kościelnego (62 złp) między braćmi Jakubem i Wojciechem Wardeszkami.</p>
        </article>
        <article class="analytics-card">
          <h3>38. Rynek nieruchomości przy ul. Lubelskiej (1678): 70 złp i 170 złp</h3>
          <p>Kontrakty z 1678 r. (#232–#233, #235) dokumentują nabycie domu przy ul. Lubelskiej przez Żydów Herszka Wigdorowicza i Majera Józefowicza za 70 złp oraz sprzedaż sąsiedniej posesji Janowi Rzepce za 170 złp.</p>
        </article>
        <article class="analytics-card">
          <h3>39. Gorzelnictwo, słodownia i fundacja pogrzebowa na Konwent (1678)</h3>
          <p>Proces Piotra Kołodzieja z Żydem Markiem Chaią o garniec gorzałczany (20 złp) i słodownię (33 złp) (#244–#245) oraz zapis 50 złp na pochówek w Konwencie Kraśnickim (#240) łączą sferę gospodarczą z pobożnością mieszczańską.</p>
        </article>
        <article class="analytics-card">
          <h3>40. Mobilność do Krakowa i rachunek masy spadkowej Chudzików (1678)</h3>
          <p>Spór o domek po Wawrzyńcu Chudziku (#242–#247) poświadcza migrację kraśniczanki Maryny Chudzikówny do Krakowa oraz drobiazgową księgowość sądową (42 złp 20 gr przychodu, 32 złp podziału po 8 złp na osobę).</p>
        </article>'''"""

old_cards_end = "        </article>'''\nmain_data_json"
assert old_cards_end in src, "Nie znaleziono końca kart analitycznych"
src = src.replace(old_cards_end, new_cards + "\nmain_data_json", 1)

with open("generate_j23_html_part10_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Utworzono generate_j23_html_part10_authentic.py")
