# -*- coding: utf-8 -*-
with open("generate_j21_html_part22_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

src = src.replace("main_data_j21_part22.json", "main_data_j21_part23.json")
src = src.replace("gen_data_j21_part22.json", "gen_data_j21_part23.json")
src = src.replace("Partie 1–22 (skany 1–550 z 606)", "Partie 1–23 (skany 1–575 z 606)")
src = src.replace("Partie 1–22: skany 1–550 z 606 (fol. 1r–278r) • AP Lublin", "Partie 1–23: skany 1–575 z 606 (fol. 1r–290v) • AP Lublin")

new_chapters = """        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LXXXIX: Wielki Proces Stanisława Nawrockiego z Jakubem Wardęgą przed Sądem Złożonym i Apelacja do Pani Dziedziczki (skany 551–563)</h2>
          <div class="chapter-content">
            <p>Partia 23 (<code>fol. 278v–290v</code>, rok <strong>1683</strong>) otwiera się kwitacją <strong>Katarzyny Kiliankowej</strong> (żony <strong>Wawrzyńca</strong>, z opiekunem <strong>Stanisławem Kafarskim</strong>) dla <strong>Grzegorza Łazika [Łozika?]</strong> i przyrodniej siostry <strong>Agnieszki</strong> z <code>25 złp</code> spadku po matce <strong>Zuzannie</strong> primo voto <strong>Czichietkowej [?]</strong>, secundo voto <strong>Stanisławowej Magierowskiej</strong> (<code>#551–#552</code>). Od 5 do 12 maja toczył się rozbudowany proces dawnego rajcy <strong>Stanisława Nawrockiego</strong> przeciwko <strong>Jakubowi Wardędze</strong> o <code>14 złp</code> ze składek publicznych, bezprawne zajęcie bydła oraz zbiegostwo do <strong>Dzierzkowic</strong> (<code>#552–#555, #559–#563</code>). W dniu 12 maja przed szerokim sądem złożonym z udziałem wójtów przedmiejskich (<strong>Krzysztofa Troycaka</strong>, <strong>Pawła Macieja</strong> i <strong>Macieja Lisa</strong>), dziesiętników i starszych pospólstwa skasowano dawny kompromis spisany pod nieobecność wójta <strong>Jana Młodowskiego</strong> (przebywającego we <strong>Gdańsku</strong>), zasądzono od pozwanego <code>26 złp</code> za świnię, <code>15 złp</code> za konia, <code>70 złp</code> i <code>30 złp</code> oraz <code>14 grzywien</code> kary, na co <strong>Wardęga</strong> założył apelację do dziedziczki <strong>Doroty Zamoyskiej</strong> i podstarościego.</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XC: Bunt Młodszych Braci Cechu Kuśnierskiego, Spory Spadkowe i Zeznanie o Zarazie „po Kozakach” (skany 556–558, 563–568)</h2>
          <div class="chapter-content">
            <p>Wpis z 7 maja <strong>1683 r.</strong> utrwalił protestację młodszych braci cechu kuśnierskiego (<strong>Bartłomieja Gnidmowicza [Gnidmiewicza?]</strong>, <strong>Wojciecha Raty [Rafy?]</strong>, <strong>Jana Gnidmowicza</strong> i <strong>Stanisława Lęskowica [Łęskowica?]</strong>) przeciwko cechmistrzowi <strong>Tomaszowi Paszkowicowi</strong> o zadłużenie cechu na kilkaset złotych (<code>#556</code>). Obok toczyły się spory majątkowe: <strong>Stanisława Sadzika</strong> z przyrodnim bratem <strong>Andrzejem Jasiewiczem</strong> o spadek po <strong>Jakubie Sadziku</strong> (<code>#556–#558</code>), <strong>Katarzyny Darszyny [Darzyny?]</strong> z <strong>Wawrzyńcem Piotrowskim</strong> o rolę po zm. <strong>Grzegorzu Sułce</strong> oraz przysięga <strong>Jana Jasiewicza</strong> w sporze z <strong>Szymonem Grząską [Grzązką?]</strong> (<code>#558</code>). Dnia 12 maja ustanowiono kuratorów (prokonsula <strong>Stanisława Grymuzę</strong> i wójta przedmiejskiego <strong>Krzysztofa Troycaka</strong>) dla dóbr nieobecnego <strong>Jana Kulki</strong> na Piasku przeciwko <strong>Szafarzowi [Mensatorowi]</strong> z Urzędowa (<code>#563</code>). Z kolei w procesie <strong>Maryny Smokówny [Kowalikówny]</strong> przeciwko <strong>Andrzejowi Kowalikowi</strong> z Urzędowa leciwa wdowa <strong>Zuzanna Kowalikowa</strong> złożyła przejmujące zeznanie sięgające czasów wielkiej zarazy „po Kozakach”, co pozwoliło sądowi oddalić roszczenie wskutek 40-letniego przedawnienia (<code>#565–#567</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XCI: Oblata Dokumentów Marcina Rymarczyka Spalonych w Pożarze Miasta Kraśnika (skany 569–573)</h2>
          <div class="chapter-content">
            <p>Bezcenne świadectwo dziejów miasta przynosi wpis z 19 maja <strong>1683 r.</strong> (<code>#569–#573</code>), w którym przedmieszczanin <strong>Marcin Rymarczyk</strong> oblatował trzy dawniejsze transakcje z lat <strong>1675</strong> i <strong>1681</strong>, ponieważ jego oryginalne ekstrakty spłonęły podczas wielkiego pożaru całego miasta (<em>cum tempore incendi totius Civitatis igne sunt consumptae</em>). Pierwszy akt z 8 listopada <strong>1675 r.</strong> dokumentuje kupno półćwierci na <strong>Zarzeczu</strong> od <strong>Jana i Anny Wiatrków</strong> za <code>25 złp</code> oraz <code>3</code> zagonów od <strong>Wawrzyńca Myszaka</strong> za <code>7 złp</code> (w sąsiedztwie ról <strong>Tomasza Grudnika [Grudniewica?]</strong> i <strong>Zajączkowskiej</strong>). Drugi zapis z 26 lutego <strong>1681 r.</strong> dotyczy nabycia ogrodu na <strong>Podzamczu</strong> (przy drodze ku Zamczysku, łące <strong>Piotra Kępki</strong> i ogrodzie <strong>Marcina Stadnickiego</strong>) od wdowy <strong>Agnieszki Karbeckiej [Harbeckiej?]</strong> po <strong>Walentym Karbeckim</strong> za <code>20 złp</code> (<code>9 + 11 złp</code>), a trzeci z 3 marca <strong>1681 r.</strong> zawiera kwitację <strong>Wojciecha Butki</strong> na <code>15 złp</code>.</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XCII: Spory o Długi Konwentu, Wyrok Przeciw Sitarskiemu i Protestacja Burmistrza Pilaszkowica (skany 564, 567–569, 574–575)</h2>
          <div class="chapter-content">
            <p>Wśród spraw majątkowych maja i listopada <strong>1683 r.</strong> odnotowano proces <strong>Moniki Kościerzanki</strong> (żony szewca lubelskiego <strong>Macieja Lubowieckiego</strong>, z patronem <strong>Wojciechem Dziewanowskim</strong>) przeciwko <strong>Marcinowi Sitarskiemu</strong> o <code>80 złp</code> ze <code>100 złp</code> z kontraktu po <strong>Pawle Dzierżku</strong> z 26 VII <strong>1657 r.</strong> (<code>#564–#565</code>), zasądzenie <code>4 złp</code> dla <strong>Jakuba Młynarczyka</strong> od <strong>Wawrzyńca Kilianka</strong> (<code>#567–#568</code>), pozew zakrystiana konwentu kraśnickiego ks. <strong>Wojciecha Zataszowicza [Tafiszowicza?]</strong> przeciw <strong>Wojciechowi i Katarzynie Chyłkom</strong> o <code>16 złp</code> po zm. <strong>Grzegorzu Główce</strong> (<code>#568</code>) oraz kontumację <strong>Sitarskiego</strong> wobec <strong>Szymona Soleckiego</strong> o plac po wuju <strong>Andrzeju Bełżeckim</strong> (<code>#569</code>). Na ostatnich dwóch kartach partii (19 listopada <strong>1683 r.</strong>, <code>#574–#575</code>) burmistrz <strong>Maciej Pilaszkowic</strong> oprotestował <strong>Marcina i Mariannę Sitarskich</strong> za odmowę płacenia składki publicznej i znieważenie egzekucji urzędowej, a <strong>Bractwo Różańca Świętego</strong> pozwało wdowę po <strong>Pawle Jurku</strong>, obecnie żonę <strong>Wojciecha Taraska [Puraszka?]</strong>, o wyderkauf od <code>20 złp</code> na Piasku.</p>
          </div>
        </article>'''"""

assert "        </article>'''\n\nanalytics_html" in src, "Nie znaleziono kotwicy monografii!"
src = src.replace("        </article>'''\n\nanalytics_html", new_chapters + "\n\nanalytics_html", 1)

new_cards = """        </article>

        <article class="analytic-card">
          <h2 class="card-title">⚖️ 89. Sąd Złożony, Kompromis Wójta we Gdańsku i Apelacja do Pani Dziedziczki (skany #552–#555, #559–#563)</h2>
          <div class="card-content">
            <p>Proces <strong>Stanisława Nawrockiego</strong> z <strong>Jakubem Wardęgą</strong> (5–12 V <strong>1683</strong>) ukazuje działanie szerokiego sądu złożonego z udziałem trzech wójtów przedmiejskich (<strong>K. Troycaka</strong>, <strong>P. Macieja</strong>, <strong>M. Lisa</strong>) oraz pospólstwa, który skasował kompromis spisany pod nieobecność wójta <strong>Jana Młodowskiego</strong> przebywającego we <strong>Gdańsku</strong> i przyjął apelację do <strong>Doroty Zamoyskiej</strong>.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🔥 90. Świadectwo Wielkiego Pożaru Miasta w Oblatach Marcina Rymarczyka (skany #569–#573)</h2>
          <div class="card-content">
            <p>Dnia 19 V <strong>1683 r.</strong> przedmieszczanin <strong>Marcin Rymarczyk</strong> oblatował trzy dokumenty z <strong>1675 r.</strong> i <strong>1681 r.</strong> (kupno półćwierci na <strong>Zarzeczu</strong> od <strong>J. i A. Wiatrków</strong>, ogrodu na <strong>Podzamczu</strong> od <strong>A. Karbeckiej [Harbeckiej?]</strong> i kwitację <strong>W. Butki</strong>), poświadczając zniszczenie swoich ekstraktów w pożarze całego miasta.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🧤 91. Protestacja Młodszych Braci Cechu Kuśnierskiego Przeciw Cechmistrzowi (skan #556)</h2>
          <div class="card-content">
            <p>Dnia 7 V <strong>1683 r.</strong> czterej młodsi bracia cechu kuśnierskiego (<strong>B. Gnidmowicz [Gnidmiewicz?]</strong>, <strong>W. Rata [Rafa?]</strong>, <strong>J. Gnidmowicz</strong>, <strong>S. Lęskowic [Łęskowic?]</strong>) wnieśli do księgi oficjalny protest przeciw cechmistrzowi <strong>Tomaszowi Paszkowicowi</strong>, oskarżając go o zadłużenie cechu na kilkaset złotych.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🕰️ 92. Pamięć Zarazy „po Kozakach” i 40-letnie Przedawnienie (skany #565–#567)</h2>
          <div class="card-content">
            <p>W sporze spadkowym <strong>Maryny Smokówny [Kowalikówny]</strong> z <strong>Andrzejem Kowalikiem</strong> z Urzędowa zeznanie leciwej wdowy <strong>Zuzanny Kowalikowej</strong> przywołało czasy wielkiego powietrza „po Kozakach” i losy braci <strong>Grzegorza i Wojciecha Kowalików</strong>, stanowiąc podstawę do orzeczenia 40-letniego przedawnienia.</p>
          </div>
        </article>'''"""

assert "        </article>'''\nmain_data_json" in src, "Nie znaleziono kotwicy kart analitycznych!"
src = src.replace("        </article>'''\nmain_data_json", new_cards + "\nmain_data_json", 1)

with open("generate_j21_html_part23_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Wygenerowano generate_j21_html_part23_authentic.py")
