# -*- coding: utf-8 -*-
with open("generate_j21_html_part4_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

src = src.replace("main_data_j21_part4.json", "main_data_j21_part5.json")
src = src.replace("gen_data_j21_part4.json", "gen_data_j21_part5.json")
src = src.replace("Partie 1–4 (skany 1–100 z 606)", "Partie 1–5 (skany 1–125 z 606)")
src = src.replace("Partie 1–4: skany 1–100 z 606 (fol. 1r–48v) • AP Lublin", "Partie 1–5: skany 1–125 z 606 (fol. 1r–61r) • AP Lublin")

new_chapters = """        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XVII: Procesy z Początku 1672 r. i Drugie Podpalenie (Krzysztof Troicki vs Balaj, skany 101–104)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 49r–50v</code> domykają serię spraw z zimy 1672 r. (luty): proces <strong>Adama Zdeba</strong> z rajcą <strong>Michałem Dubielowicem</strong> o wieprza zakończony uwolnieniem pozwanego (<code>#101–#102</code>), wielki wyrok w sporze <strong>Bartłomieja Rodzonka</strong> z <strong>Stanisławem i Zuzanną Majerowskimi</strong> (<code>#101</code>) oraz wyrok z <code>#104</code> skazujący <strong>Marynę Balajową</strong> na <code>2 tygodnie</code> więzienia i grzywnę za oszczerstwa wobec ławnika <strong>Błażeja Kołodziejczyka</strong>. Szczególną wartość ma manifestacja <strong>Krzysztofa Troickiego</strong> oraz braci <strong>Sebastiana Pacanowskiego i Pawła Tonkowskiego</strong> z 10 II 1672 r. (<code>#102–#103</code>), ujawniająca kolejne podpalenie domu w Kraśniku dokonane z namowy <strong>Jana Balaja</strong>.</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XVIII: Najazd Chorągwi Starosty Wolbromskiego i Uchwała o Pożyczce 600 złp (skany 105–110)</h2>
          <div class="chapter-content">
            <p>Od skanu <code>#105</code> (<code>fol. 51r</code>) księga przechodzi do akt z lata <strong>1673 r.</strong>, otwierając się dekretem spadkowym <strong>Katarzyny Kiliankowej</strong> (<code>100 złp</code> długu u Żydów i <code>15 kóp</code> żyta) oraz kontraktem sprzedaży ćwierci roli <em>Grzebieniowskiej</em> za <code>60 złp</code> przez <strong>Reginę Olechową</strong> <strong>Jakubowi Wardęszce</strong> (<code>#106–#107</code>). Kulminacją tej części jest dramatyczny protokół z <strong>25 VI 1673 r.</strong> (<code>#108–#109</code>): zbrojny najazd chorągwi starosty wolbromskiego <strong>Psarskiego</strong> pod dowództwem namiestnika <strong>Dobroskiego</strong>, który cisnął o ziemię uniwersał hetmana polnego koronnego, kazał wybić kłódkę w bramie miejskiej i porąbał mieszczan (m.in. burmistrza <strong>Wawrzyńca Zydkowicza</strong>, <strong>Tomasza Kochańskiego</strong>, kowala <strong>Jana Kamieńskiego</strong>) oraz Żydów (<strong>Jakuba Horowicza</strong> i <strong>Abrahama Nechę</strong>). W odpowiedzi na ciężary wojenne pospólstwo uchwaliło w domu burmistrza <strong>Wojciecha Kurewica</strong> <em>Laudum Commune</em> o zaciągnięciu <code>600 złp</code> pożyczki u proboszcza kraśnickiego na podymne i wyprawę wojenną (<code>#110</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XIX: Procesy Kryminalne i Ułaskawienia — Grudzieńek, Muszka i Głuszek z Rzeczycy (skany 111–118, 125)</h2>
          <div class="chapter-content">
            <p>Czerwiec i lipiec 1673 r. przyniosły trzy głośne procesy o kradzież z udziałem egzekutora i pręgierza miejskiego. <strong>Jan Grudzieńek</strong> (syn kuśnierza Bartosza), oskarżony przez wdowę <strong>Zofię Kołodziejczykową</strong> i wdowę <strong>Pańkową</strong> o okradzenie skrzyń ze złota, srebra i <code>20 złp</code>, po wyroku na tortury został ułaskawiony od gardła na <code>30 plag</code> pod pręgierzem i <code>12 niedziel</code> więzienia w Bramie Krakowskiej, podczas gdy paserkę <strong>Zofię Janową</strong> wywołano z miasta (<code>#111–#113, #125</code>). Złodziej <strong>Piotr Muszka</strong> otrzymał <code>50 plag</code> pod pręgierzem za kradzież u <strong>Moniki Oraśkowicowej</strong> (<code>#113–#114</code>), a poddany z Rzeczycy <strong>Wawrzyniec Głuszek</strong>, skazany pierwotnie na śmierć na szubienicy za wspólnictwo z Balajem i kradzieże u <strong>Macieja Cukielki</strong> oraz <strong>Wojciecha Szumny</strong> z Pasieki (<code>#115–#116</code>), uzyskał ułaskawienie (<em>Relaxatio Decreti</em>) na <code>60 plag</code>, leżenie krzyżem w kościele i porękę kilkunastu gospodarzy z Rzeczycy i Pasieki (<code>#118</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XX: Bunt Chłopski Przeciw Akcyzie i Taksa Robotników Żniwnych 1673 r. (skany 119–124)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 58r–60v</code> dokumentują napięcia społeczno-podatkowe lata 1673 r.: wybuch buntu chłopów na targu w Kraśniku przeciw poborcy akcyzy, rajcy <strong>Stanisławowi Nawrockiemu</strong>, podburzanych przez Żyda <strong>Szymona Joska</strong> arendarza blinowskiego hasłem o zniesieniu akcyzy w Lublinie (<code>#119–#121</code>). Obie strony złożyły wzajemne protestacje i przesłuchały świadków z Kraśnika, Opoki, Rzeczycy, Rudnika Małego i Chrzanowa. Obok protestacji ławnika <strong>Jana Chrzelewskiego</strong> o zdeptanie <code>24</code> zagonów zboża (<code>#122</code>) i taksy kożuszka przez Żyda <strong>Dawida Muszę</strong> na <code>14 złp 11 gr</code> (<code>#123</code>), skan <code>#124</code> zachował unikatowe <em>Laudum Commune</em> ustalające maksymalne dniówki żniwne pod vadium <code>20 grzywien</code>: <code>10 gr</code> za dzień od sierpa (<code>8 gr</code> z obiadem) oraz <code>9 gr</code> do kosy.</p>
          </div>
        </article>'''"""

assert "        </article>'''\n\nanalytics_html" in src, "Nie znale znaleziono kotwicy monografii!" if False else "Nie znaleziono kotwicy monografii!"
src = src.replace("        </article>'''\n\nanalytics_html", new_chapters + "\n\nanalytics_html", 1)

new_cards = """        </article>

        <article class="analytic-card">
          <h2 class="card-title">⚔️ 17. Zbrojny Najazd Chorągwi Starosty Wolbromskiego na Kraśnik (25 VI 1673, skany #108–#109, #114)</h2>
          <div class="card-content">
            <p>Protokół z 25 VI 1673 r. utrwalił rzucenie o ziemię uniwersału hetmańskiego przez namiestnika <strong>Dobroskiego</strong>, wybicie wrót bramy miejskiej i porąbanie mieszczan (z burmistrzem <strong>W. Zydkowiczem</strong> na czele) oraz Żydów (<strong>J. Horowicza</strong> i <strong>A. Nechy</strong>). Echem najazdu jest też proces <strong>Tomasza Kochańskiego</strong> przeciw młynarzowi <strong>W. Łazińskiemu</strong> o otwarcie furtki przy młynie (<code>#114</code>).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">⚖️ 18. Prawo Karne w Praktyce: Tortury, Pręgierz i Ułaskawienia w 1673 r. (skany #111–#118, #125)</h2>
          <div class="card-content">
            <p>Wyroki z czerwca i lipca 1673 r. pokazują pełne spektrum miejskiej represji karnej: wyrok na tortury i <code>30 plag</code> pod pręgierzem dla <strong>Jana Grudzieńka</strong> (z banicją paserki <strong>Zofii Janowej</strong>), <code>50 plag</code> dla <strong>Piotra Muszki</strong> oraz zamianę kary szubienicy na <code>60 plag</code> i publiczną pokutę w kościele dla <strong>Wawrzyńca Głuszka</strong> z Rzeczycy za poręczeniem dwóch gromad wiejskich.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🔥 19. Bunt Podatkowy na Targu Przeciw Akcyzie (skany #119–#121)</h2>
          <div class="card-content">
            <p>Konflikt między rajcą <strong>Stanisławem Nawrockim</strong> a Żydem <strong>Szymonem Joskiem</strong> arendarzem blinowskim z lipca 1673 r. ukazuje mechanizm zbiorowego oporu podatkowego chłopów na targu kraśnickim, ucieczkę poborcy do kościoła przed tłumem oraz wzajemne obdukcje i zeznania kilkunastu świadków z sąsiednich wsi.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🌾 20. Gospodarka Wojenna: Pożyczka 600 złp i Taksa Płac Żniwnych 1673 r. (skany #110, #124)</h2>
          <div class="card-content">
            <p>Dwa <em>Lauda Communia</em> z 1673 r. dokumentują zarząd kryzysowy miasta: zaciągnięcie <code>600 złp</code> pożyczki u proboszcza kraśnickiego na podymne i wyprawę wojenną (<code>#110</code>) oraz urzędową regulację stawek dniówkowych w żniwa (<code>10 gr</code> / <code>8 gr</code> za sierp, <code>9 gr</code> za kosę pod karą <code>20 grzywien</code>, <code>#124</code>).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">📌 Aneks Badawczy Partii 5 (skany #101–#125, fol. 49r–61r)</h2>
          <div class="card-content">
            <p><strong>Zakres:</strong> <code>25</code> skanów (łącznie <code>125 / 606</code> skanów jednostki), <code>489</code> unikalnych profili genealogicznych (<code>1003</code> wzmianki), <code>0</code> duplikatów tożsamości, <code>100%</code> synchronizacji wariantów onomastycznych. Wyróżniono warianty paleograficzne w nawiasach kwadratowych (m.in. <em>Wielicki [Winiączek?]</em>, <em>Zdeb [Zdebik?]</em>, <em>Sasiolski [Jasielski?]</em>, <em>Oraśkowicowa [Orzechowicowa?]</em>, <em>Dzięcioł [Dziurdzel?]</em>, <em>Chrzelewski [Chrzanowski?]</em>, <em>Karemowski [Karczewski?]</em>).</p>
          </div>
        </article>'''"""

assert "        </article>'''\nmain_data_json" in src, "Nie znaleziono kotwicy kart analitycznych!"
src = src.replace("        </article>'''\nmain_data_json", new_cards + "\nmain_data_json", 1)

with open("generate_j21_html_part5_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Zapisano generate_j21_html_part5_authentic.py")
