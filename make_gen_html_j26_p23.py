from pathlib import Path

src_path = Path("/home/ubuntu/workspace/Gen/generate_j26_html_part22_authentic.py")
dst_path = Path("/home/ubuntu/workspace/Gen/generate_j26_html_part23_authentic.py")

text = src_path.read_text(encoding="utf-8")

replacements = [
    ("main_data_j26_part22.json", "main_data_j26_part23.json"),
    ("gen_data_j26_part22.json", "gen_data_j26_part23.json"),
    ("Partie 1–22 (skany 1–550 z 835)", "Partie 1–23 (skany 1–575 z 835)"),
    (
        "Partie 1–22: skany 1–550 z 835 (metryki, okładka, fol. 1r–270r) • AP Lublin",
        "Partie 1–23: skany 1–575 z 835 (metryki, okładka, fol. 1r–282r) • AP Lublin",
    ),
    ("Rozdziały I–LXXXVIII", "Rozdziały I–XCII"),
    ("Karty 1–88", "Karty 1–92"),
    (
        "88 kart analitycznych • 88 rozdziałów syntezy",
        "92 karty analityczne • 92 rozdziały syntezy",
    ),
]

for old, new in replacements:
    assert old in text, f"Brak kotwicy: {old}"
    text = text.replace(old, new)

new_chapters = """        </article>
        <article id="rozdzial-89" class="chapter-card">
          <h3>Rozdział LXXXIX. Rozliczenia zbożowe, testament ustny Stanisława Wiatrka i komplanacje lata 1728 r. (#551–#556)</h3>
          <p>Początek Partii 23 (<code>fol. 270v–273r</code>) obejmuje sprawy majątkowe i rodzinne z wiosny i lata 1728 r. Po dokończeniu dekretu Mariana Rzeczyckiego sąd rozstrzygnął spory Matyjasza Kruczka z Matyjaszem Latosiewiczem (5 zł 23 gr) i Leybą Herszkowiczem (ugoda o 2 korce i 2 ćwierci żyta, #551–#552). Na #552 odnotowano przysięgę żyda Moszka Jakubowicza (z dwoma innymi Żydami i dwoma mieszczanami) na 30 tynfów zaginionych w Urzędowie, potwierdzoną jego własnoręcznym podpisem.</p>
          <p>Cennym źródłem obyczajowym jest zeznanie Szymona Wiatrka (#554) o przedśmiertnym testamencie jego brata Stanisława (zapis wozu młodszemu bratu Pawłowi oraz rozliczenie z teściem Wojciechem Jardzykiem na 25 zł i 1,5 korca grochu z tatarką) oraz intromisja kwatery kupionej przez Wojciecha Kozę od Maryanny Jardzykówny za 26 zł. Całość dopełnia komplanacja z 15 VI 1728 w domu prezydenta Adama Potokowicza między Bartoszem Medalem a Pawłem Rymarczykiem o 60 zł długu po Marcinie Rymarczyku (#555) i oskarżenia o czarownicę w gospodzie u Jakuba (#556).</p>
        </article>
        <article id="rozdzial-90" class="chapter-card">
          <h3>Rozdział XC. Wizja na Błoniu, sprawa Faita Joskowicza oraz elekcja prezydenta i szafarzy pogłównego (1728 r., #557–#561)</h3>
          <p>Na kartach <code>fol. 273v–275v</code> sąd przeprowadził wizję gruntową na Błoniu alias wygonie w sprawie Wojciecha Kawki w obecności wójta Kaspra Frankiewicza, burmistrzów Adama Potokowicza i Adama Wilczyńskiego, ławników Jana Grymuzy i Andrzeja Zdyba oraz pisarza Jana Chrzanowskiego (#557). Wpis #558 ukazuje napięcia w cechu szewskim (protestacja prezydenta Adama Potokowicza w obronie syna Jana cechmistrza przeciw Kazimierzowi Stachowiczowi i Szymonowi Dudkowi) oraz skazanie Antoniego Chudego za pomówienie kupca Kazimierza Sokorskiego (wadium 14 grzywien i degradacja z kupiectwa).</p>
          <p>Wyjątkowy charakter ma manifestacja krawca Faita Joskowicza przeciw własnemu synowi Złotnikowi (#560) o pobicie ojca i przywiezienie listu libertacyjnego od starszych lubelskich do synagogi kraśnickiej. Z kolei 23 sierpnia 1728 r. (#561) odnotowano zmianę na urzędzie prezydenckim: <em>«odebrał Sławetny Pan Adam Wilczyński Prezydencyą od Sławetnego P. Adama Potokowicza»</em> oraz wybrano szafarzy pogłównego jesiennego (radnego Jana Potokowicza i ławnika Marcina Stachowicza).</p>
        </article>
        <article id="rozdzial-91" class="chapter-card">
          <h3>Rozdział XCI. Spory cechowe kotlarza Wróblewskiego, transakcje za Bramą Lubelską i dublet mikrofilmowy fol. 279r (#562–#570)</h3>
          <p>Jesień 1728 r. (<code>fol. 276r–279v</code>) przynosi głośny proces o ukradzioną świnię Kazimierza Kaźmierskiego z żoną Judytą i Kazimierzową Pielaszkiewiczową przeciw Janowi Jardzykowi (#562–#565), połączony z wizją szkody w tatarce oszacowaną na 40 snopów (#565), a także protestację kotlarza Franciszka Wróblewskiego przeciw cechmistrzowi kowalskiemu Janowi Potokowiczowi o zniewagę i zarzut, że jest niewyzwolonym chłopcem (#564).</p>
          <p>Na <code>fol. 278r–279r</code> (#566–#568) wpisano dwie ważne transakcje nieruchomości za Bramą Lubelską przy kościółku św. Ducha: sprzedaż domu z ogrodem przez wdowca Jana Rodzica Piotrowi Potokowiczowi i Jadwidze Wołokównie za 200 zł oraz donację domu przez ławnika Jana Grymuzę i Ewę zięciowi Kazimierzowi Stachowiczowi i córce Ewie Grymuzównie. Kodykologicznie skan #569 stanowi dublet mikrofilmowy karty <code>fol. 279r</code> ze skanu #568.</p>
        </article>
        <article id="rozdzial-92" class="chapter-card">
          <h3>Rozdział XCII. Schyłek 1728 r. i przeskok chronologiczny księgi do grudnia 1731 r. (#571–#575)</h3>
          <p>Końcowa partia skanów z 1728 r. (<code>fol. 280r–280v</code>, #571–#572) dokumentuje bójkę u Łukasza Wójcika z Tomaszem Gołębiem, taksę spódnicy granatowej przez cechmistrza krawieckiego Szymona Hankiewicza oraz komplanację z własnoręcznymi krzyżykami Jędrzeja i Zofii Pcionów z przedmieścia lubelskiego zawartą z doktorem zamojskim Ozyjaszem Moszkowiczem (#572).</p>
          <p>Na karcie <code>fol. 281r</code> (#573) następuje wyraźny przeskok chronologiczny księgi o trzy lata — z grudnia 1728 r. bezpośrednio do grudnia 1731 r. (<em>1731. Feria 4ta post Festum S. Andreae Apostoli 1731</em>). Pierwsze wpisy z 1731 r. dotyczą spalonej chałupy i intromisji Maryanny Potorskiej (wdowy po Sebestyjanie Turczyńskim) przeciw Franciszkowi Potokowiczowi o 40 zł (#573), procesu sukcesyjnego Augustyna Piotrowczyka z Kazimierzem Łysakiem (#574–#575) oraz sporu cechmistrza kowalskiego Michała Grymuzy z Mikołajem Okuniem (#575).</p>
        </article>'''

analytics_html"""

anchor_chapters = "        </article>'''\n\nanalytics_html"
assert anchor_chapters in text, "Brak kotwicy rozdziałów"
text = text.replace(anchor_chapters, new_chapters, 1)

new_cards = """        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 89. Elekcja prezydenta Adama Wilczyńskiego i szafarzy pogłównego (23 VIII 1728, #561)</h3>
            <span class="badge">Ustrój i skarbowość</span>
          </div>
          <p>W wigilię św. Bartłomieja (23 sierpnia 1728 r., <code>fol. 275v</code>) Adam Wilczyński przejął prezydencję z rąk Adama Potokowicza. Jednocześnie wyznaczono szafarzy do poboru pogłównego jesiennego na wrzesień: radnego Jana Potokowicza oraz ławnika Marcina Stachowicza.</p>
          <p><strong>Znaczenie badawcze:</strong> Zestawienie elekcji ze stycznia (#536) i sierpnia 1728 r. (#561) ukazuje rytm roszad między Adamem Wilczyńskim, Szymonem Frankiewiczem i Adamem Potokowiczem na szczycie władz miejskich.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 90. Konflikt o autonomię synagogi i list libertacyjny z Lublina (#560)</h3>
            <span class="badge">Kahał i sądownictwo</span>
          </div>
          <p>Krawiec Fait Joskowicz oskarżył przed sądem miejskim własnego syna Złotnika o ciężkie pobicie i zajechanie drogi do Janowca, wskazując, że syn odwołał się ponad starszymi kraśnickimi aż do starszych lubelskich i przywiózł list libertacyjny do synagogi kraśnickiej.</p>
          <p><strong>Wartość źródłowa:</strong> Akt ukazuje dwuinstancyjne napięcia między sądownictwem kahalnym (lokalnym i ziemskim lubelskim) a miejskim urzędem wójtowsko-ławniczym.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 91. Dublet mikrofilmowy fol. 279r oraz krzyżyki przedmieszczan lubelskich (#568–#569, #572)</h3>
            <span class="badge">Kodykologia i dyplomatyka</span>
          </div>
          <p>Na skanach <code>#568</code> i <code>#569</code> mikrofilm 110405 zawiera dwukrotne sfotografowanie tej samej strony <code>fol. 279r</code> (z dokończeniem donacji Grymuzów dla Stachowiczów, inkwizycją młynarza Brzesia oraz komplanacją Piotrowczyka z Pyzkiem).</p>
          <p><strong>Znaki autentyczności:</strong> Na <code>fol. 280v</code> (#572) przedmieszczanie lubelscy Jędrzej i Zofia Pcionowie opatrzyli komplanację z doktorem zamojskim Ozyjaszem Moszkowiczem własnoręcznymi znakami krzyżyka, a na <code>fol. 271r</code> (#552) podpisał się własnoręcznie Moszek Jakubowicz.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 92. Przeskok chronologiczny księgi 1728 → 1731 na karcie fol. 281r (#573–#575)</h3>
            <span class="badge">Chronologia księgi</span>
          </div>
          <p>Mimo ciągłej foliacji rękopisu (<code>fol. 280v → 281r</code>), między grudniem 1728 r. (#572) a grudniem 1731 r. (#573) występuje trzyletnia luka chronologiczna — na górze karty <code>281</code> dopisano wyraźny nagłówek roczny <code>1731.</code></p>
          <p><strong>Nowy skład urzędu w 1731 r.:</strong> W pierwszym zapisie intromisji z grudnia 1731 r. (#573) występują burmistrz Błażej Świątkowski, ławnicy Wojciech Tokarz i Jan Morel oraz pisarz Andrzej Sadowski.</p>
        </article>'''
main_data_json"""

anchor_cards = "        </article>'''\nmain_data_json"
assert anchor_cards in text, "Brak kotwicy kart analitycznych"
text = text.replace(anchor_cards, new_cards, 1)

dst_path.write_text(text, encoding="utf-8")
print("Wygenerowano generate_j26_html_part23_authentic.py")
