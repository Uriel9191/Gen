with open("generate_j23_html_part11_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

replacements = [
    ("main_data_j23_part11.json", "main_data_j23_part12.json"),
    ("gen_data_j23_part11.json", "gen_data_j23_part12.json"),
    ("Partie 1–11 (skany 1–275 z 360)", "Partie 1–12 (skany 1–300 z 360)"),
    ("Partie 1–11: skany 1–275 z 360 (fol. 1r–137v + metryki) • AP Lublin", "Partie 1–12: skany 1–300 z 360 (fol. 1r–151r + metryki) • AP Lublin"),
    ("Rozdziały I–XLIV", "Rozdziały I–XLVIII"),
    ("Karty 1–44", "Karty 1–48"),
    ("44 karty analityczne • 44 rozdziały syntezy", "48 kart analitycznych • 48 rozdziałów syntezy"),
]

for old, new in replacements:
    assert old in src, f"Nie znaleziono ciągu: {old}"
    src = src.replace(old, new)

new_chapters = """        </article>
        <article class="synteza-card">
          <h3>XLV. Życie gospodarcze i cechowe z końca 1674 r.: frymarki, Urzędów i browar na przedmieściu</h3>
          <p>Skany #276–#284 (fol. 138r–142r) dopełniają obraz stosunków gospodarczych i prawnych w Kraśniku u schyłku 1674 r. Manifestacja Marcina Rymarczyka przeciw poddanemu Stanisławowi Maraszowi z Gorzkowa (#278–#279) szczegółowo opisuje „frymark” klaczy szpakowatej na źrebca z dopłatą 20 złp i litkupem w domu Stanisława Ślusarza. Unikatowe znaczenie ma proces cechmistrza szewskiego z Urzędowa Sebastiana Łomidacha przeciw czterem poddanym z Budzynia, zakończony ugodą na 23 złp odszkodowania (#279–#281). Z kolei kontrakt z 12 grudnia 1674 r. (#283–#284) dokumentuje sprzedaż browaru i ogrodu po Marcinie Starzyńskim przez wdowę Ewę Starzyńską Żydowi Lejbie Moszkowiczowi za 220 złp wraz z przejęciem obciążeń wyderkafowych na rzecz Konwentu (7 złp rocznie) i Bractwa Różańcowego (3 złp 15 gr).</p>
        </article>
        <article class="synteza-card">
          <h3>XLVI. Proces o podpalenie w Budzyniu i wyroki banicji (XII 1674 – I 1675)</h3>
          <p>Skany #285–#293 (fol. 142v–146v) ukazują rygor sądownictwa wójtowskiego przełomu 1674 i 1675 r. W głośnym procesie Stanisława Mazura przeciwko poddanemu z Budzynia Andrzejowi Gajowczykowi o podpalenie chałupy, stodoły i dobytku przez jego brata Oleksika (#285–#288, #292) sąd zastosował areszt z kaucją sześciu poręczycieli oraz nakazał przysięgę oczyszczającą. Równocześnie zapadły wyroki wiecznej banicji przeciw Wawrzyńcowi Zychowiczowi (#287) i Wojciechowi Łazińskiemu (#290, #292), a zeznanie poddanego Jakuba Kurka ze Stoków (#290) ujawniło kradzież owsa ze spichlerza dworskiego.</p>
        </article>
        <article class="synteza-card">
          <h3>XLVII. Wielki proces kryminalny szajki młynarzy ze wsi Stróży (X 1675)</h3>
          <p>Skany #294–#300 (fol. 147v–151r) stanowią jeden z najobszerniejszych i najcenniejszych bloków kryminalnych w całym woluminie. Wójt stróski Maciej Bialik wraz z przysiężnymi, karczmarzem Piotrem Rafką i chłopami ze Stróży oskarżyli Jana Młynarza ze Stróży oraz jego synów Marcina i Tomasza o wieloletnie włamania do komór dworskich dzierżawcy Grochowickiego i sąsiedzkich, kradzieże koni i zboża oraz ukrywanie zbiegłego z więzienia w Lublinie złodzieja Bałaja Nieborczyka (#294, #298).</p>
        </article>
        <article class="synteza-card">
          <h3>XLVIII. Tortury („na Questyach”), paserstwo miodowe i sieć przestępcza w Sułowie</h3>
          <p>Szczegółowe zeznania Marcina syna młynarza (#295–#296, #300) oraz samego Starego Młynarza Jana złożone najpierw na torturach (<em>na Questyach</em>), a następnie potwierdzone dobrowolnie przed sądem (#297), odsłaniają zaplecze gospodarcze szajki: podbieranie po drabinach pszczół z boru księdza proboszcza kraśnickiego (w sprawie występował instygator Konwentu Walenty Kanbek, #299), sprzedaż skradzionego miodu i masła w Kraśniku Żydówkom Muszynie i Markowej Starej oraz Gogajskiemu, a także utrzymywanie głównego składu łupów u grubego Jaryny w Sułowie.</p>
        </article>'''"""

old_chapters_end = "        </article>'''\n\nanalytics_html"
assert old_chapters_end in src, "Nie znaleziono końca rozdziałów syntezy"
src = src.replace(old_chapters_end, new_chapters + "\n\nanalytics_html", 1)

new_cards = """        </article>
        <article class="analytics-card">
          <h3>45. Frymark koni, cechmistrz z Urzędowa i sprzedaż browaru za 220 złp (1674)</h3>
          <p>Akta z końca 1674 r. (#278–#284) dokumentują transakcję zamiany koni z litkupem, sprawę cechmistrza szewskiego z Urzędowa Sebastiana Łomidacha (ugoda na 23 złp) oraz sprzedaż browaru Starzyńskich Żydowi Lejbie za 220 złp.</p>
        </article>
        <article class="analytics-card">
          <h3>46. Proces o podpalenie w Budzyniu i kaucja sześciu poręczycieli (1674–1675)</h3>
          <p>Sprawa Stanisława Mazura przeciw Andrzejowi Gajowczykowi (#285–#288, #292) ilustruje procedurę dowodową w sprawach o podpalenie (<em>incendium</em>): areszt prewencyjny, poręczenie sześciu gospodarzy oraz przysięgę oczyszczającą.</p>
        </article>
        <article class="analytics-card">
          <h3>47. Szajka młynarzy ze Stróży i zbieg z Lublina Bałaj Nieborczyk (1675)</h3>
          <p>Relacja wójta i przysiężnych ze Stróży (#294, #298) ujawnia wieloletnią działalność przestępczą młyna stróskiego powiązaną ze zbiegłym z lubelskiego więzienia Bałajem Nieborczykiem.</p>
        </article>
        <article class="analytics-card">
          <h3>48. Zeznania na torturach („na Questyach”) i sieć paserów (1675)</h3>
          <p>Protokoły przesłuchań Starego Młynarza na torturach (#297) oraz jego syna Marcina (#295–#296, #300) mapują regionalną sieć paserstwa obejmującą Stróżę, Kraśnik (Żydówki Muszyna i Markowa Stara) oraz Sułów (Jaryna).</p>
        </article>'''"""

old_cards_end = "        </article>'''\nmain_data_json"
assert old_cards_end in src, "Nie znaleziono końca kart analitycznych"
src = src.replace(old_cards_end, new_cards + "\nmain_data_json", 1)

with open("generate_j23_html_part12_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Utworzono generate_j23_html_part12_authentic.py")
