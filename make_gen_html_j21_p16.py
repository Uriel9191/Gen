# -*- coding: utf-8 -*-
with open("generate_j21_html_part15_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

src = src.replace("main_data_j21_part15.json", "main_data_j21_part16.json")
src = src.replace("gen_data_j21_part15.json", "gen_data_j21_part16.json")
src = src.replace("Partie 1–15 (skany 1–375 z 606)", "Partie 1–16 (skany 1–400 z 606)")
src = src.replace("Partie 1–15: skany 1–375 z 606 (fol. 1r–188v) • AP Lublin", "Partie 1–16: skany 1–400 z 606 (fol. 1r–201v) • AP Lublin")

new_chapters = """        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LXI: Spory Listopadowe 1682 r., Bójka na Weselu u Mośka i Wyrok po Torturach Andrzeja Macala (skany 376–383)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 189r–192v</code> obejmują wydarzenia listopada <strong>1682 r.</strong>: dług <strong>Stanisława Soleckiego</strong> i <strong>Wojciecha Borowskiego</strong> u Żyda <strong>Heliasza Korzennika</strong> (<code>70 złp 18 gr [?]</code>, <code>#376, #379</code>), wzajemne oskarżenia <strong>Kazimierza Waszkowskiego</strong> z ławnikiem <strong>Tomaszem Pazikiewicem</strong> (<code>#377, #379–#380</code>) oraz wyrok skazujący <strong>Stefana Strycharza</strong> za wszczęcie bójki ze szklanicą przeciw <strong>Mikołajowi Mularzowi</strong> na weselu u Żyda <strong>Mośka</strong> (<code>#380–#381</code>). Punktem kulminacyjnym tej części jest dekret połączonego sądu radzieckiego i wójtowskiego z 26 listopada 1682 r. (<code>#382–#383</code>): po odbyciu tortur <strong>Andrzej Macal</strong> wytrzymał kwestie bez przyznania się, wobec czego został uwolniony z więzienia przy poręczeniu czterech mieszczan (ławnik <strong>Jan Grzymała</strong>, <strong>Wojciech Kominkowic</strong>, <strong>Jakub Lisek</strong>, <strong>Sobestian Siadkowski</strong>), a Żyd <strong>Xender</strong> wniósł apelację do pani dożywotniej Kraśnika <strong>Doroty Zamoyskiej</strong>.</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LXII: Rezygnacje Grudnia 1682 r., Testament Marianny Szafrankowej i Furmani na Śląsku (skany 384–391)</h2>
          <div class="chapter-content">
            <p>Grudzień <strong>1682 r.</strong> (<code>fol. 193r–196v</code>) przyniósł ożywiony obrót ziemią: <strong>Elżbieta Kuczewiczowa</strong> sprzedała połowę niwy <em>Grzymałowskiej</em> <strong>Szymonowi Kosińskiemu</strong> za <code>50 złp</code> (<code>#384–#385</code>), <strong>Stanisław Reszka</strong> odstąpił ogród <em>Węgłowski</em> na Podlesiu rajcy <strong>Stanisławowi Grymuszce</strong> za <code>100 złp</code>, a <strong>Stanisław Kawrocki</strong> sprzedał część roli na niwie <em>Łęczyńskiej</em> <strong>Maciejowi Peonikowi</strong> za <code>36 złp</code> (<code>#386</code>). Na <code>#390</code> uwolniony niedawno <strong>Andrzej Macal</strong> sprzedał swój plac przy ulicy <strong>Lubelskiej</strong> Żydowi <strong>Berkowi Koplowiczowi</strong> za <code>60 złp</code>. Ponadto spisano testament wdowy <strong>Marianny Szafrankowej</strong> z podziałem ćwierci roli między trzech synów (<code>#388</code>) oraz wyrok w sprawie długu furmana <strong>Sobestiana Maślarczyka</strong>, który odbywał podróże handlowe do <strong>Żmigrodu</strong> i <strong>Wrocławia</strong> na Śląsku (<code>#389</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LXIII: Otwarcie Roku Sądowego 1683, Egzekucja u W. Kogaya i Bójka w Bramie Murowanej (skany 392–395)</h2>
          <div class="chapter-content">
            <p>Po świątecznej limitacji (<code>#391</code>) karta <code>fol. 197r</code> (<code>#392</code>) otwiera uroczyście akta roku <strong>1683</strong> pierwszą sesją Wielkiego Sądu Gajonego w dniu 8 stycznia pod przewodnictwem wójta <strong>Walentego Janaszkowica</strong>. W pierwszych dniach stycznia rozpatrywano głośną sprawę bójki podczas egzekucji cechowej w domu garbarza <strong>Wojciecha Kogaya</strong> o dług za skóry Żyda <strong>Heliasza Korzennika</strong> (<code>#387, #393–#394</code>), zakończoną wyrokiem połączonego sądu skazującym Kogaya na grzywny i publiczne przeprosiny w cechu wobec <strong>Wojciecha Borowskiego</strong> (<code>#400</code>). Równolegle na <code>#395–#396</code> przeprowadzono pięcioosobową inkwizycję w sprawie bójki na jarmarku w Trzech Króli w <strong>Bramie Murowanej</strong> między <strong>Wojciechem Kanaszkowicem</strong> a Żydami <strong>Feliksem</strong> i <strong>Gąsiorkiem</strong>.</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LXIV: Proces z Opola o 110 złp po Furmanie z Tarnogrodu, Poręczenie za J. Grudniewica i Czynsze Szpitalne (skany 396–400)</h2>
          <div class="chapter-content">
            <p>W połowie stycznia <strong>1683 r.</strong> (<code>fol. 199r–201v</code>, z brakiem klatki <code>fol. 200v</code>) toczył się międzyregionalny proces mieszczanina opolskiego <strong>Macieja Dankiewica</strong> przeciwko <strong>Maciejowi Pielaszkiewiczowi</strong> z Kraśnika o dług <code>110 złp</code> po zmarłym <strong>Wojciechu Furmanie</strong> z <strong>Tarnogrodu</strong> (<code>#396–#397</code>). W związku z tym długiem uwolniono z więzienia <strong>Jana Grudniewica</strong> za zbiorową poręką sześciu obywateli kraśnickich (<strong>P. Kominkowski</strong>, <strong>S. Kawrocki</strong>, <strong>W. Kominkowic</strong>, <strong>W. Borowski</strong>, <strong>J. Młynarczyk</strong>, <strong>W. Chudzik</strong>) oraz własnoręcznym podpisem Jana, jego ojca <strong>Bartłomieja</strong> i żony <strong>Zofii</strong> (<code>#398</code>). Końcowe wpisy stycznia 1683 r. dotyczą ochrony dochodów szpitala kraśnickiego przed dłużnikami <strong>Grzegorzem Polakiem</strong> (<code>100 złp</code>) i <strong>Sobestianem Bąbem</strong> (<code>#399</code>).</p>
          </div>
        </article>'''"""

assert "        </article>'''\n\nanalytics_html" in src, "Nie znaleziono kotwicy monografii!"
src = src.replace("        </article>'''\n\nanalytics_html", new_chapters + "\n\nanalytics_html", 1)

new_cards = """        </article>

        <article class="analytic-card">
          <h2 class="card-title">⛓️ 61. Wytrzymanie Tortur przez Andrzeja Macala i Apelacja do Doroty Zamoyskiej (skany #382–#383, #390)</h2>
          <div class="card-content">
            <p>Unikatowy zapis procedury karnej: <strong>Andrzej Macal</strong> przetrwał <em>extraordinarias quaestiones</em> bez przyznania się do winy, co skutkowało jego uwolnieniem przez połączony sąd radziecko-wójtowski za poręką czterech mieszczan oraz dopuszczeniem apelacji Żyda <strong>Xendra</strong> do pani dożywotniej Kraśnika <strong>Doroty Zamoyskiej</strong> (<code>#382–#383</code>). Trzy tygodnie później Macal sprzedał swój plac przy ul. Lubelskiej Żydowi <strong>Berkowi Koplowiczowi</strong> za <code>60 złp</code> (<code>#390</code>).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🚚 62. Dalekosiężne Kontakty Handlowe: Furmani we Wrocławiu i Żmigrodzie oraz Długi z Opola i Tarnogrodu (skany #389, #396–#398)</h2>
          <div class="card-content">
            <p>Zeznania w sprawie furmana <strong>Sobestiana Maślarczyka</strong> kursującego do <strong>Żmigrodu</strong> i <strong>Wrocławia</strong> na Śląsku (<code>#389</code>) oraz proces <strong>Macieja Dankiewica</strong> z <strong>Opola</strong> o <code>110 złp</code> po <strong>Wojciechu Furmanie</strong> z <strong>Tarnogrodu</strong> (<code>#396–#398</code>) potwierdzają udział kraśnickich przewoźników w ponadregionalnym handlu Rzeczypospolitej ze Śląskiem.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">📜 63. Testament Marianny Szafrankowej i Topografia Rolna Podlesia (skany #384, #386, #388)</h2>
          <div class="card-content">
            <p>Testament wdowy <strong>Marianny Szafrankowej</strong> rozdzielający ćwierć roli między trzech synów i wyznaczający opiekuna (<code>#388</code>) oraz transakcje na niwie <em>Grzymałowskiej</em> (<code>50 złp</code>, <code>#384</code>), ogrodzie <em>Węgłowskim</em> (<code>100 złp</code>) i niwie <em>Łęczyńskiej</em> na Podlesiu (<code>36 złp</code>, <code>#386</code>) dostarczają cennych danych o strukturze własności i sieci rodzinnej przedmieść Kraśnika.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🛡️ 64. Egzekucja Cechowa u Garbarza W. Kogaya i Konflikt w Bramie Murowanej (skany #387, #393–#395, #400)</h2>
          <div class="card-content">
            <p>Sprawa pobicia wysłanników cechowych <strong>Wojciecha Borowskiego</strong> i <strong>Stanisława Soleckiego</strong> podczas egzekucji długu za skóry Żyda <strong>Heliasza</strong> u garbarza <strong>Wojciecha Kogaya</strong> (<code>#387, #393–#394, #400</code>) oraz bójka w <strong>Bramie Murowanej</strong> na jarmarku Trzech Króli 1683 r. (<code>#395–#396</code>) obrazują napięcia towarzyszące egzekucjom sądowym i handlowi jarmarcznemu.</p>
          </div>
        </article>'''"""

assert "        </article>'''\nmain_data_json" in src, "Nie znaleziono kotwicy kart analitycznych!"
src = src.replace("        </article>'''\nmain_data_json", new_cards + "\nmain_data_json", 1)

with open("generate_j21_html_part16_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Wygenerowano generate_j21_html_part16_authentic.py")
