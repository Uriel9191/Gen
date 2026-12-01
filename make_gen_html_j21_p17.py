# -*- coding: utf-8 -*-
with open("generate_j21_html_part16_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

src = src.replace("main_data_j21_part16.json", "main_data_j21_part17.json")
src = src.replace("gen_data_j21_part16.json", "gen_data_j21_part17.json")
src = src.replace("Partie 1–16 (skany 1–400 z 606)", "Partie 1–17 (skany 1–425 z 606)")
src = src.replace("Partie 1–16: skany 1–400 z 606 (fol. 1r–201v) • AP Lublin", "Partie 1–17: skany 1–425 z 606 (fol. 1r–214r) • AP Lublin")

new_chapters = """        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LXV: Konflikty Lutowe 1683 r., Spór Szewca M. Lubonieckiego z Lublina i Rezygnacje na Zarzeczu oraz w Rynku (skany 401–409)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 202r–206r</code> z lutego <strong>1683 r.</strong> dokumentują serię spraw kryminalnych i majątkowych: obdukcję ran <strong>Krzysztofa Przyłuby</strong> oraz Żydów <strong>Sklary Józefa</strong> i <strong>Jakuba</strong> (<code>#401</code>), wzajemną inkwizycję w sprawie bójki u Żyda <strong>Muchy</strong> między <strong>Józefem Rabackim</strong> a <strong>Krzysztofem Przyłubą</strong> (<code>#402–#403</code>) oraz wielowątkowy spór o wyzwiska i pobicie na drodze do <strong>Cegielni</strong> między <strong>Jakubem Liskiem</strong> a <strong>Wojciechem Piaseckim</strong> (<code>#406–#409</code>). Odnotowano również przekreślone rezygnacje: sprzedaż ćwierci roli <em>Bielskiej</em> na <strong>Zarzeczu</strong> przez ławnika <strong>Jana Grymuzę</strong> <strong>Sobestianowi i Zuzannie Dubayom</strong> za <code>100 złp</code> (<code>#404</code>) oraz placu w Rynku Kraśnickim przy ul. <strong>Żydowskiej</strong> przez wdowę szl. <strong>Barbarę Piotrowską</strong> Żydowi <strong>Musze</strong> za <code>110 złp</code> (<code>#405</code>), a także spór lubelskiego szewca <strong>Macieja Lubonieckiego</strong> i jego żony <strong>Moniki Kościerzanki</strong> z ławnikiem <strong>Tomaszem Pazikiewicem</strong> o dziedziczny plac (<code>#408–#409</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LXVI: Testament Anny Dubielowej, Protestacja Spadkobierców i Sukcesja po Archidiakonie S. Wężykowskim (skany 410–417)</h2>
          <div class="chapter-content">
            <p>W dniach 23–24 lutego <strong>1683 r.</strong> spisano w dwóch redakcjach testament wdowy <strong>Anny Dubielowej</strong> po rajcy <strong>Michale Dubielu</strong> (pierwsza z adnotacją <em>Nullitatis</em> na <code>#410</code>, druga oficjalna na <code>#411</code>). Testatorka zapisała <code>100 złp</code> dla <strong>Bractwa Różańca Świętego</strong>, chałupę z ogrodem na <strong>Zarzeczu</strong> wnuczce <strong>Katarzynie</strong>, a egzekutorem mianowała zięcia <strong>Mikołaja Mularza</strong>; mimo to już 12 marca pełnomocnik <strong>Wojciech Pużyński</strong> w imieniu <strong>Jana Łubienieckiego</strong> i <strong>Katarzyny Mularzowej</strong> oprotestował testament (<code>#415–#416</code>). W tych samych tygodniach toczył się łaciński proces ks. proboszcza <strong>Jana Rogalowskiego</strong> jako sukcesora śp. archidiakona kraśnickiego <strong>Sobestiana Wężykowskiego</strong> przeciw <strong>Grzegorzowi Sielskiemu</strong> i <strong>Dorocie</strong> (<code>#414, #416–#417</code>), a <strong>Maciej Szafranek</strong> z żoną <strong>Katarzyną</strong> sprzedali kwaterę roli na Zarzeczu <strong>Stanisławowi i Agnieszce Siadzikom</strong> za <code>36 złp</code> (<code>#412</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LXVII: Spory Cechowe i Sąsiedzkie Marca 1683 r. oraz Wyrok przeciw Ks. Bakałarzowi i Tkaczowi Reszce (skany 415, 417–419, 421–423)</h2>
          <div class="chapter-content">
            <p>Połowa marca <strong>1683 r.</strong> (<code>fol. 209r–213r</code>) przyniosła wyrok skazujący <strong>Tomasza Korbanowskiego</strong> na więzienie i zwrot <code>3 złp</code> ks. bakałarzowi <strong>Wawrzyńcowi Szafrańskiemu</strong> (<code>#415</code>) oraz obdukcję ran <strong>Wojciecha Kominkowica</strong> pobitego u Żyda przez tkacza <strong>Stanisława Reszkę</strong> (<code>#418</code>), którego oskarżył też <strong>Szymon Solecki</strong> o zaginięcie <code>50 złp</code> z woreczka (<code>#419</code>). Na <code>#421–#422</code> przeprowadzono wizję szkody na gruncie <strong>Tomasza Jajczyka</strong> po puszczeniu wody gościńcowej przez <strong>Jana Smoczka</strong>, a na <code>#423</code> sąd oddalił roszczenia <strong>Wojciecha Tuszyńskiego</strong> o <code>150 złp</code> na kamienicy i <code>100 złp</code> na placu przeciw <strong>Mikołajowi Mularzowi</strong>, uznając testament jego matki za nieważny.</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LXVIII: Dekrety Działowe Rodzin Biernatków i Peoników oraz Spory Rolne Końca Marca 1683 r. (skany 420–425)</h2>
          <div class="chapter-content">
            <p>Ostatnie karty Partii 17 (<code>fol. 211v–214r</code>) zawierają dwa wzorcowe dekrety działowe określające zasady dziedziczenia gruntów podmiejskich. W pierwszym (<code>#420–#421</code>) sąd przyznał ćwierć roli <strong>Maciejowi Biernatkowi</strong>, zobowiązując go do spłaty siostry <strong>Jadwigi</strong> (żony <strong>Stanisława Dańka</strong>) sumą <code>30 złp</code> w dwóch ratach po <code>15 złp</code> (plus <code>4 złp</code> i krowę lub <code>18 złp</code>). W drugim (<code>#424–#425</code>) uregulowano podział ćwierci roli po zmarłym <strong>Andrzeju Peoniku</strong> między najstarszego syna z pierwszego małżeństwa <strong>Macieja Peonika</strong> a dzieci z drugiego małżeństwa (<strong>Stanisława</strong>, <strong>Wojciecha</strong> i <strong>Annę</strong>), nakazując Maciejowi spłatę braci po <code>40 złp</code>. Zapisy z 29 marca 1683 r. zamyka skazanie <strong>Jakuba Wardęgi</strong> na więzienie w sporze ze <strong>Stanisławem Kawrockim</strong> (<code>#425</code>).</p>
          </div>
        </article>'''"""

assert "        </article>'''\n\nanalytics_html" in src, "Nie znaleziono kotwicy monografii!"
src = src.replace("        </article>'''\n\nanalytics_html", new_chapters + "\n\nanalytics_html", 1)

new_cards = """        </article>

        <article class="analytic-card">
          <h2 class="card-title">📜 65. Podwójna Redakcja Testamentu Anny Dubielowej i Walka o Spadek (skany #410–#411, #415–#416)</h2>
          <div class="card-content">
            <p>Zestawienie dwóch wpisów testamentu wdowy po rajcy <strong>Michale Dubielu</strong> — pierwotnego z 23 lutego 1683 r. opatrzonego na marginesie notą <em>Nullitatis</em> (<code>#410</code>) oraz oficjalnego z 24 lutego (<code>#411</code>) — z protestacją pełnomocnika <strong>Wojciecha Pużyńskiego</strong> (<code>#415–#416</code>) ukazuje rygorystyczną kontrolę prawną nad rozrządzeniami ostatniej woli i zapisem <code>100 złp</code> dla <strong>Bractwa Różańca Świętego</strong>.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🏡 66. Dekrety Działowe Biernatków i Peoników: Mechanizm Spłat Rodzinnych (skany #420–#421, #424–#425)</h2>
          <div class="card-content">
            <p>Szczegółowe wyroki działowe rodzin <strong>Biernatków</strong> (<code>30 złp</code> spłaty dla siostry <strong>Jadwigi Dańkowej</strong> i krowa/<code>18 złp</code>, <code>#420</code>) oraz <strong>Peoników</strong> (spłata po <code>40 złp</code> dla młodszych braci <strong>Stanisława i Wojciecha</strong> z drugiego małżeństwa ojca, <code>#424–#425</code>) dokumentują praktykę niepodzielności ćwierci roli przy jednoczesnym równoważeniu udziałów rodzeństwa.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">⛪ 67. Sukcesja po Archidiakonie S. Wężykowskim i Transakcje Miejskie (skany #404–#405, #414, #416–#417)</h2>
          <div class="card-content">
            <p>Łacińskie wpisy w procesie ks. proboszcza <strong>Jana Rogalowskiego</strong> jako sukcesora śp. archidiakona kraśnickiego <strong>Sobestiana Wężykowskiego</strong> (<code>#414, #416–#417</code>) oraz przekreślona sprzedaż placu w Rynku przy ul. <strong>Żydowskiej</strong> przez wdowę szl. <strong>Barbarę Piotrowską</strong> zborowi żydowskiemu za <code>110 złp</code> za konsensem zamkowym (<code>#405</code>) oświetlają relacje majątkowe duchowieństwa, szlachty i gminy żydowskiej.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🧵 68. Mobilność Rzemieślnicza i Sieć Jarmarczna: Lublin, Goraj, Modliborzyce, Rzeczyca (skany #408–#409, #411–#413)</h2>
          <div class="card-content">
            <p>Akta z początku <strong>1683 r.</strong> potwierdzają powiązania gospodarcze i rodzinne Kraśnika z <strong>Lublinem</strong> (szewc <strong>Maciej Luboniecki</strong> z żoną <strong>Moniką Kościerzanką</strong>, <code>#408–#409</code>), <strong>Gorajem</strong> i jarmarkiem w <strong>Modliborzycach</strong> (dług <code>55 złp</code> za dwie kopy skór baranich, <code>#412</code>), <strong>Rzeczycą</strong> (wójt <strong>Korzeń</strong>, <code>#411</code>) oraz wsią <strong>Łany</strong> (<code>#413</code>).</p>
          </div>
        </article>'''"""

assert "        </article>'''\nmain_data_json" in src, "Nie znaleziono kotwicy kart analitycznych!"
src = src.replace("        </article>'''\nmain_data_json", new_cards + "\nmain_data_json", 1)

with open("generate_j21_html_part17_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Wygenerowano generate_j21_html_part17_authentic.py")
