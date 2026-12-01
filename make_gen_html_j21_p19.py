# -*- coding: utf-8 -*-
with open("generate_j21_html_part18_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

src = src.replace("main_data_j21_part18.json", "main_data_j21_part19.json")
src = src.replace("gen_data_j21_part18.json", "gen_data_j21_part19.json")
src = src.replace("Partie 1–18 (skany 1–450 z 606)", "Partie 1–19 (skany 1–475 z 606)")
src = src.replace("Partie 1–18: skany 1–450 z 606 (fol. 1r–227r) • AP Lublin", "Partie 1–19: skany 1–475 z 606 (fol. 1r–239v) • AP Lublin")

new_chapters = """        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LXXIII: Finał Procesu o Czary z Opola — Śmierć Zofii Diakowej i Przysięga Kaucjonalna Szymona Diaka (skany 451–454)</h2>
          <div class="chapter-content">
            <p>Na kartach <code>fol. 227v–229r</code> zapisano zakończenie głośnego procesu o czary przeciw małżonkom Diakom z Opola. Kasztelan połaniecki <strong>Stanisław Dunin Borkowski</strong> (zapisany tu jako <em>Sutaniecki [Połanieckiego?]</em>) po rozpatrzeniu apelacji zatwierdził dekret sądu opolskiego, wstrzymał egzekucję na <code>20 dni</code> i odesłał obwinionych do więzienia w <strong>Kraśniku</strong> (<code>#451</code>). Gdy przed wykonaniem wyroku <strong>Zofia Diakowa</strong> zmarła w więzieniu kraśnickim, wdowa <strong>Elżbieta Skokowska</strong> odstąpiła od konwikcji jej męża <strong>Szymona Diaka</strong>. Podczas przesłuchania 17 sierpnia <strong>1683 r.</strong> Diak zeznał o zabobonnych modlitwach żony pod krucyfiksem i w kościele na śmierć <strong>Jana Skokowskiego</strong> oraz o czarach z mlekiem (<code>#452–#453</code>), po czym złożył przed krucyfiksem na kolanach przysięgę oczyszczającą i kaucjonalną (<em>de non laedendo</em>), odzyskując wolność (<code>#454</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LXXIV: Sprawa Małżeńska Wojciecha Nawoyskiego, Kontrakty Gruntowe i Przeskok Chronologiczny do 1684 r. (skany 455–461)</h2>
          <div class="chapter-content">
            <p>W drugiej połowie sierpnia <strong>1683 r.</strong> (<code>fol. 229v–231v</code>) sąd kraśnicki rozpatrzył areszt <strong>Macieja Psikita [Pszkiet?]</strong> na półćwierci roli Psikitowskiej na Zarzeczu przeciw <strong>Wawrzyńcowi Kiliankowi</strong> (<code>#455–#456</code>), sprzedaż ogrodu na Podzamczu przez <strong>Wojciecha Butkę</strong> na rzecz <strong>Marcina Rymarczyka</strong> za <code>15 złp</code> (<code>#458</code>) oraz targ opiekuńczy <strong>Stanisława Grymuzy</strong> i <strong>Krzysztofa Troycaka</strong> o ćwierć roli po zm. <strong>Janie Sułce</strong> za <code>70 złp</code> (<code>#459</code>). Niezwykłą wartość obyczajową ma sprawa <strong>Wojciecha Nawoyskiego</strong> ze wsi <em>Sienadowska [Strzadowska?]</em>, który po kilkunastu latach służby i niewoli powrócił i pozwał <strong>Mikołaja Kuczmańskiego</strong> oraz swoją żonę o 3-letnie nieślubne współżycie; sąd nakazał żonie powrót do pierwszego ślubnego męża (<code>#456–#457</code>). Od <code>fol. 232r</code> (<code>#460</code>) księga przeskakuje do sesji letnich <strong>1684 r.</strong> (spory o szkody w zbożu, niezagrodzenie zagrody i podkupienie wieprza przez <strong>Michała Pietrowskiego</strong>, <code>#460–#461</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LXXV: Taksacja Roli Zdebiowskiej, Sesje Wiosenne 1684 r. i Proces o Bezprawne Represalia w Chmielowie (skany 462–472)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 233r–238r</code> dokumentują wiosenne posiedzenia sądu z <strong>1684 r.</strong> (m.in. taksację ćwierci roli <em>Zdebiowskiej</em> na Zarzeczu na <code>80 złp</code>, w tym <code>50 złp</code> wyderkaufu dla <strong>Bractwa Różańca Świętego</strong>, <code>#462–#463</code>; wielkanocną limitację sądów z 14 IV 1684 r. i dług <code>42 złp</code> za woły, <code>#465</code>). Kulminacją prawniczą partii jest obszerny wyrok sądu złożonego radziecko-wójtowsko-ławniczego z 15 marca <strong>1684 r.</strong> w sprawie <strong>Grzegorza Gurskiego [Surskiego?]</strong> i <strong>Jana Pękaja [Pekaya?]</strong> przeciw rajcy <strong>Maciejowi Pilaszkowicowi</strong> (<code>#466–#472</code>). Sąd uwolnił Pilaszkowica od roszczeń poręczycieli, potępił <strong>Macieja/Jana Zdankowica</strong> oraz urząd chmielowski za bezprawne represalia i zakucie mieszczanina kraśnickiego w łańcuch, przywołując zasadę <em>Actor debet sequi forum Rei</em> oraz autorytet <strong>Justusa Lipsiusa</strong> (<em>Centuria IV, Observatio 9 i 16</em>), i zastrzegł protestację miasta Kraśnika do <strong>Trybunału Koronnego</strong> (<code>#470–#472</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LXXVI: Spory Rzemieślnicze i Konflikt Burmistrza Macieja Pilaszkowica z Rajcą Stanisławem Nawrockim (skany 472–475)</h2>
          <div class="chapter-content">
            <p>Końcowe karty Partii 19 (<code>fol. 238r–239v</code>, 15 marca <strong>1684 r.</strong>) ukazują z jednej strony spór mularza kraśnickiego <strong>Mikołaja Mauckrowicza [Manckrowicza?]</strong> z <strong>Janem Cieślą</strong> o <code>9 złp</code> długu przejętego rzekomo u mularza <strong>Wojciecha Antoniego Krakowczyka</strong> z <strong>Modliborzyc</strong> (<code>#472–#473</code>), z drugiej zaś ostry konflikt wewnątrz elity władzy Kraśnika. Burmistrz <strong>Maciej Pilaszkowic</strong> pozwał dawnego rajcę <strong>Stanisława Nawrockiego</strong> i innych rękojemców <strong>Jana Grudniewicza</strong> (<code>#473–#474</code>), a następnie oskarżył Nawrockiego o zniewagi i pomówienie o rozbiórkę domu. W odpowiedzi Nawrocki zarzucił burmistrzowi oskarżenie go o rzekome kosztowanie miasta na <code>1200 złp</code> i nazwanie go zdrajcą (<code>#475</code>). Na dole ostatniego skanu wpisano początek asekuracji ławnika <strong>Jana Grymuzy</strong> dla Żyda <strong>Herszka Wigdora</strong>.</p>
          </div>
        </article>'''"""

assert "        </article>'''\n\nanalytics_html" in src, "Nie znaleziono kotwicy monografii!"
src = src.replace("        </article>'''\n\nanalytics_html", new_chapters + "\n\nanalytics_html", 1)

new_cards = """        </article>

        <article class="analytic-card">
          <h2 class="card-title">⚖️ 73. Cytacje Justusa Lipsiusa w Dekrecie Sądu Złożonego i Obrona przed Represaliami (skany #466–#472)</h2>
          <div class="card-content">
            <p>Wyrok połączonego sądu radziecko-wójtowsko-ławniczego z 15 III <strong>1684 r.</strong> w sprawie aresztu <strong>Macieja Pilaszkowica</strong> w Chmielowie przez <strong>Zdankowica</strong> wyróżnia się wyjątkową erudycyjnością: powołuje wprost dzieło <strong>Justusa Lipsiusa</strong> (<em>Cent. IV, Obs. 9 i 16</em>), prawo koronne i magdeburskie, kierując protestację miasta Kraśnika aż do <strong>Trybunału Koronnego</strong>.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🕯️ 74. Zakończenie Procesu o Czary z Opola: Śmierć Zofii Diakowej i Przysięga Szymona Diaka (skany #451–#454)</h2>
          <div class="card-content">
            <p>Po odesłaniu skazanych przez kasztelana <strong>Stanisława Dunina Borkowskiego</strong> do Kraśnika <strong>Zofia Diakowa</strong> zmarła w więzieniu przed egzekucją, natomiast <strong>Szymon Diak</strong> 17 VIII <strong>1683 r.</strong> uzyskał uwolnienie po odstąpieniu <strong>Elżbiety Skokowskiej</strong> oraz złożeniu przysięgi oczyszczającej i kaucjonalnej <em>de non laedendo</em> przed krucyfiksem.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">💔 75. Powrót z Niewoli po Kilkunastu Latach: Sprawa Małżeńska Wojciecha Nawoyskiego (skany #456–#457)</h2>
          <div class="card-content">
            <p>Wyjątkowy wpis obyczajowy z 18 VIII <strong>1683 r.</strong> dokumentuje powrót poddanego <strong>Wojciecha Nawoyskiego</strong> ze wsi <em>Sienadowska [Strzadowska?]</em> po kilkunastu latach służby i niewoli oraz wyrok sądu miejskiego nakazujący jego żonie opuszczenie <strong>Mikołaja Kuczmańskiego</strong> i powrót do pierwszego ślubnego męża.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🏛️ 76. Konflikt na Szczytach Władzy Kraśnika i Rzemieślnicy z Modliborzyc (skany #472–#475)</h2>
          <div class="card-content">
            <p>Sesja z 15 III <strong>1684 r.</strong> odsłania ostry spór między burmistrzem <strong>Maciejem Pilaszkowicem</strong> a dawnym rajcą <strong>Stanisławem Nawrockim</strong> (wzajemne zarzuty zniewag, rozebrania domu i kosztowania miasta na <code>1200 złp</code>) oraz kontakty budowlane mularza kraśnickiego <strong>Mikołaja Mauckrowicza</strong> z mularzem <strong>Wojciechem Antonim Krakowczykiem</strong> z <strong>Modliborzyc</strong> (<code>#472–#473</code>).</p>
          </div>
        </article>'''"""

assert "        </article>'''\nmain_data_json" in src, "Nie znaleziono kotwicy kart analitycznych!"
src = src.replace("        </article>'''\nmain_data_json", new_cards + "\nmain_data_json", 1)

with open("generate_j21_html_part19_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Wygenerowano generate_j21_html_part19_authentic.py")