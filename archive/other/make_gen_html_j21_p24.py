# -*- coding: utf-8 -*-
with open("generate_j21_html_part23_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

src = src.replace("main_data_j21_part23.json", "main_data_j21_part24.json")
src = src.replace("gen_data_j21_part23.json", "gen_data_j21_part24.json")
src = src.replace("Partie 1–23 (skany 1–575 z 606)", "Partie 1–24 (100% ukończenia: 606 / 606 skanów)")
src = src.replace("Partie 1–23: skany 1–575 z 606 (fol. 1r–290v) • AP Lublin", "Całość Jednostki: 606 / 606 skanów (fol. 1r–305v + metryki) • AP Lublin")

new_chapters = """        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XCIII: Egzekucje Wyderkafów Konwentu, Reces Moniki Kościerzanki i Zajęcie Mieszkania Koczanowskich (skany 576–590)</h2>
          <div class="chapter-content">
            <p>Końcowa partia Jednostki 21 (<code>fol. 291r–305v</code> oraz metryka końcowa, skany <code>#576–#606</code>) domyka księgę aktami z listopada–grudnia <strong>1683 r.</strong>, stycznia i listopada <strong>1684 r.</strong> oraz maja <strong>1685 r.</strong> W listopadzie i grudniu <strong>1683 r.</strong> promotorowie <strong>Bractwa Różańca Świętego</strong> dochodzili zaległych czynszów wyderkafowych od <strong>Anny Foxowej</strong> (wdowy po rajcy <strong>Grzegorzu Foxie</strong>) i ławnika <strong>Grzegorza Gutskiego</strong> (<code>#577–#578</code>), a ks. <strong>Józef Chmarzyński</strong> (KRL) wyegzekwował od braci <strong>Jakuba i Wojciecha Wardęgów</strong> czynsz od <code>50 złp</code> po ojcu <strong>Andrzeju</strong>, oblatując wcześniejszy dekret z 15 III <strong>1682 r.</strong> uzyskany przez organistę <strong>Jana Chrzczowskiego</strong> (<code>#579–#584</code>). Dnia 4 grudnia sąd nakazał opieczętowanie mieszkania szewca <strong>Tomasza i Anny Koczanowskich</strong> na rzecz Żyda <strong>Wigdora Herszkowica</strong> (<code>#578, #589–#590</code>). Z kolei 16–17 grudnia zapadł ostateczny wyrok w długim procesie <strong>Moniki Kościerzanki</strong> (żony szewca lubelskiego <strong>Macieja Lubowieckiego</strong>) przeciw <strong>Marcinowi Sitarskiemu</strong>: sąd uwolnił pozwanego od roszczeń o <code>60 złp</code> i nakazał powódce zwrot <code>20 złp</code> oraz <code>20 złp</code> kosztów, po czym Lubowieccy złożyli dobrowolny reces od apelacji do dziedziczki <strong>Doroty Zamoyskiej</strong> (<code>#584–#590</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XCIV: Kradzież Płotów Szpitalnych i Skazanie Kuśnierza Stanisława Cestkowica za Gwałt w Domu Wójta (skany 591–595)</h2>
          <div class="chapter-content">
            <p>Wpisy z 22–23 grudnia <strong>1683 r.</strong> przynoszą barwny obraz dyscypliny miejskiej przed świętami Bożego Narodzenia. Najpierw prefekt szpitala św. Ducha <strong>Aleksander</strong> oprotestował kuśnierza <strong>Stanisława Cestkowica [Czestkowica?]</strong> o rozbieranie płotów szpitalnych, co potwierdził pod przysięgą kowal <strong>Jan Ryczewczyk [Rycerzczyk?]</strong> (<code>#591–#592</code>). Już następnego dnia, 23 grudnia, instygator wraz z delatorem Żydem <strong>Markiem Chają</strong> oskarżyli tegoż <strong>Stanisława Cestkowica</strong> i jego matkę o pijacką napaść na dom Chai oraz ściganie pobitego Żyda aż do mieszkania samego wójta kraśnickiego i próbę uderzenia go w obecności urzędu. Sąd uznał to za zuchwałe pogwałcenie przywileju domu wójtowskiego i skazał Cestkowica na <strong>100 plag</strong> (po 25 przez 4 niedziele w więzieniu o chlebie i wodzie) oraz roczny zakaz picia gorzałki, a jego matkę na <code>2 grzywny</code> kary (<code>#593–#595</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XCV: Zabójstwo 15-letniego Czeladnika Jakuba Gruszki i Wyrok Śmierci na Jakuba Łysa (skany 595–601)</h2>
          <div class="chapter-content">
            <p>Rok <strong>1684</strong> otwierają spór <strong>Macieja Pełki</strong> z <strong>Marcinem Rymarczykiem</strong> o <code>20 złp</code> dla sieroty <strong>Katarzyny Rymarczykówny</strong> (<code>#595–#596</code>) oraz manifestacja gotowości do przysięgi młynarzy z <strong>Wyżnicy</strong> (<strong>Macieja</strong>, <strong>Maryny</strong> i <strong>Wojciecha Włoszków</strong>) przed podstarościm <strong>Stanisławem Bielickim</strong> (<code>#597</code>). Najbardziej wstrząsającym aktem końcówki księgi jest sprawa kryminalna z 3 listopada <strong>1684 r.</strong> (<code>#598–#601</code>): przedmieszczanka <strong>Maryna Szotkowa</strong> (z mężem <strong>Wojciechem Szotkiem</strong> i krewnym <strong>Augustynem Ćwiką</strong>) oskarżyła <strong>Jakuba Łysa</strong> o okrutne skatowanie siekierą, obuchem i kijem jej 15-letniego syna <strong>Jakuba Gruszki</strong> oddanego mu na służbę. Powtórna obdukcja podwojskiego <strong>Pawła Słomkowskiego</strong>, ławnika <strong>Sebastiana Balusika [Batusiowica?]</strong> oraz dwóch cyrulików wykazała śmiertelną ranę głowy i złamanie krzyża; piątego dnia chłopiec zmarł. Sąd wójtowsko-ławniczy wraz z radą uznał Łysa za zabójcę i odesłał sprawę do aprobaty <strong>Jaśnie Wielmożnego Państwa</strong>, po której nadejściu wydał ostateczny wyrok <strong>ścięcia mieczem</strong> oraz zasądził matce zabitego zaległą 5-letnią zasługę (<code>#600–#601</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XCVI: Epilog Księgi z 1685 r. — Finał Procesu Nawrockiego z Wardęgą i Zakończenie Jednostki 21 (skany 602–606)</h2>
          <div class="chapter-content">
            <p>Ostatnia składka rękopisu (<code>fol. 304r–305v</code>, maj <strong>1685 r.</strong>, skany <code>#602–#605</code>) dokumentuje wznowienie i ostateczne rozstrzygnięcie wieloletniego sporu między dawnym rajcą <strong>Stanisławem Nawrockim</strong> a <strong>Jakubem Wardęgą</strong> przed sądem złożonym z 12 V <strong>1685 r.</strong> Na podstawie zeznań egzaktora <strong>Dudkowica</strong>, wójtów przedmiejskich (<strong>Krzysztofa Troycaka</strong>, <strong>Pawła Macieja</strong> i <strong>Matyjasza</strong>) oraz rajców (<strong>Macieja Pilaszkowica</strong> i <strong>Pawła Słomkowskiego</strong>) sąd oczyścił Nawrockiego z zarzutu zaboru koni (wskazując na rekwizycję dokonaną przez żołnierzy Ordynata), skasował dawny kompromis i zasądził zwrot <code>26 złp</code> za świnię, <code>15 złp</code> za konia oraz <code>70 złp</code> za konie. Wolumin zamyka karta metryki końcowej mikrofilmu nr <strong>110402</strong> z 4 XI <strong>1959 r.</strong> (<code>#606</code>), kończąc pełne opracowanie <strong>100% Jednostki 21 (606 / 606 skanów)</strong>.</p>
          </div>
        </article>'''"""

assert "        </article>'''\n\nanalytics_html" in src, "Nie znaleziono kotwicy monografii!"
src = src.replace("        </article>'''\n\nanalytics_html", new_chapters + "\n\nanalytics_html", 1)

new_cards = """        </article>

        <article class="analytic-card">
          <h2 class="card-title">⚔️ 93. Wyrok Śmierci przez Ścięcie za Zakatowanie 15-letniego Czeladnika (3 XI 1684, skany #598–#601)</h2>
          <div class="card-content">
            <p>Unikatowa dokumentacja procesu karnego od protestacji matki <strong>Maryny Szotkowej</strong>, przez obdukcję <strong>dwóch cyrulików</strong> i podwojskiego, zgon pobitego <strong>Jakuba Gruszki</strong> piątego dnia, aż po aprobatę <strong>Jaśnie Wielmożnego Państwa</strong> i ostateczny wyrok <strong>ścięcia mieczem</strong> na <strong>Jakubie Łysie</strong>.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🏛️ 94. Gwałt w Domu Wójta i 100 Plag dla Kuśnierza Stanisława Cestkowica (23 XII 1683, skany #593–#595)</h2>
          <div class="card-content">
            <p>Pijacka napaść na dom Żyda <strong>Marka Chai</strong> i ściganie poszkodowanego aż do mieszkania wójta kraśnickiego zakończyły się surowym wyrokiem za pogwałcenie uprzywilejowanego domu miejskiego: <strong>100 plag</strong> w ratach, 4 tygodnie o chlebie i wodzie oraz roczny zakaz picia gorzałki.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">📜 95. Koniec Sprawy Moniki Kościerzanki i Kontrakt S. Siedonkiewicza (skany #584–#590)</h2>
          <div class="card-content">
            <p>Po przedłożeniu dekretów z <strong>1658</strong> i <strong>1659 r.</strong> oraz kontraktu pisarza <strong>Stanisława Siedonkiewicza</strong> sąd złożony uwolnił <strong>Marcina Sitarskiego</strong> od roszczeń o <code>60 złp</code>, a <strong>Monika Kościerzanka</strong> i jej mąż <strong>Maciej Lubowiecki</strong> odstąpili od apelacji do <strong>Doroty Zamoyskiej</strong> (17 XII <strong>1683</strong>).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🏁 96. Epilog 1685 r. i Pełne Domknięcie Jednostki 21 (606 / 606 Skanów, skany #602–#606)</h2>
          <div class="card-content">
            <p>Ostatnia składka z 12 V <strong>1685 r.</strong> zamyka spór <strong>St. Nawrockiego</strong> z <strong>J. Wardęgą</strong> (wzmianka o rekwizycji koni przez żołnierzy Ordynata), a karta metryki mikrofilmu nr <strong>110402</strong> z 4 XI <strong>1959 r.</strong> (<code>#606</code>) wieńczy 100% opracowanie całej księgi J21.</p>
          </div>
        </article>'''"""

assert "        </article>'''\nmain_data_json" in src, "Nie znaleziono kotwicy kart analitycznych!"
src = src.replace("        </article>'''\nmain_data_json", new_cards + "\nmain_data_json", 1)

with open("generate_j21_html_part24_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Wygenerowano generate_j21_html_part24_authentic.py")
