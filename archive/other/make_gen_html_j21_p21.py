# -*- coding: utf-8 -*-
with open("generate_j21_html_part20_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

src = src.replace("main_data_j21_part20.json", "main_data_j21_part21.json")
src = src.replace("gen_data_j21_part20.json", "gen_data_j21_part21.json")
src = src.replace("Partie 1–20 (skany 1–500 z 606)", "Partie 1–21 (skany 1–525 z 606)")
src = src.replace("Partie 1–20: skany 1–500 z 606 (fol. 1r–252r) • AP Lublin", "Partie 1–21: skany 1–525 z 606 (fol. 1r–265r) • AP Lublin")

new_chapters = """        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LXXXI: Wyrok na Rękojemców Jana Grudniewicza, Cedula Przysięgi Sitarskiego i Wielka Komplanacja Pilaszkowica z Nawrockim (skany 501–510, 514, 522)</h2>
          <div class="chapter-content">
            <p>Sierpień <strong>1684 r.</strong> (<code>fol. 252v–257v</code>) przyniósł rozstrzygnięcie dwóch najgłośniejszych procesów cywilno-publicznych w mieście. Dnia 9 sierpnia sąd nakazał solidarnym rękojemcom zbiegłego za sfałszowanie cyrografu <strong>Jana Grudniewicza</strong> — w tym <strong>Stanisławowi Nawrockiemu</strong>, młynarzowi miejskiemu <strong>Wojciechowi Boszkowicowi [Roszkowicowi?]</strong> i <strong>Wojciechowi Kominkowicowi</strong> — spłacić dług <strong>Maciejowi Pilaszkowicowi</strong> z prawem regresu do dóbr Jana i <strong>Bartłomieja Grudniewiczów</strong> (<code>#502–#503</code>), co po czterech pozwach woźnego <strong>Jana Dębnickiego</strong> (<code>#506–#507, #510, #515</code>) doprowadziło 22 września do przysądzenia rękojemcom intromisji w dom i pola Grudniewiczów (<code>#522</code>). Równolegle 11 sierpnia <strong>Marcin Sitarski</strong> złożył przed krucyfiksem przysięgę przeciw <strong>Ablikowi Żydowi</strong> o <code>40 złp</code> wójta urzędowskiego <strong>Piotra Poniatowskiego</strong> (<code>#505</code>, z wszytą oryginalną cedulą brudnopisu roty na <code>k. 259</code>, <code>#514</code>), a 21 sierpnia zawarto formalną komplanację między <strong>Stanisławem Nawrockim</strong> a burmistrzem <strong>Maciejem Pilaszkowicem</strong> (wypłata <code>30 złp + 5 złp</code> dla Nawrockiego, umorzenie zarzutu o <code>1200 złp</code> pod vadium <code>50 grzywien</code>, <code>#509</code>), choć jej wykonanie wywołało już 27 września kolejną protestację Nawrockiego (<code>#525</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LXXXII: Obdukcje Ran, Kradzieże Zboża i Wielki Zatarg Sąsiedzki Bartoszków ze Świetkową (skany 506, 508, 511–513, 516–520)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 255r–262v</code> dokumentują wyjątkowe nasilenie sporów obyczajowych i przemocy sąsiedzkiej późnym latem <strong>1684 r.</strong> Odnotowano m.in. ciężkie pobicie <strong>Mikołaja Rączkowica</strong> przez <strong>Marcina Sitarskiego</strong> (<code>#506</code>), kradzież snopów żyta przez <strong>Szymona Chmielarczyka</strong> ukaranego kuną z zawieszeniem snopków nad głową (<code>#508</code>), zeznania <strong>Jana Tokarza</strong> o czeladzi żołnierskiej z <strong>Bielusem</strong> zabierającej zboże (<code>#512–#513</code>) oraz pobicie <strong>Jana Kłopotka</strong> przez <strong>Macieja Peonika</strong> (<code>#516–#517, #520</code>). Najobszerniejszą serię obdukcji i zeznań (<strong>Zofia Młynarzonka</strong>, <strong>Wojciech Łysko</strong>, młynarka grzebienna, <strong>Katarzyna Szadzikówna</strong>) wywołała krwawa bójka na grobli młyńskiej między <strong>Dorotą i Wojciechem Bartoszkami</strong> a wdową <strong>Świetkową</strong>, <strong>Kasprowną</strong> i <strong>Stanisławem Babiarczykiem</strong>, zakończona 15 września wyrokiem aresztu i dwóch niedziel więzienia na skarbnicy (<code>#511–#513, #515, #518–#520</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LXXXIII: Śledztwo w Sprawie Podpalenia Młyna Grzebiennego i Kondemnata na Marcina Sitarskiego (skany 515, 517–519)</h2>
          <div class="chapter-content">
            <p>We wrześniu <strong>1684 r.</strong> sąd kraśnicki przeprowadził pilną inkwizycję w sprawie nocnego podpalenia <strong>młyna grzebiennego</strong>: świadek <strong>Wojciech Rzepka</strong> zeznał pod przysięgą na krucyfiks, jak wraz z chłopcem wdowy <strong>Konopacikowej</strong> dostrzegł ogień na rogu komory i zdołał go ugasić przed rozprzestrzenieniem się pożaru (<code>#519</code>). W tych samych dniach dawny rajca <strong>Marcin Sitarski</strong> poniósł dotkliwą porażkę kontumacyjną w sporze z mieszczaninem żydowskim <strong>Fersikiem Koplem</strong> o <code>15 złp</code>, <code>5 łokci</code> falandryszu i pół łyżki srebrnej — wobec trzykrotnego niestawiennictwa sąd zasądził zwrot długu, <code>20 grzywien</code> na miasto, <code>6 grzywien</code> na szpital oraz zagroził banicją i osadzeniem w więzieniu na skarbnicy (<code>#515, #517–#518</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LXXXIV: Protestacja o Gwałt w Bóżnicy Kraśnickiej oraz Sprawa Bójki z Woźnym Miejskim Janem Dębnickim (skany 521–525)</h2>
          <div class="chapter-content">
            <p>Ostatnie karty Partii 21 (<code>fol. 263r–265r</code>, 20–27 IX <strong>1684 r.</strong>) przynoszą dramatyczną protestację gminy żydowskiej w Kraśniku przeciwko <strong>Pochwacie [Pochwatce?]</strong>, <strong>Piotrowi</strong> i <strong>Kebeszy [Kebedzynie?]</strong> z pomocnikami o nocne wtargnięcie do szkoły/bóżnicy, rozbicie wielkiej świecy, trzech lichtarzy i zabranie obrusa oraz przedmiotów kultu (<code>#521</code>). Tego samego dnia odnotowano skargę przeciw Żydom <strong>Majerowi i Stomie [Słomie?]</strong> o szarpanie pod kościołem (<code>#521</code>), a 22 września sąd wydał surowy wyrok w sprawie pobicia i znieważenia woźnego miejskiego <strong>Jana Dębnickiego</strong> przez <strong>Magierowskiego</strong> i jego córkę (zeznania <strong>Stanisława Sołeckiego</strong>, <strong>Stanisława Nawrockiego</strong>, <strong>Karola Malisza</strong> i <strong>Felixa Judy</strong>): Magierowski został skazany na <code>20 grzywien</code> i <code>2 niedziele</code> więzienia oraz przeprosiny w asyście <strong>6 mężów</strong>, a jego córka na <code>5 grzywien</code> i więzienie na skarbnicy (<code>#523–#524</code>).</p>
          </div>
        </article>'''"""

assert "        </article>'''\n\nanalytics_html" in src, "Nie znaleziono kotwicy monografii!"
src = src.replace("        </article>'''\n\nanalytics_html", new_chapters + "\n\nanalytics_html", 1)

new_cards = """        </article>

        <article class="analytic-card">
          <h2 class="card-title">📜 81. Wszyta Oryginalna Cedula Przysięgi Marcina Sitarskiego (k. 259, skany #505, #514)</h2>
          <div class="card-content">
            <p>Pomiędzy <code>fol. 258v</code> a <code>260r</code> zachowała się wszyta oryginalna karteczka (<code>k. 259</code>) z brudnopisem roty przysięgi <strong>Marcina Sitarskiego</strong> w sprawie z <strong>Ablikiem Żydem</strong> o <code>40 złp</code> za woły wójta urzędowskiego <strong>Piotra Poniatowskiego</strong> — rzadki zabytek warsztatu kancelarii kraśnickiej z <strong>1684 r.</strong></p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🔥 82. Inkwizycja o Podpalenie Młyna Grzebiennego i Gwałt w Bóżnicy Kraśnickiej (skany #519, #521)</h2>
          <div class="card-content">
            <p>Wrześniowe akta <strong>1684 r.</strong> dokumentują dwa poważne incydenty bezpieczeństwa publicznego: śledztwo pod przysięgą na krucyfiks w sprawie podpalenia <strong>młyna grzebiennego</strong> (zeznanie <strong>Wojciecha Rzepki</strong>, <code>#519</code>) oraz protestację Żydów kraśnickich z płaczem o nocne wtargnięcie do bóżnicy i zniszczenie świecy oraz lichtarzy (<code>#521</code>).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🤝 83. Wielka Komplanacja Pilaszkowica z Nawrockim i Egzekucja na Dobrach Grudniewiczów (skany #502–#503, #509, #522, #525)</h2>
          <div class="card-content">
            <p>Po wyroku z 9 VIII <strong>1684 r.</strong> obciążającym solidarnych rękojemców <strong>Jana Grudniewicza</strong> i intromisji w jego dobra (<code>#522</code>), burmistrz <strong>Maciej Pilaszkowic</strong> i <strong>Stanisław Nawrocki</strong> zawarli 21 VIII formalną ugodę pod vadium <code>50 grzywien</code> (<code>#509</code>), która już 27 IX wywołała protestację o niewypłacone <code>30 złp</code> (<code>#525</code>).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">⚖️ 84. Ochrona Autorytetu Woźnego Miejskiego i Kary Kłodowe / Hańbiące (skany #508, #518, #523–#524)</h2>
          <div class="card-content">
            <p>Wyrok z 21 VIII nakazał złodziejowi żyta <strong>Sz. Chmielarczykowi</strong> siedzieć w kunie z zawieszonymi nad głową snopkami (<code>#508</code>), zaś pobicie i oplucie woźnego <strong>Jana Dębnickiego</strong> przez <strong>Magierowskiego</strong> i jego córkę spotkało się z karą <code>25 grzywien</code> łącznych, więzieniem na skarbnicy i przeprosinami z udziałem <strong>6 mężów</strong> (<code>#523–#524</code>).</p>
          </div>
        </article>'''"""

assert "        </article>'''\nmain_data_json" in src, "Nie znaleziono kotwicy kart analitycznych!"
src = src.replace("        </article>'''\nmain_data_json", new_cards + "\nmain_data_json", 1)

with open("generate_j21_html_part21_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Wygenerowano generate_j21_html_part21_authentic.py")