from pathlib import Path

src_path = Path("/home/ubuntu/workspace/Gen/generate_j26_html_part25_authentic.py")
dst_path = Path("/home/ubuntu/workspace/Gen/generate_j26_html_part26_authentic.py")

text = src_path.read_text(encoding="utf-8")

replacements = [
    ("main_data_j26_part25.json", "main_data_j26_part26.json"),
    ("gen_data_j26_part25.json", "gen_data_j26_part26.json"),
    ("Partie 1–25 (skany 1–625 z 835)", "Partie 1–26 (skany 1–650 z 835)"),
    (
        "Partie 1–25: skany 1–625 z 835 (metryki, okładka, fol. 1r–305v) • AP Lublin",
        "Partie 1–26: skany 1–650 z 835 (metryki, okładka, fol. 1r–318r) • AP Lublin",
    ),
    ("Rozdziały I–C", "Rozdziały I–CIV"),
    ("Karty 1–100", "Karty 1–104"),
    (
        "100 kart analitycznych • 100 rozdziałów syntezy",
        "104 karty analityczne • 104 rozdziały syntezy",
    ),
]

for old, new in replacements:
    assert old in text, f"Brak kotwicy: {old}"
    text = text.replace(old, new)

new_chapters = """        </article>
        <article id="rozdzial-101" class="chapter-card">
          <h3>Rozdział CI. Pożar miasta przed 1732 r., proces kryminalny z Suchyni i uszkodzenia kart (#626–#633)</h3>
          <p>Otwarcie Partii 26 (<code>fol. 306r–309v</code>) dokumentuje rozprawy z końca maja i czerwca 1732 r. Obok spraw majątkowych i sąsiedzkich (Marcin Cwieka z Janem Barankowiczem o 12 zł, #626; Paweł Wiatrek z Marcinową Wardężyną, #626–#627) w rezygnacji Jędrzeja Jankowicza i Magdaleny Śmigurówny na rzecz Moszka Gorayskiego i Rochli Zelikówny za 200 zł odnotowano ważną wzmiankę o wcześniejszym pożarze miasta (<em>«podczas Miasta Spalenia się zgorzała»</em>, #627).</p>
          <p>Wyjątkowy charakter ma proces kryminalno-obyczajowy z Suchyni (#629, <code>fol. 307v</code>) z dobrowolnym wyznaniem Jana Muszki i jego stryjecznej siostry Maryny Smoczkówny, a także bójka z dobyciem szabli i poderznięciem palca pocztowemu J.M.P. Rotmistrza przez Maryasza Taraszka (#629–#631). Kodykologicznie karty <code>fol. 307v–309v</code> (#629–#633) posiadają znaczne ubytki papieru przy krawędziach.</p>
        </article>
        <article id="rozdzial-102" class="chapter-card">
          <h3>Rozdział CII. Przeskok chronologiczny 1732 → 1733 oraz spory sąsiedzkie jesieni 1733 r. (#634–#641)</h3>
          <p>Na karcie <code>fol. 310r</code> (#634) po zakończeniu dylacji z 1732 r. (Stanisław Mendalka z Walentym Tokarczykiem) następuje wyraźny przeskok chronologiczny księgi bezpośrednio do listopada 1733 r. (<em>Feria 2da ante Festum Sancti Martini Episcopi 1733</em>). Od tego miejsca (#634–#641) dominują dwa rozbudowane procesy sąsiedzkie.</p>
          <p>Pierwszy toczył się między Augustynem Piotrowczykiem a Stanisławem Reliankiem i Stanisławem Pyzikiem o dwukrotne zawleczenie zdechłej świni na podwórze Piotrowczyka, pobicie w sadzie księżym i oskarżenie o kradzież snopków (#634–#641). Drugi dotyczył bójki na weselu po wybijaniu drzwi przez Janową Małborską u Maryasza Latosiewicza, zakończonej skazaniem Marcina Latosiewicza za uderzenie kijem Jana Małborskiego oraz obowiązkiem przeproszenia Antoniego Pilaszkiewicza (#637–#641).</p>
        </article>
        <article id="rozdzial-103" class="chapter-card">
          <h3>Rozdział CIII. Wojna o sukcesję polską w gospodzie u Rochli, spory o chusty i ławkę u wody (grudzień 1733 r., #642–#647)</h3>
          <p>Grudniowe sesje 1733 r. (<code>fol. 314r–316v</code>) przynoszą niezwykłe echo wielkiej polityki europejskiej w Kraśniku. Wpis #646 dokumentuje protestację burmistrza Szymona Frankiewicza przeciw Janowi Fissierowi kotlarzowi (potwierdzoną przez świadka Pawła Wilkosia z Biłgoraja), który w gospodzie u Rochli krytykował zaciąg załogi przez Wilczyńskiego i Pilaszkiewicza oraz mówił o marszu króla Fryderyka na koronację do Krakowa w trzydzieści tysięcy i przekupstwie panów polskich między Fryderykiem a Leszczyńskim.</p>
          <p>Ponadto na #642–#647 odnotowano proces Łukasza Wójcika z braćmi Mikołajem i Pawłem Biegajczykami o wieprza i bójkę, sprawę Mikołaja Przepada i Adama Posoniackiego przeciw Grzegorzowi Rzepce o kradzież chust z apelacją do Sądu Radzieckiego (#644–#645), skargę Ozyjowej przeciw Jędrzejowej Jankowiczowej (#645) oraz dekret Bartosza Zdyba o zrzucenie córki z ławki u studni (#647).</p>
        </article>
        <article id="rozdzial-104" class="chapter-card">
          <h3>Rozdział CIV. Początek 1734 r. i dziesięcioletni audyt rachunków cechu szewskiego (#648–#650)</h3>
          <p>Na karcie <code>fol. 317r</code> (#648) księga przechodzi z Bożego Narodzenia 1733 r. w styczeń 1734 r. (<em>Feria 4ta post Dominicam 1mam Epiphaniae 1734to</em>). Pierwszy wyrok nowego roku dotyczył wybicia okien w mróz w domu Żyda Józefa Chaimowicza i Rochy Jakubowiczowej przez sześciu czeladników i mieszczan (skazanych na 6 zł na naprawę okien, 3 zł sądowi i po 1 zł 15 gr od osoby, #648–#649).</p>
          <p>Kluczowym aktem ustrojowo-cechowym zamykającym Partię 26 jest manifestacja i dekret byłego cechmistrza szewskiego Michała Grymuzy przeciw dawnemu i obecnemu cechmistrzowi Mikołajowi Okuniowi (#649–#650). Podczas gdy Grymuza przedstawił deputowanym miejskim rejestry percept (94 zł 10 gr) i expens (94 zł 9 gr), Okuń nie okazał rachunków za 9,5–10 lat, za co sąd ukarał go kosztami i grzywnami dla Grymuzy oraz podcechmistrza Stanisława Kidackiego (#650).</p>
        </article>'''

analytics_html"""

anchor_chapters = "        </article>'''\n\nanalytics_html"
assert anchor_chapters in text, "Brak kotwicy rozdziałów"
text = text.replace(anchor_chapters, new_chapters, 1)

new_cards = """        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 101. Echo wojny o sukcesję polską 1733 r. w gospodzie u Rochli (#646–#647)</h3>
            <span class="badge">Historia polityczna</span>
          </div>
          <p>Na <code>fol. 316r</code> (#646, grudzień 1733 r.) burmistrz Szymon Frankiewicz i świadek Paweł Wilkoś z Biłgoraja zeznali, że podchmielony kotlarz Jan Fissier krytykował w szynku zaciąg załogi miejskiej przez Wilczyńskiego i Pilaszkiewicza oraz mówił głośno o marszu elektora saskiego Fryderyka (Augusta III) w 30 tysięcy na koronację do Krakowa i braniu pieniędzy przez panów polskich w rywalizacji z Leszczyńskim.</p>
          <p><strong>Znaczenie badawcze:</strong> Bezpośredni zapis opinii politycznej rzemieślnika w trakcie podwójnej elekcji 1733 r. stanowi unikatowe źródło do recepcji wojny sukcesyjnej w małym mieście Ordynacji Zamojskiej.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 102. Dziesięcioletni audyt finansowy cechu szewskiego (1734 r., #649–#650)</h3>
            <span class="badge">Cechy i rachunkowość</span>
          </div>
          <p>W styczniu 1734 r. (<code>fol. 317v–318r</code>) rozstrzygnięto spór o rachunkowość cechu szewskiego między byłym cechmistrzem Michałem Grymuzą a Mikołajem Okuniem. Grymuza rozliczył przed burmistrzami Szymonem Marszałkiem i Andrzejem Zdybiowiczem perceptę (94 zł 10 gr) i expensę (94 zł 9 gr) z superatą 28 zł 3 gr, podczas gdy Okuń nie przedstawił rejestrów za 9,5–10 lat.</p>
          <p><strong>Wartość źródłowa:</strong> Akt ilustruje kontrolę finansową rady miejskiej nad budżetami cechów rzemieślniczych.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 103. Przeskok chronologiczny 1732 → 1733 oraz stan zachowania kart (#629–#634)</h3>
            <span class="badge">Kodykologia i chronologia</span>
          </div>
          <p>Karty <code>fol. 307v–309v</code> (#629–#633) wykazują znaczne ubytki papieru przy krawędziach (szczególnie <code>fol. 309v</code> na #633). Na <code>fol. 310r</code> (#634) następuje kolejny wyraźny przeskok chronologiczny w księdze — z lata 1732 r. bezpośrednio do listopada 1733 r.</p>
          <p><strong>Uwaga archiwalna:</strong> Mimo ciągłości numeracji kart (<code>309 → 310</code>), między czerwcem 1732 r. a listopadem 1733 r. brakuje zapisów sesji sądowych z ponad roku.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 104. Proces kryminalno-obyczajowy z Suchyni i wzmianka o pożarze miasta (#627, #629)</h3>
            <span class="badge">Prawo i klęski</span>
          </div>
          <p>Na <code>fol. 307v</code> (#629) wpisano rzadką w aktach miejskich dobrowolną konfessatę kryminalną z polecenia dworskiego w sprawie kazirodztwa Jana Muszki i Maryny Smoczkówny ze wsi Suchyni. Z kolei na <code>fol. 306v</code> (#627) w rezygnacji Jędrzeja Jankowicza utrwalono pamięć o pożarze miasta, w którym spłonęła chałupa.</p>
          <p><strong>Znaczenie badawcze:</strong> Wzmianki te poszerzają obraz kompetencji sądu wójtowsko-ławniczego oraz materialnych skutków pożarów w Kraśniku w pierwszej połowie XVIII wieku.</p>
        </article>'''
main_data_json"""

anchor_cards = "        </article>'''\nmain_data_json"
assert anchor_cards in text, "Brak kotwicy kart analitycznych"
text = text.replace(anchor_cards, new_cards, 1)

dst_path.write_text(text, encoding="utf-8")
print("Wygenerowano generate_j26_html_part26_authentic.py")
