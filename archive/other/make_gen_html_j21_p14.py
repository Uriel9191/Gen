# -*- coding: utf-8 -*-
with open("generate_j21_html_part13_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

src = src.replace("main_data_j21_part13.json", "main_data_j21_part14.json")
src = src.replace("gen_data_j21_part13.json", "gen_data_j21_part14.json")
src = src.replace("Partie 1–13 (skany 1–325 z 606)", "Partie 1–14 (skany 1–350 z 606)")
src = src.replace("Partie 1–13: skany 1–325 z 606 (fol. 1r–163v) • AP Lublin", "Partie 1–14: skany 1–350 z 606 (fol. 1r–176r) • AP Lublin")

new_chapters = """        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LIII: Spór o Konie Pośmiertne St. Kawrockiego, Bójki i Żniwa Lata 1682 r. (skany 326–331)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 164r–166v</code> otwierają serię letnich sesji z <strong>1682 r.</strong>: zeznanie <strong>Tomasza Jajczyka</strong> o płocie między Kurelem a Kołakowskim, protestację i obdukcję ran chłopa <strong>Stefana Nosidły</strong> ze wsi <strong>Błonie</strong> pobitego przez rodzonego brata <strong>Jana Nosidłę</strong> (<code>#326</code>) oraz kontynuację procesu o konie zabrane przez <strong>Jakuba Wardęgę</strong> po zmarłym <strong>Stanisławie Kawrockim</strong> (<code>#327–#328</code>). Po zeznaniach <strong>Wawrzyńca Bachowskiego</strong>, <strong>Andrzeja Chmarowica</strong> i <strong>Alberta Lisa</strong> oraz oszacowaniu obu koni na <code>70 złp [?]</code> przez przysięgłych taksatorów <strong>Macieja Pielaszkiewicza</strong> i <strong>Stanisława Krupkę</strong>, sąd miejski odesłał sprawę do sądu zamkowego i podstarościego (<code>#328</code>). Lipiec przyniósł także obdukcję ran <strong>Jana Grudniowica</strong> przeciwko <strong>Janowi Majowskiemu alias Lymbarowi</strong> i <strong>Wojciechowi Foxikowi</strong> (<code>#330</code>), protestację <strong>Andrzeja Macala</strong> przeciw braciom <strong>Soleckim</strong> oraz zeznania Żydów <strong>Mośka</strong> i <strong>Lemla</strong> w sprawie bójki <strong>Bartłomieja Grudnia</strong> z <strong>Cieszkowicem</strong> (<code>#331</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LIV: Limitatio Causarum na Czas Żniw, Wielki Sąd Gajony Sierpnia i Transakcja na Podlesiu (skany 332–338)</h2>
          <div class="chapter-content">
            <p>W połowie sierpnia <strong>1682 r.</strong> wójt kraśnicki <strong>Walenty Janaszkowic</strong> wydał <em>Limitatio Causarum</em> — zawieszenie zwykłych sądów z powodu pilnych robót żniwnych aż do środy po św. Bartłomieju (<code>#334</code>). W tym czasie przeprowadzono jedynie wizję graniczną ławników <strong>Pawła Norkowskiego</strong> i <strong>Jana Chrzelewskiego</strong> w domu młynarza <strong>Wojciecha Łacińskiego</strong> na granicy z gruntem żydowskim (<code>#334</code>). Obrady wznowiono 31 sierpnia na <em>Wielkim Sądzie Gajonym</em> (<code>#335</code>), po czym na początku września zaprotokołowano potrójny areszt ławnika <strong>Tomasza Pazikiewica</strong> na gruncie P. Sikorskiego zwanym <em>Błam</em> przeciw <strong>Monice Niużkiewiczowej</strong> oraz sprzedaż placu i ogrodu na <strong>Przedmieściu Podleśnym</strong> przez wdowę <strong>Jadwigę Jerecbuscową</strong> i opiekuna <strong>Wawrzyńca Dudka</strong> na rzecz <strong>Augustyna i Elżbiety Cwieczków</strong> za <code>50 złp</code> (<code>#337</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LV: Proces Konwentu Kraśnickiego z Rajcą Marcinem Sitarskim o Skradzioną Czapkę i Oskarżenia o Czary (skany 339–346)</h2>
          <div class="chapter-content">
            <p>Wrzesień <strong>1682 r.</strong> (<code>fol. 170v–174r</code>) zdominował głośny proces przeora konwentu kraśnickiego przeciwko rajcy <strong>Marcinowi Sitarskiemu</strong> w sprawie czapki ze srebrnymi krzyżykami skradzionej z zakrystii (<code>#343–#344, #346</code>). Świadkowie (<strong>Ewa Gorlicka</strong>, mieszczanin <strong>Michał</strong>, <strong>Anna Baszkowska</strong>) zeznali o <code>5 złp</code> na wykupienie czapki oraz rozmowach w domu Sitarskich, co doprowadziło do dekretu nakazującego Sitarskiemu zwrot czapki lub zapłatę jej wartości i kosztów konwentowi (<code>#346</code>). Równolegle małżonkowie <strong>Wojciech i Zofia Kominkowicowie</strong> złożyli manifestację przeciwko żonie rajcy, <strong>Mariannie Sitarskiej</strong>, oskarżając ją o dwuletnie uwodzenie ich syna <strong>Szymona</strong> oraz podawanie mu podejrzanych korzeni i ziół (<code>#344</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LVI: Bójki Karczemne u Żyda Mośka i Heliasza, Obdukcja Kowali oraz Spór P. Chmarowica z M. Peonikiem (skany 347–350)</h2>
          <div class="chapter-content">
            <p>Ostatnie karty Partii 14 (<code>fol. 174v–176r</code>) przynoszą ugodę majątkową <strong>Krystyny Mazurowej alias Kujonkowej</strong> z bratem <strong>Tomaszem Haburem</strong> (<code>#347</code>) oraz obdukcję ran kowala <strong>Stanisława Małkowiczowica</strong> pobitego w gospodzie przez drugiego kowala <strong>Jana Ryceka</strong> (<code>#347–#348</code>). W sprawie o spasienie łąki <em>Grochowskiej</em> i zniesławienie sąd skazał <strong>Macieja Peonika</strong> na przeprosiny rajcy <strong>Pawła Chmarowica</strong> w obecności sześciu osób (<code>#349</code>). Całość zamyka wielowątkowy spór między <strong>Marcinem i Marianną Sitarskimi</strong> a <strong>Józefem Rabackim</strong>, <strong>Maciejem Pałką</strong>, <strong>Maciejem Raimakiem</strong> i <strong>Szymonem Soleckim</strong> o nocną bójkę i zniesławienie w gospodzie u Żyda <strong>Mośka</strong> (<code>#348–#350</code>, dokończenie w Partii 15).</p>
          </div>
        </article>'''"""

assert "        </article>'''\n\nanalytics_html" in src, "Nie znaleziono kotwicy monografii!"
src = src.replace("        </article>'''\n\nanalytics_html", new_chapters + "\n\nanalytics_html", 1)

new_cards = """        </article>

        <article class="analytic-card">
          <h2 class="card-title">🌾 53. Limitatio Causarum na Czas Żniw i Sądy Zastępcze 1682 r. (skany #334–#335)</h2>
          <div class="card-content">
            <p>Dekret wójta <strong>Walentego Janaszkowica</strong> odraczający wszystkie zwykłe sprawy sądowe na czas żniw do środy po św. Bartłomieju (<code>#334</code>) dokumentuje sezonowy rytm pracy kraśnickiego wymiaru sprawiedliwości, z wyłączeniem spraw gwałtownych i pilnych wizji granicznych (np. u młynarza <strong>Wojciecha Łacińskiego</strong>).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">⛪ 54. Kryzys Wizerunkowy Rajcy Marcina Sitarskiego: Czapka z Zakrystii i Oskarżenia o Czary (skany #343–#344, #346)</h2>
          <div class="card-content">
            <p>Zestawienie procesu o paserstwo/przechowanie skradzionej z zakrystii czapki ze srebrnymi krzyżykami (<code>#343, #346</code>) z manifestacją <strong>Wojciecha i Zofii Kominkowiców</strong> przeciwko <strong>Mariannie Sitarskiej</strong> o podawanie ich synowi ziół i korzeni (<code>#344</code>) ukazuje napięcia obyczajowe i religijne wokół rodziny jednego z rajców kraśnickich.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🏡 55. Topografia Przedmieścia Podleśnego i Grunty Sporne: Błam oraz Łąka Grochowska (skany #337, #349)</h2>
          <div class="card-content">
            <p>Rezygnacja placu i ogrodu na <strong>Przedmieściu Podleśnym</strong> między drogą pospolitą Podleśną a miedzami <strong>Andrzeja Jaroszka</strong> i <strong>Wojciecha Prugiego</strong> za <code>50 złp</code> (<code>#337</code>), potrójny areszt na gruncie zwanym <em>Błam</em> P. Sikorskiego (<code>#337</code>) oraz spór o wypas bydła na łące <em>Grochowskiej</em> (<code>#349</code>) wzbogacają mapę mikrotoponimiczną Kraśnika.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">⚖️ 56. Konflikty Sąsiedzkie i Karczemne: Sprawa Kawrocki–Wardęga i Bójki u Żydów Mośka i Heliasza (skany #327–#328, #342, #348–#350)</h2>
          <div class="card-content">
            <p>Spór o konie oszacowane na <code>70 złp [?]</code> między <strong>Stanisławem Kawrockim</strong> a <strong>Jakubem Wardęgą</strong> ujawnia podział kompetencji między sądem miejskim a zamkowym (<code>#328</code>), zaś zeznania Żydów karczmarzy <strong>Heliasza</strong> (<code>#342</code>) i <strong>Mośka</strong> (<code>#331, #348–#350</code>) odsłaniają codzienną rolę karczm żydowskich jako miejsc spotkań i konfliktów mieszczan.</p>
          </div>
        </article>'''"""

assert "        </article>'''\nmain_data_json" in src, "Nie znaleziono kotwicy kart analitycznych!"
src = src.replace("        </article>'''\nmain_data_json", new_cards + "\nmain_data_json", 1)

with open("generate_j21_html_part14_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Wygenerowano generate_j21_html_part14_authentic.py")
