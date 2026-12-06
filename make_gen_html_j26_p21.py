from pathlib import Path

src_path = Path("/home/ubuntu/workspace/Gen/generate_j26_html_part20_authentic.py")
dst_path = Path("/home/ubuntu/workspace/Gen/generate_j26_html_part21_authentic.py")

text = src_path.read_text(encoding="utf-8")

replacements = [
    ("main_data_j26_part20.json", "main_data_j26_part21.json"),
    ("gen_data_j26_part20.json", "gen_data_j26_part21.json"),
    ("Partie 1–20 (skany 1–500 z 835)", "Partie 1–21 (skany 1–525 z 835)"),
    (
        "Partie 1–20: skany 1–500 z 835 (metryki, okładka, fol. 1r–245v) • AP Lublin",
        "Partie 1–21: skany 1–525 z 835 (metryki, okładka, fol. 1r–257v) • AP Lublin",
    ),
    ("Rozdziały I–LXXX", "Rozdziały I–LXXXIV"),
    ("Karty 1–80", "Karty 1–84"),
    (
        "80 kart analitycznych • 80 rozdziałów syntezy",
        "84 karty analityczne • 84 rozdziały syntezy",
    ),
]

for old, new in replacements:
    assert old in text, f"Brak kotwicy: {old}"
    text = text.replace(old, new)

new_chapters = """        </article>
        <article id="rozdzial-81" class="chapter-card">
          <h3>Rozdział LXXXI. Przyjęcia prawa miejskiego za prezydencji Szymona Stankiewicza oraz konflikty sąsiedzkie i rzemieślnicze (1727 r., #501–#506)</h3>
          <p>Otwarcie Partii 21 (<code>fol. 246r–248v</code>) ukazuje gęste życie codzienne i rzemieślnicze Kraśnika w 1727 roku. Obok szczegółowej taksacji zaginionej odzieży Lewka Szymonowicza (65 zł 22 gr, w tym pas od Pana Wierzbickiego za 16 zł) oraz inkwizycji o plac ze sklepami po Grzegorzu Foxie (#501), w księdze zapisano dramatyczną protestację szlachetnego Kazimierza Solickiego przeciw rzeźnikowi Mendlowi Abramowiczowi o pistolety w komorze i pobicie na rynku (#502). Sąd przeprowadził także wizję szkód od świń u Stanisława Biegaja, Szymona Stankiewicza, Marcinowej Kępiny, Jardzyków i Augustyna Piotrowczyka (#503).</p>
          <p>Szczególną wartość źródłową mają cztery wpisy przyjęcia prawa miejskiego za prezydencji Szymona Stankiewicza w 1727 r. (#504): Józef Latosiewicz z Michałem Żmindą (22 I), Wojciech Kochoń z Józefem Baradziejem (9 II), Antoni Latosiewicz z Kazimierzem Bzdzikiem (5 III) oraz Maciej Celej ze Stanisławem Myślińskim (5 III). Sekwencję zamyka komplanacja Matyjasza Zagoyskiego i Maryasza Strugi z Jardzykami, Augustynem Piaseckim i Marcinową Cwiekową oraz obdukcja Marcinowej Wardężyny przeciw Pawłowi Wiatrkowi (#505–#506).</p>
        </article>
        <article id="rozdzial-82" class="chapter-card">
          <h3>Rozdział LXXXII. Fundacje kościelne, intromisja ogrodu za Bramą Lubelską i spór o ćwierć Pilachowską (1727 r., #507–#515)</h3>
          <p>Kolejna sekwencja kart (<code>fol. 249r–253r</code>) dokumentuje zarówno pobożne zapisy, jak i przewlekłe spory gruntowe. Jakub Dubay i Bartosz Radkowski zawarli komplanację potwierdzoną krzyżykami, z której 10 zł przeznaczono na obrazy do fary kraśnickiej (#507). Franciszek Gorzałkowski złożył własnoręczny autograf pod inkwizycją dla Eliasza Koplika, a Jan Grymuza przeprowadził intromisję ogrodu za Bramą Lubelską na rzecz Szymona Eliaszowicza i Rochli Pinkwasowej za 50 zł (#508–#509).</p>
          <p>W centrum obrad znalazł się spór o ćwierć Pilachowską i ogród Nowakowski po zmarłym Szymonie Tokarczyku, toczony między Mikołajem Biegajem i Tomaszem Trojczakiem a Matyjaszem Tokarczykiem i Matyjaszem Skangą (#511–#515), przy czym mikrofilm zawiera na #511–#512 dublet karty <code>fol. 251r</code>. Ćwierć Pilachowską otaksowano ostatecznie na 40 zł płatnych w dwóch ratach po 20 zł (#515). Równolegle toczyły się sprawy młynarza Stanisława Brzesia z Wojciechem Kozą oraz Adama Składki i Kazimierza Słomkowskiego z Piotrem Wolakiem.</p>
        </article>
        <article id="rozdzial-83" class="chapter-card">
          <h3>Rozdział LXXXIII. Kwitacje majątkowe, spór z synem wójta Kaspra Frankiewicza i przekazanie urzędu burmistrzowskiego (1727 r., #516–#519)</h3>
          <p>Na kartach <code>fol. 253v–255r</code> odnotowano realizację wyroku w sprawie ćwierci Pilachowskiej — Maryasz Tokarczyk opatrzył krzyżykiem i podpisem kwitację 20 zł dla Mikołaja Biegaja (#516). Obdukcje Potyrnych przeciw Jardzykom oraz Jakuba Kucharza przeciw Janowi Kowalikowi poprzedziły wyrok w sprawie młynarza Stanisława Brzesia z Wojciechem Kozą (#517–#518).</p>
          <p>Doniosłym aktem dyscyplinarnym była inkwizycja i dekret na rzecz Wawrzyńca Lisowskiego przeciw Antoniemu Mrozowskiemu i Wojciechowi, synowi wójta Kaspra Frankiewicza, skazanym na 3 zł grzywny i 4 dni więzienia (#518). Całość tej części zwieńczyło uroczyste przekazanie rezydencji burmistrzowskiej przez ustępującego Adama Wilczyńskiego nowemu prezydentowi Wawrzyńcowi Pilaszkowiczowi (#519).</p>
        </article>
        <article id="rozdzial-84" class="chapter-card">
          <h3>Rozdział LXXXIV. Podwody wojskowe do Stróży, obdukcja przeciw dzierżawcy gorayskiemu i sprawa żyda winiarza (1727 r., #520–#525)</h3>
          <p>Ostatnie karty Partii 21 (<code>fol. 255v–257v</code>) rzucają światło na relacje miasta z otoczeniem szlacheckim i wojskowym jesienią 1727 r. Jędrzej Miły wniósł obdukcję przeciw dzierżawcy gorayskiemu Panu Godowskiemu (22 X 1727, #520), a świadkowie Stanisław Relianek, Stanisław Biegaj, Łukasz Wójcik i Wojciech Koza poświadczyli wyzwiska Marcinowej Kępiny wobec Marcina Wardęgi (#521).</p>
          <p>Serię gwałtownych zajść przy podwodzie kucharzy do Stróży dokumentują relacja Marcina Cwieki, Łukasza Gorzycy i pisarza Wawrzyńca Pilaszkiewicza oraz inkwizycja prezydenta Pilaszkowicza z zeznaniem Bartosza Zdyba o napaści wojskowych (#522–#524). Partię zamykają wyroki Maryanki Szymonowej przeciw Wojciechowi Grządce o sukmanę z Wielkiego Czwartku oraz Ozyjasza Moszkowicza przeciw Tomaszowi Tyrawskiemu o wywiezienie żyda winiarza i straty w zbożu wycenione na 166 zł (#525).</p>
        </article>'''

analytics_html"""

anchor_chapters = "        </article>'''\n\nanalytics_html"
assert anchor_chapters in text, "Brak kotwicy rozdziałów"
text = text.replace(anchor_chapters, new_chapters, 1)

new_cards = """        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 81. Przyjęcia prawa miejskiego za prezydencji Szymona Stankiewicza (1727 r., #504)</h3>
            <span class="badge">Genealogia i obywatelstwo</span>
          </div>
          <p>Cztery kolejne wpisy na <code>fol. 247v</code> dokumentują napływ nowych obywateli w pierwszym kwartale 1727 r.: Józef Latosiewicz i Michał Żminda (22 I), Wojciech Kochoń i Józef Baradziej (9 II), Antoni Latosiewicz i Kazimierz Bzdzik (5 III) oraz Maciej Celej i Stanisław Myśliński (5 III).</p>
          <p><strong>Znaczenie badawcze:</strong> Zestawienie terminów (styczeń–marzec 1727) i par wpisowych potwierdza procedurę jednoczesnego przyjmowania mieszczan podczas sesji radzieckich pod przewodnictwem prezydenta Szymona Stankiewicza.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 82. Spór o ćwierć Pilachowską i dublet mikrofilmowy fol. 251r (#511–#516)</h3>
            <span class="badge">Kodykologia i grunty</span>
          </div>
          <p>Spadek po Szymonie Tokarczyku (ćwierć Pilachowska i ogród Nowakowski) wywołał wieloetapowy proces Mikołaja Biegaja i Tomasza Trojczaka z Matyjaszem Tokarczykiem i Matyjaszem Skangą, zakończony taksacją na 40 zł (2 raty po 20 zł) i kwitacją Maryasza Tokarczyka (#516).</p>
          <p><strong>Uwaga kodykologiczna:</strong> Na skanach <code>#511</code> i <code>#512</code> mikrofilm 110405 zawiera dwukrotne sfotografowanie tej samej strony <code>fol. 251r</code>, co odnotowano przy zachowaniu pełnej numeracji skanów.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 83. Autografy, znaki krzyżyka i zmiana na urzędzie burmistrza (#502, #507–#508, #516, #519)</h3>
            <span class="badge">Dyplomatyka i ustrój</span>
          </div>
          <p>Partia 21 obfituje w znaki autentyczności pisma: własnoręczne podpisy złożyli <code>Matyjasz Koszykowicz</code> (#502) i <code>Franciszek Gorzałkowski</code> (#508), zaś znaki krzyżyka przy komplanacji i kwitacji postawili Jakub Dubay (#507) oraz <code>Maryasz Tokarczyk</code> (#516).</p>
          <p><strong>Przekazanie władzy:</strong> Na <code>fol. 255r</code> (#519) ustępujący Adam Wilczyński przekazał rezydencję burmistrzowską Wawrzyńcowi Pilaszkowiczowi, który dotychczas pełnił także funkcję pisarza miejskiego.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 84. Ciężar podwodowy i spory z udziałem wojska oraz dzierżawców (#520–#525)</h3>
            <span class="badge">Wojskowość i handel</span>
          </div>
          <p>Jesienne zapiski z 1727 r. pokazują napięcia związane z obowiązkiem podwodowym do Stróży (pobicie przy podwodzie kucharzy i napaść wojskowych według relacji Marcina Cwieki, Łukasza Gorzycy, Wawrzyńca Pilaszkiewicza i Bartosza Zdyba, #522–#524) oraz konflikt z dzierżawcą gorayskim Panem Godowskim (#520).</p>
          <p><strong>Sprawy gospodarcze:</strong> Wpis #525 zamyka wyrok na rzecz Ozyjasza Moszkowicza przeciw Tomaszowi Tyrawskiemu o wywiezienie żyda winiarza i straty zbożowe na sumę 166 zł.</p>
        </article>'''
main_data_json"""

anchor_cards = "        </article>'''\nmain_data_json"
assert anchor_cards in text, "Brak kotwicy kart analitycznych"
text = text.replace(anchor_cards, new_cards, 1)

dst_path.write_text(text, encoding="utf-8")
print("Wygenerowano generate_j26_html_part21_authentic.py")
