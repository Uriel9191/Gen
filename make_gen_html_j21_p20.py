# -*- coding: utf-8 -*-
with open("generate_j21_html_part19_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

src = src.replace("main_data_j21_part19.json", "main_data_j21_part20.json")
src = src.replace("gen_data_j21_part19.json", "gen_data_j21_part20.json")
src = src.replace("Partie 1–19 (skany 1–475 z 606)", "Partie 1–20 (skany 1–500 z 606)")
src = src.replace("Partie 1–19: skany 1–475 z 606 (fol. 1r–239v) • AP Lublin", "Partie 1–20: skany 1–500 z 606 (fol. 1r–252r) • AP Lublin")

new_chapters = """        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LXXVII: Regulacja Spływu Wody na Przedmieściu Piasek i Rzemieślnicze Spory Marca 1684 r. (skany 476–485)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 240r–244v</code> z 17–20 marca <strong>1684 r.</strong> przynoszą szczegółowy obraz sąsiedzkiej gospodarki wodnej i rzemiosła. Po oględzinach pól <strong>Jakuba i Wojciecha Wardęgów</strong> oraz <strong>Tomasza Jajczyka</strong> (<code>#476</code>) i oddaleniu skargi Jajczyka (<code>#480–#481</code>) siedmioosobowa deputacja urzędowa z podwojcim <strong>Pawłem Konkowskim</strong> i wójtami przedmiejskimi wyznaczyła na przedmieściu <strong>Piasek</strong> dokładnie <strong>9 wspólnych miedzów</strong> (<em>meatus aquae</em>) od gruntów Jajczyka i <strong>Bartłomieja Rodzonka</strong> po grunty <strong>Łazarzyńskiego</strong> i <strong>Wawrzyńskiego</strong> pod karą <code>10 grzywien toties quoties</code> za tamowanie wody (<code>#482–#483</code>). Równolegle sąd rozstrzygnął spór towarzysza szewskiego <strong>Błażeja Stachowicza</strong> z szewcem <strong>Wojciechem Nogajem</strong> o pobicie i myto zarobne (<code>#477</code>), sprawę <strong>Maryny Grotowej</strong> z zięciem szewcem <strong>Sebastianem Koreckim</strong> o bawełnicę, spódnicę i skrzynię po zmarłej córce (<code>#478</code>) oraz proces <strong>Stanisława Pochwaty [Pochwały?]</strong> z <strong>Jakubem Lisem</strong> o <code>15 złp</code> za konia (<code>#477, #484–#486</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LXXVIII: Eskalacja Konfliktu Pilaszkowica z Nawrockim — Świadkowie Żydowscy, Wizja Domu i Szewcy Kraśniccy (skany 478–487, 491–492)</h2>
          <div class="chapter-content">
            <p>Spór burmistrza <strong>Macieja Pilaszkowica</strong> z dawnym rajcą <strong>Stanisławem Nawrockim</strong> zdominował księgę wiosną i latem <strong>1684 r.</strong> Żydowscy obywatele kraśniccy <strong>Felix Juda</strong> i <strong>Icyk [Ileyzyk?]</strong> zeznali pod przysięgą składaną w bóżnicy, że słyszeli pod domem Pilaszkowica wzajemne oskarżenia o zabranie miejskich <code>1200 złp</code> oraz rozebranie domu (<code>#478–#479</code>), co potwierdził pod przysięgą <strong>Tomasz Jajczyk</strong> (<code>#479–#480</code>). Wizja urzędowa w domu Pilaszkowica (z udziałem żydowskich lokatorów <strong>Moszkowicza</strong> i <strong>Herszka</strong>) ujawniła wbudowane drzewo sosnowe i dębowe oraz sporną szafę (<code>#481–#482</code>). Z kolei szewcy <strong>Wojciech Kominkowic</strong>, <strong>Wojciech Nogaj</strong> i <strong>Tomasz Koczanowski</strong> oraz rajca <strong>Jan Barankowic</strong> zeznali 22 marca i 28 lipca o wynoszeniu drzewa, tarcic i gontów z domu Nawrockiego, arendzie jego ogrodu na Podlesiu oraz sprzedaży stodoły <strong>Walentemu Błotnickiemu</strong> za <code>5 złp 15 gr</code> (<code>#486–#487, #497</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LXXIX: Sesje Lipcowe 1684 r. — Sprawa Żyda Ablika, Dział Łąki Sadzików i Wyrok o Jabłonkę (skany 488–498)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 246r–251r</code> (5–28 lipca <strong>1684 r.</strong>) dokumentują m.in. spór <strong>Niewiernego Ablika [Andrzeja Abla]</strong> Żyda z <strong>Marcinem Sitarskim</strong> o <code>40 złp</code> dla szl. <strong>Piotra Poniatowskiego</strong>, zakończony przysięgą cielesną Sitarskiego i apelacją Żyda na marginesie (<code>#489–#490</code>), a także wielowątkowy proces działowy sióstr <strong>Katarzyny Pławnikowej</strong> i <strong>Agnieszki Łyskowej [Łyszkowej?]</strong> przeciw bratu <strong>Grzegorzowi Sadzikowi [Siadzikowi?]</strong> o łąkę ojczystą wykupioną z długów po nieboszczyku <strong>Wawrzyńcu Sadziku</strong> (<code>#492–#494</code>). Odnotowano także szereg drobnych dekretów i dylacji: <strong>Macieja Rzepki [Kępki?]</strong> z <strong>Wawrzyńcem Dudkiem</strong> o <code>6 złp</code> podatków z roli (<code>#494</code>), wygraną <strong>Tomasza Jajczyka</strong> z <strong>Janem Smoczkiem</strong> o przywłaszczenie <code>3 łokci</code> gruntu w ogrodzie z jabłonką (<code>#495, #498</code>) oraz kontumację zbiegłego <strong>Jana Tkaczyka</strong> skazanego na <code>12 grzywien</code> i więzienie (<code>#497</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LXXX: Procesy Przełomu Lipca i Sierpnia 1684 r. oraz Kondemnata Rękojemców Grudniewicza (skany 496–500)</h2>
          <div class="chapter-content">
            <p>Na ostatnich kartach Partii 20 (<code>fol. 250r–252r</code>, 21 VII – 7 VIII <strong>1684 r.</strong>) burmistrz <strong>Maciej Pilaszkowic</strong> uzyskał kondemnatę na nieobecnych rękojemców <strong>Jana Grudniewicza</strong>, z wyraźnym wyłączeniem obecnego przed sądem podwojcigo <strong>Pawła Konkowskiego</strong> (<code>#499</code>). Równolegle toczył się przewlekły spór <strong>Marcina Sitarskiego</strong> z <strong>Wojciechem Dziewanowskim [Dzierżanowskim?]</strong> (odroczony z powodu ciężkiej choroby żony pozwanego, <code>#496, #499–#500</code>) oraz kolejne odsłony konfliktu <strong>Nawrockiego</strong> z <strong>Pilaszkowicem</strong> (oblata pisma na <code>#491</code>, wzmianka o Trybunale Lubelskim na <code>#492</code>, zniesienie kontumacji i wyznaczenie terminu zawitego na <code>#499–#500</code>).</p>
          </div>
        </article>'''"""

assert "        </article>'''\n\nanalytics_html" in src, "Nie znaleziono kotwicy monografii!"
src = src.replace("        </article>'''\n\nanalytics_html", new_chapters + "\n\nanalytics_html", 1)

new_cards = """        </article>

        <article class="analytic-card">
          <h2 class="card-title">🌊 77. Dziewięć Miedzów Wodnych na Przedmieściu Piasek (17 III 1684, skany #476, #480–#483)</h2>
          <div class="card-content">
            <p>Unikatowy protokół siedmioosobowej deputacji miejsko-przedmiejskiej (z udziałem podwojcigo <strong>P. Konkowskiego</strong> i wójtów przedmiejskich) wyznaczył dokładnie <strong>9 wspólnych miedzów</strong> odpływu wody na przedmieściu <strong>Piasek</strong> między osiemnastoma sąsiadującymi gruntami pod karą <code>10 grzywien toties quoties</code>.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🕎 78. Świadkowie Żydowscy Przysięgający w Bóżnicy w Sporze Chrześcijańskich Rajców (skany #478–#479, #481–#482)</h2>
          <div class="card-content">
            <p>W głośnym sporze burmistrza <strong>M. Pilaszkowica</strong> ze <strong>St. Nawrockim</strong> zeznawali pod przysięgą w bóżnicy obywatele żydowscy <strong>Felix Juda</strong> i <strong>Icyk</strong>, zaś w budynku Pilaszkowica odnotowano żydowskich lokatorów <strong>Moszkowicza</strong> i <strong>Herszka</strong>, co ukazuje ścisłe sąsiedztwo i wiarygodność procesową Żydów w Kraśniku w <strong>1684 r.</strong></p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">👞 79. Środowisko Szewców i Ślusarzy Kraśnickich w Zeznaniach i Wyrokach (skany #477–#478, #484, #486–#487)</h2>
          <div class="card-content">
            <p>Akta marca <strong>1684 r.</strong> dokumentują cały krąg rzemieślników kraśnickich: towarzysza szewskiego <strong>Błażeja Stachowicza</strong>, szewców <strong>Wojciecha Nogaja</strong>, <strong>Sebastiana Koreckiego</strong>, <strong>Wojciecha Kominkowica</strong> i <strong>Tomasza Koczanowskiego</strong> oraz ślusarza <strong>Stanisława Kaczorkowicza</strong> (<code>#484</code>).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🌳 80. Spadek Działowy Sadzików, Sprawa o Jabłonkę i Żyd Ablik vs Sitarski (skany #489–#495, #498)</h2>
          <div class="card-content">
            <p>Sesje lipcowe <strong>1684 r.</strong> przynoszą m.in. spór <strong>Niewiernego Ablika</strong> z <strong>M. Sitarskim</strong> o <code>40 złp</code> dla <strong>Piotra Poniatowskiego</strong> (<code>#489–#490</code>), proces sióstr <strong>Pławnikowej i Łyskowej</strong> z bratem <strong>G. Sadzikiem</strong> o wykupioną łąkę ojcowską (<code>#492–#494</code>) oraz wyrok o zagarnięcie <code>3 łokci</code> ogrodu z jabłonką (<code>#498</code>).</p>
          </div>
        </article>'''"""

assert "        </article>'''\nmain_data_json" in src, "Nie znaleziono kotwicy kart analitycznych!"
src = src.replace("        </article>'''\nmain_data_json", new_cards + "\nmain_data_json", 1)

with open("generate_j21_html_part20_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Wygenerowano generate_j21_html_part20_authentic.py")