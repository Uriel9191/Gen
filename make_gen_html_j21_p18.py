# -*- coding: utf-8 -*-
with open("generate_j21_html_part17_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

src = src.replace("main_data_j21_part17.json", "main_data_j21_part18.json")
src = src.replace("gen_data_j21_part17.json", "gen_data_j21_part18.json")
src = src.replace("Partie 1–17 (skany 1–425 z 606)", "Partie 1–18 (skany 1–450 z 606)")
src = src.replace("Partie 1–17: skany 1–425 z 606 (fol. 1r–214r) • AP Lublin", "Partie 1–18: skany 1–450 z 606 (fol. 1r–227r) • AP Lublin")

new_chapters = """        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LXIX: Spory Przedświąteczne Wiosny 1683 r., Komplanacja M. Macka alias Mularza i Pochodzenie Szafranków z Modliborzyc (skany 426–435)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 214v–219r</code> z przełomu marca i kwietnia <strong>1683 r.</strong> (zakończone wielkanocną <em>Limitatio Causarum</em> do 28 kwietnia, <code>#435</code>) przynoszą szereg ważnych ustaleń genealogiczno-majątkowych. Na <code>#427</code> <strong>Mikołaj Macek alias Mularz</strong> wraz z żoną <strong>Marianną</strong> zawarli w obecności sześciu rozjemców komplanację z <strong>Wojciechem Tuszyńskim</strong> na <code>30 złp</code> (skwitowaną później na <code>60 złp</code>, <code>#433</code>). Zeznania <strong>Marcina Starybrata</strong>, <strong>Kaspra Swietca</strong> i <strong>Tomasza Jajczyka</strong> ujawniły, że bracia <strong>Tomasz i Maciej Szafrankowie</strong> pochodzili z <strong>Modliborzyc</strong> (<code>#429</code>), zaś na <code>#431</code> sąd rozstrzygnął podział kwatery roli po Tomaszu Szafranku między <strong>Elżbietę Majowską</strong> a <strong>Macieja Szafranka</strong>. Odnotowano także relację <strong>Jana Koczuły</strong> z <strong>Budzynia</strong> o rodzinie Kowalików (<code>#432</code>) oraz ustąpienie przez <strong>Konwent Kraśnicki</strong> placu obciążonego sumą <code>100 złp</code> <strong>Szymonowi Soleckiemu</strong> (<code>#433</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LXX: Proces Moniki Kościerzanki Przeciwko Marcinowi Sitarskiemu i Infamia Oraz Jej Kasacja (skany 436–443)</h2>
          <div class="chapter-content">
            <p>W maju i czerwcu <strong>1683 r.</strong> (<code>fol. 220r–223v</code>, z brakiem klatki <code>fol. 219v</code>) dawny rajca <strong>Marcin Sitarski</strong> (<em>Consul Antiquus</em>) dwukrotnie stanął w centrum głośnych procesów. W maju przegrał kontumacyjnie z <strong>Szymonem Soleckim</strong> spór o plac po niegd. <strong>Bełżeckim</strong> i został ogłoszony infamisem (<code>#436</code>), jednak 21 czerwca zdołał skasować wyrok z powodu braku pełnomocnictwa matki Soleckiego (<code>#442–#443</code>). Równolegle 11 czerwca przed połączonym sądem wójtowsko-ławniczo-radzieckim <strong>Monika Kościerzanka</strong> (żona szewca lubelskiego <strong>Macieja Lubowieckiego</strong>) przez pełnomocnika <strong>Wojciecha Dziewanowskiego</strong> dochodziła od Sitarskiego pieniędzy ze sprzedaży domu i placu niegd. <strong>Pawłowi Dzierżkowi</strong> za <code>100 złp</code> (<code>#437–#439</code>). Po złożeniu przysięgi przed krucyfiksem na kolanach (wpisanej na <code>#440–#441</code> z datą <code>1684 [1683?]</code>) Sitarski wypłacił jej brakujące <code>20 złp</code> i otrzymał kwitację na <code>40 złp</code>.</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LXXI: Pręgierz i Gąsior na Ratuszu za Kradzież Koła, Spadek Sówków i Areszt w Cechu Rzeźników (skany 443–449)</h2>
          <div class="chapter-content">
            <p>Lato <strong>1683 r.</strong> (<code>fol. 223v–226v</code>) przyniosło wzorcowy wyrok karny za kradzież mienia gospodarskiego: za zabranie koła wozowego <strong>Szymonowi Tokarczykowi</strong> oraz żelaz płużnych <strong>Maciejowi Bernatkowi</strong> sąd skazał recydywistę <strong>Szymona Starybrata</strong> na siedzenie pod pręgą przez cały tydzień do południa w <em>gąsiorze na Ratuszu</em>, zwrot koła i zapłatę <code>6 złp</code> Bernatkowi (<code>#444–#445</code>). W sprawie sukcesorów zmarłego <strong>Wojciecha Sówki</strong> (<strong>Pawła</strong> i <strong>Maryny</strong> pod opieką <strong>Tomasza Jajczyka</strong>) przeciwko <strong>Stanisławowi Kowalikowi</strong> okazany testament ustalił wysokość zastawu ogrodu na dokładnie <code>5 złp 12 gr</code> (<code>#443, #445–#446</code>). Z kolei w sporze Żyda <strong>Herszkowica</strong> z <strong>Wojciechem Kogayem</strong> o rzeźnika <strong>Stanisława Studzica</strong> (którego brat <strong>Andrzej</strong> wyjechał do <strong>Zamościa</strong>) sąd nałożył areszt na wolną jatkę rzeźniczą wartą <code>50 złp</code> w cechu rzeźników (<code>#446–#447</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LXXII: Proces o Czary w Opolu i Wyrok Śmierci na Małżonków Diaków z Apelacją do Kasztelana Borkowskiego (skany 449–450)</h2>
          <div class="chapter-content">
            <p>Na ostatnich dwóch skanach Partii 18 (<code>fol. 226v–227r</code>, 6 sierpnia <strong>1683 r.</strong>) wpisano wstrząsający dekret sądu radzieckiego i wójtowskiego miasta <strong>Opola</strong> w sprawie wytoczonej przez wdowę <strong>Elżbietę Skokowską</strong> przeciwko małżonkom <strong>Szymonowi i Zofii Diakom</strong> o zgładzenie czarami jej męża, szlachetnego <strong>Andrzeja Skokowskiego</strong> (<code>#449–#450</code>). Mimo że oskarżeni wytrzymali tortury bez przyznania się (a Zofia Diakowa przed torturami dwukrotnie pchnęła się nożem, próbując odebrać sobie życie), sąd uznał ich winę na podstawie zeznań świadków i skazał <strong>Zofię Diakową</strong> jako czarownicę na <strong>spalenie żywcem na stosie</strong>, a jej męża <strong>Szymona Diaka</strong> za współudział na <strong>ścięcie mieczem</strong> (<code>#450</code>). Skazani wnieśli apelację do przebywającego w Opolu pana dziedzicznego, kasztelana połanieckiego <strong>Stanisława Dunina Borkowskiego</strong> (ciąg dalszy w Partii 19).</p>
          </div>
        </article>'''"""

assert "        </article>'''\n\nanalytics_html" in src, "Nie znaleziono kotwicy monografii!"
src = src.replace("        </article>'''\n\nanalytics_html", new_chapters + "\n\nanalytics_html", 1)

new_cards = """        </article>

        <article class="analytic-card">
          <h2 class="card-title">🔥 69. Wyrok Stosu i Ścięcia Mieczem za Czary w Opolu oraz Apelacja do S. D. Borkowskiego (skany #449–#450)</h2>
          <div class="card-content">
            <p>Wpisany z datą 6 sierpnia <strong>1683 r.</strong> dekret sądu radziecko-wójtowskiego w <strong>Opolu</strong> skazujący <strong>Zofię Diakową</strong> na spalenie żywcem (mimo wytrzymania tortur i próby samobójstwa nożem) oraz <strong>Szymona Diaka</strong> na ścięcie mieczem za zgładzenie czarami szl. <strong>Andrzeja Skokowskiego</strong> ukazuje skrajną surowość procesów o czary i rolę apelacji do kasztelana <strong>Stanisława Dunina Borkowskiego</strong>.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">⛓️ 70. Kara „Gąsiora na Ratuszu” i Kontrola Egzekucji Miejskich (skany #444–#445, #447)</h2>
          <div class="card-content">
            <p>Skazanie recydywisty <strong>Szymona Starybrata</strong> na siedzenie przez cały tydzień do południa w <em>gąsiorze na Ratuszu</em> za kradzież koła wozowego i żelaz płużnych (<code>#445</code>) oraz nałożenie aresztu na jatkę rzeźniczą wartości <code>50 złp</code> w <em>cechu rzeźników</em> (<code>#447</code>) dokumentują praktykę kar hańbiących i zabezpieczeń majątkowych w Kraśniku.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">⚖️ 71. Walka o Honor i Spadek: Infamia Marcina Sitarskiego i Przysięga Moniki Kościerzanki (skany #436–#443)</h2>
          <div class="card-content">
            <p>Zestawienie majowego wyroku kontumacyjnego ogłaszającego dawnego rajcę <strong>Marcina Sitarskiego</strong> infamisem (<code>#436</code>) z jego czerwcową kasacją (<code>#442</code>) oraz szczegółową procedurą przysięgi <strong>Moniki Kościerzanki</strong> na kolanach przed krucyfiksem w sprawie <code>40 złp</code> po <strong>Pawle Dzierżku</strong> (<code>#439–#441</code>) odsłania realia procesowe połączonych sądów kraśnickich.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🧬 72. Odkrycia Genealogiczne: Mikołaj Macek alias Mularz i Pochodzenie Szafranków z Modliborzyc (skany #427, #429, #432)</h2>
          <div class="card-content">
            <p>Akta wiosny <strong>1683 r.</strong> ujawniły pełne nazwisko zięcia Anny Dubielowej — <strong>Mikołaj Macek alias Mularz</strong> (<code>#427</code>), potwierdziły pochodzenie braci <strong>Tomasza i Macieja Szafranków</strong> z <strong>Modliborzyc</strong> (<code>#429</code>) oraz zidentyfikowały <strong>Mariannę Kowalikównę</strong> występującą zamiennie pod nazwiskiem <strong>Smolówna / Smokówna</strong> (<code>#432, #436–#437</code>).</p>
          </div>
        </article>'''"""

assert "        </article>'''\nmain_data_json" in src, "Nie znaleziono kotwicy kart analitycznych!"
src = src.replace("        </article>'''\nmain_data_json", new_cards + "\nmain_data_json", 1)

with open("generate_j21_html_part18_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Wygenerowano generate_j21_html_part18_authentic.py")
