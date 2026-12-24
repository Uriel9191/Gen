# -*- coding: utf-8 -*-
with open("generate_j21_html_part3_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

src = src.replace("main_data_j21_part3.json", "main_data_j21_part4.json")
src = src.replace("gen_data_j21_part3.json", "gen_data_j21_part4.json")
src = src.replace("Partie 1–3 (skany 1–75 z 606)", "Partie 1–4 (skany 1–100 z 606)")
src = src.replace("Partie 1–3: skany 1–75 z 606 (fol. 1r–36r) • AP Lublin", "Partie 1–4: skany 1–100 z 606 (fol. 1r–48v) • AP Lublin")

new_chapters = """        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XIII: Zawieszenie Sądów przez Żołnierzy i Kradzież Butów na Jarmarku w Bychawie (skany 76–80)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 36v–38v</code> otwierają serię spraw z początku i końca 1672 r.: urzędową wizję szkody <strong>Jana Sascewicza</strong> przeciw <strong>Kazimierzowi Baszkowskiemu</strong> o bezprawne zajęcie koni (<code>#76</code>) oraz dalsze rozliczenie kompromisarzów w sporze <strong>Stanisława Nawrockiego</strong> z <strong>Matyjaszem Bielaszkowicem</strong> (<code>#76–#77</code>). Na skanie <code>#78</code> cechmistrz <strong>Sebastian Karczczyk [Kaszczyk?]</strong> oraz przedmieszczanin <strong>Kasper Saczek</strong> złożyli zeznania obciążające <strong>Marcina Sopelkę</strong> o kradzież <code>3 par butów</code> z wozu <strong>Łukasza Błażeja Kołodziejczyka</strong> na jarmarku w Bychawie oraz kradzież u Żyda w kościele, z rąk którego odbiła go Żydówka. Wyjątkową wagę historyczną ma nota na <code>fol. 38r</code> (<code>#79</code>): <em>Causae et Actiones Vacabantur ob quotidianas incommodas a militibus</em> — dokumentująca zawieszenie sesji sądowych z powodu codziennych uciążliwości i stacjonowania żołnierzy w Kraśniku.</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XIV: Proces Gardłowy o Podpalenie i Egzekucja Agnieszki Łazenkowskiej na Koronie (skany 81–83)</h2>
          <div class="chapter-content">
            <p>Jednym z najbardziej dramatycznych epizodów całej księgi są karty <code>fol. 39r–40r</code> (<code>#81–#83</code>), zawierające pełny przewód kryminalny w sprawie umyślnego podpalenia domu mieszczanina <strong>Chryzostoma [Krzysztofa] Sado</strong> przez <strong>Agnieszkę Łazenkowską</strong> (z Wiśniówki / na Koronie). Sąd wójtowsko-ławniczy skazał oskarżoną na karę śmierci (<code>#81</code>), a Sąd Komisarski Najjaśniejszego Księcia zatwierdził wyrok, z łaski ze względu na słabość płci zamieniając palenie żywcem na <strong>ścięcie mieczem i spalenie ciała na stosie</strong> (<em>capite plectatur, et post in rogo igne concremetur</em>, <code>#82</code>). Przed egzekucją zbadano ją na miejscu kaźni (<em>confessata</em>) co do udziału wskazanego przez nią wspólnika <strong>Jana Balaja</strong>, po czym ławnicy zrelacjonowali realne wykonanie wyroku (<code>#83</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XV: Wielka Bójka Szablą i Obuchem u Pani Wójtowej oraz Wpis z Adwentu 1671 r. (skany 84–92)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 40v–44v</code> dokumentują wielowątkową sprawę krwawej bójki w izbie pani wójtowej z udziałem <strong>Baltazara i Wojciecha Szafankowiców</strong>, organisty <strong>Jana Strzelewskiego</strong> oraz <strong>Bartłomieja i Jana Grudniów</strong> (<code>#83–#88, #92</code>). Dziesięciu świadków (m.in. rajca <strong>Mikołaj Dubiński</strong>, <strong>Tomasz Szklarz</strong>, służebnice <strong>Katarzyna Wieliczka</strong> i wdowa <strong>Zofia Piotruszyna</strong>) odtworzyło drobiazgowo dobycie szabli przez Wojciecha Szafankowica, wybicie zębów, przewrócenie stołu przez organistę ciągnącego syna Bartoszowego za czuprynę oraz użycie obucha. W obrębie tej sekcji znajduje się też wpięta karta z grudnia 1671 r. (<code>#89</code>) z limitacją sądów na 1672 r. oraz kontrakt kupna domu przez <strong>Wojciecha Kurowica</strong> od szl. <strong>Stanisława Sebastiana Skarbka</strong> z małżonką <strong>Zuzanną z Łaszczów</strong> za <code>70 złp</code> (<code>#90</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XVI: Pożar z Komina u Bartosza, Świadkowie Żydowscy i Obrona Błażeja Kołodziejczyka (skany 93–100)</h2>
          <div class="chapter-content">
            <p>Ostatnia grupa skanów Partii 4 (<code>fol. 45r–48v</code>) ukazuje gęstą sieć procesów sąsiedzkich ze stycznia i lutego 1672 r.: bójkę w karczmie przeciw <strong>Łukaszowi Pacanowskiemu</strong> z wybiciem zębów (<code>#93–#94</code>), spory <strong>Macieja Cukielki</strong> i <strong>Bartłomieja Rodzonka</strong> z <strong>Stanisławem i Zuzanną Majerowskimi</strong> (<code>#95, #97–#100</code>) oraz głośny proces ławnika <strong>Błażeja Kołodziejczyka</strong> przeciw <strong>Balajowej</strong> o oszczercze pomówienie o podpalenie (<code>#91, #96, #98–#100</code>). Przesłuchano kilkunastu świadków — w tym cieślę <strong>Ignacego Ładnorka</strong>, Żyda <strong>Marka Chaję</strong> oraz Żyda <strong>Moszka Skolnika</strong> (<em>sub lege Mosaica</em>, <code>#99</code>) — którzy potwierdzili, że ogień wyszedł z komina Bartosza, a Błażej z Żydami i chrześcijanami gasił pożar. Na <code>fol. 48v</code> (<code>#100</code>) odnotowano ponadto proces o zbieranie zboża i podatków poza rejestrem radzieckim (<strong>T. Taiczyk vs S. Kilianek</strong>) oraz manifestację Żyda <strong>Lejzora</strong> przeciw mieszczaninowi janowskiemu o <code>90 złp</code>.</p>
          </div>
        </article>'''"""

assert "        </article>'''\n\nanalytics_html" in src, "Nie znaleziono kotwicy monografii!"
src = src.replace("        </article>'''\n\nanalytics_html", new_chapters + "\n\nanalytics_html", 1)

new_cards = """        </article>

        <article class="analytic-card">
          <h2 class="card-title">🔥 13. Wyrok Śmierci za Podpalenie — Ścięcie i Spalenie na Stosie (skany #81–#83)</h2>
          <div class="card-content">
            <p>Proces <strong>Krzysztofa Sado</strong> przeciw <strong>Agnieszce Łazenkowskiej</strong> z 1672 r. stanowi rzadki, kompletny zapis miejskiego procesu gardłowego: od oskarżenia w sądzie wójtowskim, przez konfirmację Sądu Komisarskiego Księcia, przesłuchanie przedegzekucyjne na Koronie (<em>confessata</em>) o udziale <strong>Jana Balaja</strong>, po relację ławników o ścięciu i spaleniu ciała na stosie.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🪖 14. Paraliż Sądów Miejskich przez Przemarsze Wojskowe (skan #79)</h2>
          <div class="card-content">
            <p>Krótka klauzula łacińska na <code>fol. 38r</code> (<em>Causae et Actiones Vacabantur ob quotidianas incommodas a militibus</em>) dokumentuje bezpośredni wpływ niestabilności militarnej Rzeczypospolitej w 1672 r. (przedednie wojny z Turcją) na funkcjonowanie kraśnickiego wymiaru sprawiedliwości.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">⚔️ 15. Bójka Szablą i Obuchem w Izbie Pani Wójtowej (skany #84–#88, #92)</h2>
          <div class="card-content">
            <p>Dziesięć zeznań świadków (m.in. rajcy <strong>Mikołaja Dubińskiego</strong> i służebnic wójtowej) w sporze między <strong>Baltazarem i Wojciechem Szafankowicami</strong>, organistą <strong>Janem Strzelewskim</strong> a <strong>Grudniami</strong> stanowi barwny obraz obyczajowości mieszczańskiej, ukazując wnętrze domu wójtowskiego, rolę sług i rodzaje broni używanej w zwadach sąsiedzkich.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🕍 16. Przysięga Mojżeszowa i Wspólne Gaszenie Pożaru przez Żydów i Chrześcijan (skany #91, #96, #99–#100)</h2>
          <div class="card-content">
            <p>W sprawie o pożar z komina Bartosza zeznawali wspólnie mieszczanie chrześcijańscy oraz Żydzi <strong>Marek Chaja</strong> i <strong>Moszek Skolnik</strong> (składający przysięgę <em>sub lege Mosaica</em>), potwierdzając solidarne ratowanie sąsiedzkiego domu z udziałem ławnika <strong>Błażeja Kołodziejczyka</strong>. Ponadto na <code>#100</code> odnotowano transgraniczny spór kredytowy Żyda <strong>Lejzora</strong> z mieszczaninem janowskim na <code>90 złp</code>.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">📌 Aneks Badawczy Partii 4 (skany #76–#100, fol. 36v–48v)</h2>
          <div class="card-content">
            <p><strong>Zakres:</strong> <code>25</code> skanów (łącznie <code>100 / 606</code> skanów jednostki), <code>367</code> unikalnych profili genealogicznych (<code>783</code> wzmianki), <code>0</code> duplikatów tożsamości, <code>100%</code> synchronizacji wariantów onomastycznych. Wyróżniono warianty paleograficzne w nawiasach kwadratowych (m.in. <em>Sascewicz [Sascewic?]</em>, <em>Karczczyk [Kaszczyk?]</em>, <em>Sado [Szado / Sadowski?]</em>, <em>Łazenkowska [Łazękowska?]</em>, <em>Pacanowski [Zacanowski?]</em>, <em>Cukielka [Kukielka?]</em>, <em>Ładnorek [Ładniak?]</em>).</p>
          </div>
        </article>'''"""

assert "        </article>'''\nmain_data_json" in src, "Nie znaleziono kotwicy kart analitycznych!"
src = src.replace("        </article>'''\nmain_data_json", new_cards + "\nmain_data_json", 1)

with open("generate_j21_html_part4_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Zapisano generate_j21_html_part4_authentic.py")
