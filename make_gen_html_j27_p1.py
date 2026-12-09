from pathlib import Path

src = Path("/home/ubuntu/workspace/Gen/generate_j26_html_part1_authentic.py").read_text(encoding="utf-8")

replacements = [
    ("main_data_j26_part1.json", "main_data_j27_part1.json"),
    ("gen_data_j26_part1.json", "gen_data_j27_part1.json"),
    ("krasnik_j26_kompendium_calosc.html", "krasnik_j27_kompendium_calosc.html"),
    (
        "Jednostka 26 – Akta Miasta Kraśnika (1698–1737) | Cyfrowe Kompendium Źródłowe",
        "Jednostka 27 – Akta Miasta Kraśnika (1700–1701) | Cyfrowe Kompendium Źródłowe",
    ),
    (
        "AP Lublin • Zespół 35/40/0 • Sygn. 35/40/0/1/26 (dawna sygn. 13 / mikr. 110405) [1698–1737]",
        "AP Lublin • Zespół 35/40/0 • Sygn. 35/40/0/1/27 (dawna sygn. 11 / mikr. 110360) [1700–1701]",
    ),
    (
        "Akta Miasta Kraśnika – Księga Różnych Czynności Cywilnych (J26)",
        "Akta Miasta Kraśnika – Księga Ogólna Wójtowsko-Ławnicza (J27)",
    ),
    (
        "Księga wójtowsko-ławnicza, radziecka i sądu łączonego. Rejestry podatkowe (1698–1737) • Partia 1 (skany 1–25 z 835) • Sygn. 35/40/0/1/26",
        "Księga ogólna wójtowsko-ławnicza (czystopis) / Protokół Dekretów (1700–1701) • Partia 1 (skany 1–25 z 157) • Sygn. 35/40/0/1/27",
    ),
    ("Postęp Indeksacji Jednostki 26", "Postęp Indeksacji Jednostki 27"),
    (
        "Partia 1: skany 1–25 z 835 (metryki, okładka, fol. 1r–11r) • AP Lublin",
        "Partia 1: skany 1–25 z 157 (metryki, okładka, fol. 1r–11v) • AP Lublin",
    ),
    ("1698–1737 r.", "1700–1701 r."),
    (
        '<option value="1701">Rok 1701</option>\n            <option value="1703">Rok 1703</option>\n            <option value="1719">Rok 1719</option>',
        '<option value="1700">Rok 1700</option>\n            <option value="1701">Rok 1701</option>',
    ),
    ("6990198", "6990213"),
]

for old, new in replacements:
    assert old in src, f"Brak kotwicy: {old}"
    src = src.replace(old, new)

new_monograph = """monograph_html = '''        <article id="rozdzial-1" class="chapter-card">
          <h3>Rozdział I. Kodykologia Księgi Nr 11 i pierwsze akta wójtowsko-ławnicze z 1700 r. (#1–#9)</h3>
          <p>Jednostka archiwalna <strong>35/40/0/1/27</strong> (dawna sygnatura <strong>11</strong>, mikrofilm AP Lublin nr <code>110360</code> z <code>11 IX 1959 r.</code>, przekazana do mikrofilmowania <code>1 IV 1959 r.</code>, wymiary <code>31 × 20 cm</code>, <code>157</code> skanów wobec <code>152</code> zadeklarowanych zdjęć) nosi tytuł <em>[Księga ogólna wójtowsko-ławnicza (czystopis)]</em> (na metryce mikrofilmowej: <em>Księga m. Kraśnika Protokół Dekretów</em>) z zakresem chronologicznym <strong>1700–1701</strong> (#1–#3). Karta informacyjna (#3) odnotowuje strony puste niefilmowane (<code>6v, 77v</code>).</p>
          <p>Po ciemnej karcie oprawy przedniej (#4) księgę otwierają protokoły wójtowsko-ławnicze z marca–kwietnia <strong>1700 r.</strong> (#5–#9, <code>fol. 1r–3r</code>): protestacja opiekunów i dzieci (Szymon Budzikowski, Piotr Tokarczyk, Tomasz Stasiak i matka Maryanna) o włamanie do komory (#5), rezygnacja gruntu na przedmieściu Zarzyce przez pisarza miejskiego Wojciecha Zdebiowicza na rzecz Wojciecha Kudrela i Zofii (#6), protestacja ławnika Pawła Słomkowskiego przy radcach Wojciechu Grzymałowskim i Janie Onupkowiczu (#7) oraz sprzedaż ogrodu Wojcierzowskiego przez dawnego burmistrza Stanisława Grymuzę i Annę Żebrównę Wojciechowi Zdebiowiczowi za <code>160 zł</code> (#8).</p>
        </article>
        <article id="rozdzial-2" class="chapter-card">
          <h3>Rozdział II. Elekcja magistratu z 19 I 1701 r., rachunki miejskie i ordynacja pokomisyjna (#10–#15)</h3>
          <p>Na <code>fol. 3v–6r</code> (#10–#15) wpisano kluczowy zabytek ustrojowo-skarbowy: protokół elekcji i rewizji rachunków miejskich przeprowadzonej <strong>19 stycznia 1701 r.</strong> z woli ordynatowej <strong>Anny z Gnińskich Zamoyskiej</strong>, podskarbinej wielkiej koronnej, przez komisarza Jana Świrskiego. Rozliczono w nim uchwałę poborową <code>2000 zł</code> z 1700 r. (percepty rezydentów <strong>Wojciecha Grzymałowskiego</strong> <code>1600 zł</code> i <strong>Adama Połokowicza</strong> <code>1757 zł 27 gr</code> oraz remanenty z 1699 r. po P. Małońskim <code>195 zł 17 gr</code>), wykazując spłaty długów miejskich m.in. Andrzejowi Kopeckiemu (<code>350 zł</code>), Żydom (<code>566 zł 20 gr</code>) i arendarzom Pinkwasowi (<code>33 zł</code>) i Szypkowi (<code>30 zł 10 gr</code>).</p>
          <p>W elekcji na rok <strong>1701</strong> (#13) konfirmowano na wójta <strong>Jana Majowskiego</strong>, obrano czterech burmistrzów (<strong>Adama Połokowicza</strong>, <strong>Wojciecha Grzymałowskiego</strong>, <strong>Wawrzyńca Pilaszkiewicza</strong> i <strong>Stanisława Szczutkowicza</strong>) oraz deputata do Trybunału Zamoyskiego (<strong>Jana Barankiewicza</strong>). Ordynacja komisarza w 6 punktach (#14–#15) nakazywała wybór szafarza i pisarza, dokończenie budowy ratusza (<code>50 zł</code> od Żydów), naprawę dróg oraz uchwałę <code>1000 zł</code> na spłatę długów żydowskich.</p>
        </article>
        <article id="rozdzial-3" class="chapter-card">
          <h3>Rozdział III. Sesje sądowe ze stycznia i początku lutego 1701 r.: spory o drzewo, bractwo i zwady (#16–#20)</h3>
          <p>Po pustym odwrociu <code>fol. 6v</code> księga przechodzi do regularnych rokówek sądu wójtowsko-ławniczego od <strong>28 stycznia 1701 r.</strong> (#16–#20, <code>fol. 7r–9r</code>) pod przewodnictwem wójta Jana Majowskiego i ławników Jana Barankowicza, Stefana Czutkowicza oraz Wojciecha Boszkiewicza. Rozpatrywano m.in. skargę dzierżawcy wapiennego Jakuba Żyda przeciw Wojciechowej Szyrynie o drzewo (#16), proces podskarbiego bractwa Różańca Świętego Adama Połokowicza przeciw Tomaszowi Jardzykowi (#17), spór burmistrza Wojciecha Grzymałowskiego z młynarzem Józefem Wilkiem o wymiar kapusty (#17) oraz inkwizycję w sprawie zwady braci Jardzyków przed domem Żyda Cyrla i w domu Żyda Helki (#18–#19).</p>
          <p>W sesji z środy po św. Walentym (#20) odnotowano komplanację przedmieszczanina Stanisława Bratkowskiego z Jakubem Wielhazym z Zarzyc (<code>1 zł 1 gr</code> za furę żyta), spory Jakuba Wadziana ze Stanisławem Parzyką i Stanisława Pisarzkowicza z Tomaszem Banaszkiem (<code>1 zł 10 gr</code>) oraz świadectwo młynarza Józefa Wilka.</p>
        </article>
        <article id="rozdzial-4" class="chapter-card">
          <h3>Rozdział IV. Procesy o długi, handel lubelski i egzekucja Trybunału Zamoyskiego (II 1701, #21–#25)</h3>
          <p>Końcowe karty Partii 1 (<code>fol. 9v–11v</code>, #21–#25) obejmują sesje z 18–25 lutego <strong>1701 r.</strong>: inkwizycję Wojciecha Dalmaczyka przeciw Agnieszce Barankowiczównie (córce Jana Barankowicza i Katarzyny) z zeznaniami Pawła Niedziałka i Macieja Bidy (#21), wyrok w sprawie Żyda lubelskiego Izraela przeciw Janowi Taszyńskiemu o <code>24 zł</code> z karty lubelskiej (#22) oraz proces Lejbusia Markowicza przeciw Wojciechowi Słocie o <code>12 zł</code> za skórki (#22).</p>
          <p>Na #23 zapisano rezygnację kwatery roli na Piasku przez Stanisława Pękacza (z udziałem Andrzeja Pękacza i Doroty z Kozarynów) na rzecz Jana Mielca, a na #24–#25 dekrety o <code>17 zł 22 gr</code> długu, kontumacje z powództwa Jana Barankowicza, Wojciecha Grzymałowskiego i Tomasza Banaszka oraz sprawę mieszczanina Bartłomieja Macaka przeciw Lejzorowi Dawidowiczowi o egzekucję dekretu Trybunału Zamojskiego (#25).</p>
        </article>'''"""

new_analytics = """analytics_html = '''        <div class="card">
            <div class="card-header"><span>Karta 1 • Skany #1–#9 (1700; 1959)</span><span class="tag">Kodykologia / Zarzyce</span></div>
            <p><strong>Zakres:</strong> metryki z 1959 r., oprawa przednia oraz <code>fol. 1r–3r</code>. Księga czystopisu wójtowsko-ławniczego nr 11 (mikr. 110360, 31×20 cm); sprzedaż gruntu na Zarzyce przez pisarza W. Zdebiowicza (#6) oraz ogrodu Wojcierzowskiego za <code>160 zł</code> przez dawnego burmistrza S. Grymuzę (#8).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 2 • Skany #10–#15 (19 I 1701)</span><span class="tag">Elekcja / Rachunki</span></div>
            <p><strong>Zakres:</strong> <code>fol. 3v–6r</code>. Elekcja magistratu i bilans rachunków miejskich przed komisarzem Janem Świrskim z woli podskarbinej Anny Zamoyskiej: uchwała <code>2000 zł</code>, percepty W. Grzymałowskiego (<code>1600 zł</code>) i A. Połokowicza (<code>1757 zł 27 gr</code>), wójt Jan Majowski i 6-punktowa ordynacja o dokończeniu ratusza (#13–#15).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 3 • Skany #16–#20 (I–II 1701)</span><span class="tag">Sąd Wójtowski</span></div>
            <p><strong>Zakres:</strong> <code>fol. 7r–9r</code>. Sesje sądu wójta Jana Majowskiego i ławników: proces podskarbiego bractwa Różańca Świętego Adama Połokowicza (#17), spór o wymiar kapusty z młynarzem Józefem Wilkiem (#17) oraz inkwizycja o pobicie w domu Żyda Helki i przed domem Cyrla (#18–#19).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 4 • Skany #21–#25 (II 1701)</span><span class="tag">Handel / Trybunał</span></div>
            <p><strong>Zakres:</strong> <code>fol. 9v–11v</code>. Sprawa Dalmaczyka z Agnieszką Barankowiczówną (#21), dekret Żyda lubelskiego Izraela na <code>24 zł</code> (#22), sprzedaż kwatery roli na Piasku (#23) oraz egzekucja dekretu Trybunału Zamojskiego Bartłomieja Macaka z Lejzorem Dawidowiczem (#25).</p>
        </div>'''"""

idx_m_start = src.index("monograph_html = '''")
idx_m_end = src.index("analytics_html = '''")
idx_a_end = src.index("main_data_json = json.dumps")

src = src[:idx_m_start] + new_monograph + "\n\n" + new_analytics + "\n" + src[idx_a_end:]

Path("/home/ubuntu/workspace/Gen/generate_j27_html_part1_authentic.py").write_text(src, encoding="utf-8")
print("Zapisano generate_j27_html_part1_authentic.py")
