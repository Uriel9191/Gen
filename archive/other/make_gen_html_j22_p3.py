# -*- coding: utf-8 -*-
with open("generate_j22_html_part2_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

src = src.replace("main_data_j22_part2.json", "main_data_j22_part3.json")
src = src.replace("gen_data_j22_part2.json", "gen_data_j22_part3.json")
src = src.replace("Partie 1–2 (skany 1–50 z 143)", "Partie 1–3 (skany 1–75 z 143)")
src = src.replace("Partie 1–2: skany 1–50 z 143 (fol. 1v–24v + metryki) • AP Lublin", "Partie 1–3: skany 1–75 z 143 (fol. 1v–52v + metryki) • AP Lublin")

new_chapters = """        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział IX: Koniec Składki z 1667 r. — Spory o Grunty i Przekazanie Prokonsulatu Grzegorzowi Foxowi (skany 51–58)</h2>
          <div class="chapter-content">
            <p>Ostatnie karty XVII-wiecznej składki z lipca–września <strong>1667 r.</strong> (<code>fol. 25r–28v</code>, skany <code>#51–#58</code>) przynoszą wyroki w sporach rolnych przedmieść: skazanie <strong>Tomasza Starybrata</strong> na areszt i <code>5 grzywien</code> za zabór żyta z kóp <strong>Sebastiana Dubaja</strong> (<code>#51</code>), ukaranie <strong>Bartłomieja Kowaliczka [Kowalika?]</strong> za samowolne zaoranie ogrodu <strong>Kaspra Świątka</strong> (<code>#52–#53</code>), utrzymanie <strong>Krzysztofa Troycaka</strong> przy posesji gruntu sierocego wobec zaniedbań opiekunów <strong>Sebastiana Balusika</strong>, <strong>Jana Grymuzy</strong> i <strong>Sebastiana Wzgorkowica</strong> (<code>#53–#54</code>) oraz areszt zboża w ogrodzie <strong>Matyjasza Pielińskiego</strong> na rzecz wdowy <strong>Maryny Kederkiny [Kederkowej?]</strong> (<code>#56–#57</code>). Dnia <strong>24 września 1667 r.</strong> (<code>#58</code>) burmistrz <strong>Stanisław Nawrocki</strong> złożył urząd prokonsula w porządku elekcyjnym i przekazał skrzynkę oraz stalową pieczęć miejską <strong>Grzegorzowi Foxowi</strong>.</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział X: Kodykologiczny Przeskok o 130 Lat — Kraśnik pod Zaborem Austriackim w 1795–1806 r. (skany 59–64)</h2>
          <div class="chapter-content">
            <p>Od karty <code>fol. 29r</code> (<code>#59</code>) księga przeskakuje z roku <strong>1667</strong> bezpośrednio do schyłku XVIII i początku XIX wieku (<strong>1795–1806</strong>) w realiach Galicji Zachodniej (stemple skarbowe austriackie <em>Sechs Kreutzer</em> i opłaty w krajcarach). Dnia <strong>1 maja 1799 r.</strong> promotor Bractwa Różańca Świętego ks. <strong>Antoni Cieszkowski [Cieślikowski?]</strong> i podskarbi <strong>Wojciech Pilaszkiewicz</strong> skwitowali wójta <strong>Błażeja Chruścielewskiego</strong> oraz prezydentów <strong>Jakóba Gąskę</strong>, <strong>Marcina Wilczyńskiego</strong>, <strong>Walentego Pilaszkiewicza</strong> i <strong>Stanisława Sadowskiego</strong> ze spłaty <code>250 złp</code> pożyczonych w <strong>1797 r.</strong> na kupno domu dla pisarza miejskiego <strong>Jakóba Świerczyńskiego</strong> (<code>#59</code>). Zachowały się także akty rodzinne i majątkowe: kwit sukcesyjny <strong>Walentego Potkiewicza</strong> na <code>100 złp</code> (<code>#60</code>), sprzedaż placu przy ul. żydowskiej przez <strong>Szmulka Lejzorowicza</strong> zięciowi <strong>Jakóbowi Dawidowiczowi</strong> (<code>#61</code>), wycena domu po zm. <strong>Macieju Bubaczku [Bubałku?]</strong> na <code>150 złp</code> z udziałem majstra ciesielskiego <strong>Szymona Brudkowskiego</strong> (<code>#64</code>) oraz ewikcja na <code>300 złp</code> szewców <strong>Macieja i Jadwigi Pielachów</strong> z 7 V <strong>1805 r.</strong> (<code>#63</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XI: Depozyty Sieroce, Panny Franciszkanki Krakowskie i Pomiary Dzielnicy Żydowskiej (skany 65–72)</h2>
          <div class="chapter-content">
            <p>Akta z lat <strong>1797–1806</strong> ukazują funkcjonowanie jurysdykcji dominikalnej Ordynacji Zamoyskiej (justycjariusze <strong>Franciszek Kramota</strong> i <strong>Sierpiński</strong>) oraz opiekę nad kapitałami małoletnich: zrzeczenie się przez <strong>Łucyę 1mo voto Pielaszkiewiczową, 2do voto Grzybkową</strong> praw do połowy chałupy Nr <code>171</code> na rzecz syna <strong>Walentego</strong> (<code>#65</code>), skrypt <strong>Jędrzeja Janoszka</strong> na <code>80 złp</code> z depozytu sierot po <strong>Józefie Kozie</strong> na 5% rocznie (<code>#66</code>), ewikcja <strong>Franciszka Szulika [Julika?]</strong> na <code>200 złp</code> dla małoletnich sióstr <strong>Katarzyny i Maryanny</strong> na 10% rocznie (<code>#71</code>) oraz kupno chałupy Nr <code>104</code> w Miedziance sąsiadującej z folwarkiem <strong>Panien Franciszkanek Krakowskich</strong> przez <strong>Aleksandra i Maryannę Grądków</strong> za <code>150 złp</code> (<code>#67</code>). Szczególną wartość topograficzną ma ekstrakt wizji z <strong>15 II 1797 r.</strong> (<code>#72</code>) dokumentujący pomiary placów za domami <strong>Ajsyka Herckowicza</strong>, <strong>Berka Leyzerowicza</strong>, <strong>Herszka Krawca</strong> i <strong>Mendla Abramowicza Czapnika</strong> na wniosek <strong>Henryka Leyzora</strong>.</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XII: Rozliczenia Spadkowe 1798 r. i Suplika Petrykowskich o Szkody Wojsk Węgierskich w 1795 r. (skany 73–75)</h2>
          <div class="chapter-content">
            <p>Zamykające Partię 3 dokumenty z <strong>1798 r.</strong> i <strong>1795 r.</strong> ilustrują zarówno prywatne komplanacje rodzinne, jak i obciążenia wojenne miasta w chwili III rozbioru Polski. Dnia <strong>6 X 1798 r.</strong> <strong>Rozalia z Łępów Michałowa Żurawowa [Zuzawowa?]</strong> skwitowała braci <strong>Augustyna i Michała Łępów</strong> ze <code>130 złp</code> spłaty spadkowej (<code>#73</code>), a <strong>Michał i Agnieszka Petrykowscy</strong> w suplice z jesieni <strong>1795 r.</strong> (z dwoma rezolucjami z 16 IX i 30 X 1795 r., <code>#74–#75</code>) domagali się zwrotu <code>43 złp</code> pozostałych w urzędzie po spłacie <code>300 złp</code> długów zm. <strong>Antoniego Petrykowskiego</strong> — pochodzących ze szkód wyrządzonych na łące przez przejeżdżających <strong>Węgrów</strong> (<code>28 złp</code>) oraz sprzedaży potrawu <strong>Maciejowi Kępie</strong> (<code>15 złp</code>).</p>
          </div>
        </article>'''"""

assert "        </article>'''\n\nanalytics_html" in src, "Nie znaleziono kotwicy monografii!"
src = src.replace("        </article>'''\n\nanalytics_html", new_chapters + "\n\nanalytics_html", 1)

new_cards = """        </article>

        <article class="analytic-card">
          <h2 class="card-title">🕰️ 9. Przeskok Chronologiczny 1667 → 1799 w Jednej Księdze Klockowej (skany #58–#59)</h2>
          <div class="card-content">
            <p>Po przekazaniu prokonsulatu <strong>Grzegorzowi Foxowi</strong> 24 IX <strong>1667 r.</strong> (<code>#58</code>) księga przeskakuje o ponad 130 lat do kwitacji z 1 V <strong>1799 r.</strong> (<code>#59</code>), potwierdzając złożenie tomu z odrębnych składek XVII-wiecznych i austriackich z lat <strong>1795–1807</strong>.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🏘️ 10. Topografia Dzielnicy Żydowskiej Kraśnika w 1797 i 1800 r. (skany #61, #72)</h2>
          <div class="card-content">
            <p>Wizja gruntowa z 15 II <strong>1797 r.</strong> dla <strong>Henryka Leyzora</strong> (<code>#72</code>) oraz sprzedaż placu przez <strong>Szmulka Lejzorowicza</strong> zięciowi <strong>Jakóbowi Dawidowiczowi</strong> (14 VIII <strong>1800</strong>, <code>#61</code>) precyzyjnie lokalizują domy i działki przy drodze tylnej i wałach (<code>16 × 36</code> oraz <code>24 × 32</code> łokcie).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">💰 11. Kredyt Sierocy (5% i 10%) i Dom dla Pisarza Miejskiego J. Świerczyńskiego (skany #59, #63, #66, #71)</h2>
          <div class="card-content">
            <p>Władze miejskie w <strong>1797–1799 r.</strong> spłaciły Bractwu Różańca Św. <code>250 złp</code> pożyczki na zakup domu dla pisarza <strong>Jakóba Świerczyńskiego</strong> (<code>#59</code>), a depozyty sierot lokowano na procent <code>5%</code> (<strong>J. Janoszek</strong>, <code>80 złp</code>) lub <code>10%</code> (<strong>F. Szulik</strong>, <code>200 złp</code>).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🐎 12. Wojska Węgierskie w Kraśniku Jesienią 1795 r. w Suplice Petrykowskich (skany #74–#75)</h2>
          <div class="card-content">
            <p>Suplika <strong>Michała i Agnieszki Petrykowskich</strong> z IX–X <strong>1795 r.</strong> dokumentuje przejazd oddziałów węgierskich (austriackich) w okresie III rozbioru i wycenę strat w trawie łąkowej na <code>28 złp</code> obok sprzedaży potrawu <strong>Maciejowi Kępie</strong> za <code>15 złp</code>.</p>
          </div>
        </article>'''"""

assert "        </article>'''\nmain_data_json" in src, "Nie znaleziono kotwicy kart analitycznych!"
src = src.replace("        </article>'''\nmain_data_json", new_cards + "\nmain_data_json", 1)

with open("generate_j22_html_part3_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Wygenerowano generate_j22_html_part3_authentic.py")
