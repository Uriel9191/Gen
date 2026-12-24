from pathlib import Path

src_path = Path("/home/ubuntu/workspace/Gen/generate_j26_html_part29_authentic.py")
dst_path = Path("/home/ubuntu/workspace/Gen/generate_j26_html_part30_authentic.py")

text = src_path.read_text(encoding="utf-8")

replacements = [
    ("main_data_j26_part29.json", "main_data_j26_part30.json"),
    ("gen_data_j26_part29.json", "gen_data_j26_part30.json"),
    ("Partie 1–29 (skany 1–725 z 835)", "Partie 1–30 (skany 1–750 z 835)"),
    (
        "Partie 1–29: skany 1–725 z 835 (metryki, okładka, fol. 1r–355r) • AP Lublin",
        "Partie 1–30: skany 1–750 z 835 (metryki, okładka, fol. 1r–367v) • AP Lublin",
    ),
    ("Rozdziały I–CXVI", "Rozdziały I–CXX"),
    ("Karty 1–116", "Karty 1–120"),
    (
        "116 kart analitycznych • 116 rozdziałów syntezy",
        "120 kart analitycznych • 120 rozdziałów syntezy",
    ),
]

for old, new in replacements:
    assert old in text, f"Brak kotwicy: {old}"
    text = text.replace(old, new)

new_chapters = """        </article>
        <article id="rozdzial-117" class="chapter-card">
          <h3>Rozdział CXVII. Otwarcie roku 1735, podwody z prowiantem do Opola i taksy cen zbóż (#726–#732)</h3>
          <p>Po zamknięciu ostatnich spraw z 1734 r. na <code>fol. 355v</code> (#726 — spór Żyda Abrama z Sebastyanową Sowiną i najście na ratusz Józefa Latoszowicza), karta <code>fol. 356r</code> (#727) otwiera uroczyście dział roku 1735 (<em>NOWY ROK TISIĄCZNY SIEDMSETHNY TRZYDZIESZTY PIĄTY</em>), który został wszyty do księgi w tym miejscu. Pierwsza sprawa 1735 r. dotyczyła pobicia szafarza miejskiego Mikołaja Grzymka szukającego z trzema burmistrzami koni na podwody z prowiantem do Opola u wdowy Toruchowej (#727).</p>
          <p>W aktach z wiosny i lata 1735 r. wpisano sprzedaż placu z dwiema murowanymi piwnicami przy byłym domu Żmiendzińskiego za 470 zł Kisielowi Lewkowiczowi (#728), pomiary placów przy Bramie Lubelskiej (#730–#731), trzy notowania cen zbóż na targach kraśnickich w 1735 r. (śródpostnym, świątecznym i z 10 lipca, #727, #729) oraz liczne wizje szkód rolnych w kapuście, życie i prosie (#731–#733).</p>
        </article>
        <article id="rozdzial-118" class="chapter-card">
          <h3>Rozdział CXVIII. Proces o śmierć żony Andrzeja Boguty oraz spory o dożywocie i bójki z 1735 r. (#733–#740)</h3>
          <p>Jesień 1735 r. (<code>fol. 359r–362v</code>) przynosi dramatyczny proces kryminalny z instancji Andrzeja Boguty przeciw komornikowi Józefowi Furmanowi i jego żonie (#733–#736). Według zeznań Adamowej Skatczyny i Augustynowej Zdybiowej pijany Furman podczas kłótni rzucił gospodynią o ziemię, po czym zmarła ona w siódmym dniu; sąd uznał winę komorników za wywołanie burdy (choć zmarła nosiła po pobiciu jeszcze zboże do młyna) i zasądził 10 zł na pogrzeb, 5 grzywien kary oraz 3 dni więzienia, po czym Boguta skwitował skazanych (#735–#736).</p>
          <p>Na tych samych kartach odnotowano także skazanie Stanisława Kidackiego za napaść z gorzałką na Mateusza Koszykowicza (#736–#737), upoważnienie śmiertelnie chorej Elżbiety Chmarowiczowej do zastawienia gruntu siestrzenicowego wobec oporu pani Wilgockiej (#738–#739) oraz ugodę między Janem Jaganką a braćmi Łapkami (#740–#741).</p>
        </article>
        <article id="rozdzial-119" class="chapter-card">
          <h3>Rozdział CXIX. Bójka po ciemku w winiarni, spór kowali o podkowy dla żołnierzy i rozliczenie Manesa (#739–#746)</h3>
          <p>Październikowe sesje 1735 r. (<code>fol. 362r–365v</code>) dokumentują głośną bójkę w winiarni Lejbusia Czyżykowicza po zgaszeniu ognia na kominie z udziałem Andrzeja Skatki ze wsi Pasieki, młynarza Stanisława Wilczyńskiego, braci Grzymków i cieśli (#739–#743). W sądzie rozstrzygnięto też spór kowali Franciszka Kosiołty i Wojciecha Żakowskiego o podział bitego talara za kucie koni żołnierskich i pracę pod wartą (#744) oraz wzajemną obdukcję obu kowali pobitych młotkami.</p>
          <p>Wyjątkowo precyzyjne rozliczenie rachunkowe zawiera dekret między Jakubową Zyskową a Żydówką Eliaszową Jaśkową i jej zięciem Manesem (#745–#746): wyliczono w nim 53 naczynia trunku po 8 szelągów (<code>4 zł 21 gr 1 szel.</code>) wraz z przysięgą Manesa w bożnicy na rodale o pozostałe <code>11 zł 8 gr 2 szel.</code></p>
        </article>
        <article id="rozdzial-120" class="chapter-card">
          <h3>Rozdział CXX. Sygnatura hebrajska Abrozy Pinkwasowicza i powrót księgi do jesieni 1736 r. (#747–#750)</h3>
          <p>Koniec roku 1735 (<code>fol. 366r–367r</code>) przynosi zeznania świadków o przedśmiertnych wyznaniach Sebastyana Bartoszka (#747), kwitację Żyda Abrozy Pinkwasowicza z własnoręcznym podpisem hebrajskim dla miasta i pospólstwa na rozliczeniu 15 bitych talarów (#748), protestację szynkarki Szymonowej Podlasianki o pobicie w jarmark św. Katarzyny przez chłopów z Olbięcina (#748) oraz inkwizycję Rochli Ozyjowej (#749).</p>
          <p>Na karcie <code>fol. 367r</code> (#749) księga powraca z końca 1735 r. w jesień 1736 r. (<em>in Crastino post Festum Sancti Mathaei 1736 Anno</em>). Wpisano tu obdukcję Wojciecha Chorąbały ze wsi Rzeczycy Ziemiańskiej, poddanego stolnika wyszogrodzkiego Jana Michała Wronowskiego, pobitego w Wyżnicy (#749), ugodę o wyleczenie nogi Antoniego Jajczyka przez cyrulika za 11 zł od Jakuba Młynarza Grzebiennego (#749–#750) oraz wizję szkody w marchwi u Pawła Kudrela (#750).</p>
        </article>'''

analytics_html"""

anchor_chapters = "        </article>'''\n\nanalytics_html"
assert anchor_chapters in text, "Brak kotwicy rozdziałów"
text = text.replace(anchor_chapters, new_chapters, 1)

new_cards = """        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 117. Dział roku 1735, podwody do Opola i ceny zboża na targach (#727, #729)</h3>
            <span class="badge">Chronologia i gospodarka</span>
          </div>
          <p>Na <code>fol. 356r</code> (#727) umieszczono uroczysty nagłówek roku 1735, otwierający blok aktów z tego roku wszyty za kartami 1734 i 1736 r. W pierwszym wpisie szafarz Mikołaj Grzymek z trzema burmistrzami szukał koni na podwody z prowiantem do Opola, a na #727 i #729 zapisano trzy pełne notowania cen zbóż (pszenica ozima 7 zł 15 gr – 8 zł, żyto 4 zł – 4 zł 20 gr).</p>
          <p><strong>Znaczenie badawcze:</strong> Zestawienie cen z 1735 r. z cenami z 1736 r. (Partia 27) ujawnia gwałtowny ponad dwukrotny wzrost cen zbóż w Kraśniku między latem 1735 a latem 1736 roku.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 118. Proces o śmierć gospodyni Andrzeja Boguty w 1735 r. (#733–#736)</h3>
            <span class="badge">Prawo karne i obyczaje</span>
          </div>
          <p>Sprawa Andrzeja Boguty przeciw komornikowi Józefowi Furmanowi (<code>fol. 359r–360v</code>) stanowi rzadki przykład oceny związku przyczynowego w dawnym sądownictwie miejskim: mimo że gospodyni zmarła w siódmym dniu po rzuceniu jej o ziemię, sąd uwzględnił, iż po pobiciu dźwigała jeszcze we młynie pszenicę i żyto, skazując Furmanów na 10 zł kosztów pogrzebu, 5 grzywien i 3 dni więzienia.</p>
          <p><strong>Wartość źródłowa:</strong> Bogate zeznania sąsiadek dają żywy obraz konfliktów między właścicielami domów a komornikami w Kraśniku.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 119. Rachunki szelągowe Jakubowej Zyskowej z Manesem i przysięga na rodale (#745–#746)</h3>
            <span class="badge">Kredyt i relacje żydowskie</span>
          </div>
          <p>W dekrecie między Jakubową Zyskową a Eliaszową Jaśkową i jej zięciem Manesem (#745–#746) dokładnie przeliczono 53 naczynia trunków po 8 szelągów (<code>4 zł 21 gr 1 szel.</code>) przy 1 groszu = 3 szelągach. W kwestii spornych <code>11 zł 8 gr 2 szel.</code> sąd nakazał Manesowi przysięgę z żoną <em>«w Bożnicy na Rodale»</em>.</p>
          <p><strong>Znaczenie badawcze:</strong> Akt potwierdza zarówno precyzję obrachunków drobnomieszczańskich z karczmarzami żydowskimi, jak i stosowanie żydowskiej przysięgi na Torę (rodał) przez sąd kraśnicki.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 120. Podpis hebrajski Abrozy Pinkwasowicza oraz kowalstwo pod wartą żołnierską (#744, #748–#749)</h3>
            <span class="badge">Wojsko i gmina żydowska</span>
          </div>
          <p>Na <code>fol. 366v</code> (#748) Żyd Abroza Pinkwasowicz potwierdził własnoręcznym podpisem hebrajskim pełne rozliczenie z miastem i pospólstwem za siano, owies i krowę za 15 bitych talarów. Na #744 sąd rozstrzygnął spór kowali Franciszka Kosiołty i Wojciecha Żakowskiego o kucie koni dla żołnierzy pod wartą, a na #749 odnotowano powrót księgi do akt z jesieni 1736 roku.</p>
          <p><strong>Wartość źródłowa:</strong> Dokumenty te łączą ślady ciężarów wojskowych doby bezkrólewia z praktyką rozliczeń kredytowych miasta z obywatelami żydowskimi.</p>
        </article>'''
main_data_json"""

anchor_cards = "        </article>'''\nmain_data_json"
assert anchor_cards in text, "Brak kotwicy kart analitycznych"
text = text.replace(anchor_cards, new_cards, 1)

dst_path.write_text(text, encoding="utf-8")
print("Wygenerowano generate_j26_html_part30_authentic.py")
