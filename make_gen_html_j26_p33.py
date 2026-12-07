from pathlib import Path

src = Path("/home/ubuntu/workspace/Gen/generate_j26_html_part32_authentic.py").read_text(encoding="utf-8")

replacements = [
    ("main_data_j26_part32.json", "main_data_j26_part33.json"),
    ("gen_data_j26_part32.json", "gen_data_j26_part33.json"),
    ("Partie 1–32 (skany 1–800 z 835)", "Pełna jednostka (skany 1–835 z 835 — 100%)"),
    (
        "Partie 1–32: skany 1–800 z 835 (metryki, okładka, fol. 1r–393r) • AP Lublin",
        "Pełna jednostka: skany 1–835 z 835 (metryki, okładka, fol. 1r–411v, 100%) • AP Lublin",
    ),
    ("Rozdziały I–CXXVIII", "Rozdziały I–CXXXII"),
    ("Karty 1–128", "Karty 1–132"),
    ("128 kart analitycznych • 128 rozdziałów syntezy", "132 karty analityczne • 132 rozdziały syntezy"),
]

for old, new in replacements:
    assert old in src, f"Brak kotwicy: {old}"
    src = src.replace(old, new)

chapters_p33 = '''
        <article id="rozdzial-129" class="chapter-card">
          <h3>Rozdział CXXIX. Rzemiosło złotnicze w Szczecinie i Kraśniku, długi brackie oraz sesja gubernatorska (I–III 1730, #801–#810)</h3>
          <p>Początek partii zamykającej księgę dokumentuje dalszy ciąg wszytej składki z roku <strong>1730</strong>. Po wizji spalonego domu Herszka Lejbusiowicza na wniosek Lejbusia Zęblowicza (#801) urząd przeprowadził śledztwo na instancję porucznika Lejb Regimentu JKM <strong>Dawida Herwinga</strong> w sprawie rzędzika i sreber, przesłuchując złotnika Abusa Josowicza i syndyka Majera Moszkowicza (#801–#802), a następnie wystawiając urzędowe <em>Testimonium sub sigillo civitatis</em> poświadczające wyjazd drugiego złotnika Abusia Abramowicza do pracy w <strong>Szczecinie</strong> u Pana Goreckiego (#804).</p>
          <p>Równolegle księdz promotor bractwa Różańca Świętego Wawrzyniec Lednicki procesował się ze Stanisławem Kiliankiem i Adamem Tokarczykiem o 10 zł funduszy brackich (#802–#803), a uroczysta sesja sądowa z 27 I 1730 r. pod przewodnictwem gubernatora starostwa urzędowskiego <strong>Jana Sadowskiego</strong> rozpatrzyła oskarżenie poddanego Jana Marka z Dzierzkowic o kradzież z kramnicy Szapsy Lewkowicza na 176 zł (#805–#806). Akta marcowe (#807–#810) obejmują ponadto ugody dłużne Lachmana Szlomowicza i Resi Lendrówny (przysięga na rodał w bożnicy) oraz niezwykle cenną dyspozycję majątkową wójta <strong>Wawrzyńca Pilaszkiewicza</strong> na rzecz synów i zięcia Szymona Marszałka (#809).</p>
        </article>

        <article id="rozdzial-130" class="chapter-card">
          <h3>Rozdział CXXX. Transakcje przy furtce miejskiej, pomiary ulic i spory graniczne (IV–VIII 1730, #811–#819)</h3>
          <p>Wiosenne i letnie wpisy z 1730 r. (#811–#819) ukazują obrót nieruchomościami żydowskimi i chrześcijańskimi oraz spory sąsiedzkie: intromisję domu przy furtce (260 zł, #811) oraz domu w tyle Berka Oczyki (400 zł, #813) pod zieloną rózgą przez woźnego Wojciecha Pełkę, zawalenie piwnicy na placu Icka Jarosławskiego (#811), a także protestację Moszka Lejzorowicza przeciw Epci Pinkwasowej podczas urzędowego wymierzania ulic z rozkazu ordynata (#812).</p>
          <p>Wśród spraw miejskich i wiejskich wyróżniają się spór Wojciecha Tokarza z Mikołajem Nowaczkiem o dawne zapisy i 4 ławki zakończony ugodą przed ekonomem generalnym Samuelem Wierzbowskim (#814–#815), rewers z 26 VI 1730 r. mieszczan urzędowskich o odzyskaniu skradzionego wołu (#816), rozmierzenie ogródka za młynem grzebiennym po 43 łokcie z rozkazu administratora stróżyckiego Kazimierza Jeziorkowskiego (#817–#818) oraz liczne obdukcje ran (Katarzyna Nowacka, Janowa Barankowiczowa, Walanna Lubrzycka, Mikołaj Gzymek, Jędrzej Boguta).</p>
        </article>

        <article id="rozdzial-131" class="chapter-card">
          <h3>Rozdział CXXXI. Konflikt księdza Lednickiego w Rzeczycy Księżej, bunt przeciw prezydentowi i jesienne tumulta (IX–XI 1730, #820–#830)</h3>
          <p>Na #820–#821 wpisano obszerną łacińską protestację księdza <strong>Wawrzyńca Lednickiego</strong> (w asyście kanonika regularnego Marcina Pawłowskiego) przeciw Andrzejowi Bogucie o wywołanie gorszących hałasów w kaplicy w Rzeczycy Księżej oraz przed administratorem Janem Szydłowskim. W końcu września 1730 r. (#822) synowie zmarłego wójta Kaspra Frankiewicza — Wojciech i Stanisław — napadli na rezydencję prezydenta Adama Wilczyńskiego, który następnie zdał urząd prezydencji Maciejowi Rurzyńskiemu na ćwierć roku.</p>
          <p>Październik i listopad 1730 r. (#822–#830) przyniosły serię ciężkich obdukcji i procesów kryminalnych: poranienie braci Kozów (Józefowi Kozie odcięto mały palec, #822–#823), pobicie towarzysza i pocztowego Skarbu Solnego JKM (#823), napaści Jana Chordejowskiego na domy Kidackiego i Koszykowicza oraz winiarnię Grzegorza Kępy, a także jego zniewagi przeciw cechowi szewskiemu (#824–#825). Blok zamykają dekret w sprawie zbitej świni Maryasza Pasierba Wilczyńskiego (#826–#827), spory Antoniego Nowackiego z magistrem Maryaszem Nagórskim (#827, #829) oraz nadpalona karta z zeznaniem Bartłomieja Biegańskiego o napadzie w Rozwadowie (#830).</p>
        </article>

        <article id="rozdzial-132" class="chapter-card">
          <h3>Rozdział CXXXII. Wszyta metryka krakowska z 1791 r., korespondencja luźna i zamknięcie tomu 13 (1730–1791; 1959, #831–#835)</h3>
          <p>Zakończenie Jednostki 26 ma wyjątkowy charakter kodykologiczny. Na końcu woluminu (#831, #834, fol. 409r i 411v) wszyto oryginalny, uwierzytelniony pieczęcią i podpisem seniora wikariuszów Jakuba Latkiewicza <strong>ekstrakt metryki chrztu z kościoła Mariackiego w Krakowie</strong> z dnia 26 I 1791 r. (wystawiony przez archiprezbitera Leonarda Kiełczewskiego), poświadczający chrzest z 24 I 1791 r. Ewy Gertrudy Marianny Teresy Józefy, córki podczaszego inowłodzkiego Michała Chobrzyńskiego i Józefy z Czempińskich.</p>
          <p>Ponadto zachowała się drobna wszyta karteczka z korespondencją gospodarczą i adresem do towarzysza znaku pancernego Wojciecha Wolfa w Kobiernicach (#832–#833, fol. 410r–410v). Całość woluminu wieńczy karta końcowa mikrofilmu nr 110405 Wojewódzkiego Archiwum Państwowego w Lublinie z 3 listopada 1959 r. (#835), zamykając pełne opracowanie wszystkich <strong>835 skanów</strong> i <strong>2501 profili genealogicznych</strong> Jednostki 26.</p>
        </article>'''

cards_p33 = '''
        <div class="card">
            <div class="card-header"><span>Karta 129 • Skany #801–#810 (I–III 1730)</span><span class="tag">Szczecin / Testament wójta</span></div>
            <p><strong>Zakres:</strong> fol. 393v–398r. Wizja spalonego domu Herszka Lejbusiowicza; inkwizycja porucznika Dawida Herwinga i testimonium o wyjeździe złotnika Abusia Abramowicza do Szczecina (#801–#804); proces bracki ks. Lednickiego; sesja gubernatora Jana Sadowskiego w sprawie kradzieży kramnicy na 176 zł (#805–#806); dyspozycja majątkowa wójta Wawrzyńca Pilaszkiewicza (#809) oraz przysięga na rodał i ugoda z Janem Czelejem (#810).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 130 • Skany #811–#819 (IV–VIII 1730)</span><span class="tag">Intromisje / Pomiary</span></div>
            <p><strong>Zakres:</strong> fol. 398v–402v. Intromisje domów żydowskich (260 zł i 400 zł) oraz zawalenie piwnicy Icka Jarosławskiego (#811, #813); pomiary ulic z rozkazu ordynata i pobicie M. Lejzorowicza (#812); spór W. Tokarza z M. Nowaczkiem przed ekonomem S. Wierzbowskim (#814–#815); rewers urzędowski o odzyskaniu wołu (#816); rozmierzenie ogródka za młynem (#817–#818) oraz obdukcje ran.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 131 • Skany #820–#830 (IX–XI 1730)</span><span class="tag">Rzeczyca / Skarb Solny</span></div>
            <p><strong>Zakres:</strong> fol. 403r–408r. Łacińska protestacja ks. W. Lednickiego przeciw A. Bogucie o skandal w kaplicy w Rzeczycy Księżej (#820–#821); napaść synów Kaspra Frankiewicza na prezydenta A. Wilczyńskiego i przekazanie urzędu M. Rurzyńskiemu (#822); obdukcje braci Kozów i ludzi Skarbu Solnego JKM (#822–#823); procesy z J. Chordejowskim i obrona czci cechu szewskiego (#824–#825); sprawa w Rozwadowie (#830).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 132 • Skany #831–#835 (1730–1791; 1959)</span><span class="tag">Metryka 1791 / Finał J26</span></div>
            <p><strong>Zakres:</strong> fol. 409r–411v i metryka końcowa. Wszyty ekstrakt metryki chrztu Ewy Chobrzyńskiej z kościoła Mariackiego w Krakowie z 26 I 1791 r. (#831, #834); luźna karteczka adresowa i list do towarzysza pancernego Wojciecha Wolfa w Kobiernicach (#832–#833); karta końcowa mikrofilmu nr 110405 z 3 XI 1959 r. (#835) zamykająca 100% Jednostki 26.</p>
        </div>'''

anchor_chap = "        </article>'''\n\nanalytics_html"
assert anchor_chap in src, "Brak kotwicy rozdziałów"
src = src.replace(anchor_chap, chapters_p33 + "\n" + anchor_chap, 1)

anchor_cards = "        </article>'''\nmain_data_json"
assert anchor_cards in src, "Brak kotwicy kart"
src = src.replace(anchor_cards, cards_p33 + "\n" + anchor_cards, 1)

Path("/home/ubuntu/workspace/Gen/generate_j26_html_part33_authentic.py").write_text(src, encoding="utf-8")
print("Zapisano generate_j26_html_part33_authentic.py")
