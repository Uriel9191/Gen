import re

with open("generate_j23_html_part15_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

# 1. Podmiana ścieżek wejściowych i wyjściowej
src = src.replace("main_data_j23_part15.json", "main_data_j24_part1.json")
src = src.replace("gen_data_j23_part15.json", "gen_data_j24_part1.json")
src = src.replace("krasnik_j23_kompendium_calosc.html", "krasnik_j24_kompendium_calosc.html")

# 2. Podmiana nagłówków i metadanych Jednostki 24
replacements = [
    ("Jednostka 23 – Akta Miasta Kraśnika (1669–1684)", "Jednostka 24 – Akta Miasta Kraśnika (1682–1760)"),
    ("AP Lublin • Zespół 35/40/0 • Sygn. 35/40/0/1/23 (dawna sygn. 9 / mikr. 110401) [1669–1684]",
     "AP Lublin • Zespół 35/40/0 • Sygn. 35/40/0/1/24 (dawna sygn. 11 / mikr. 110403) [1682–1760]"),
    ("Akta Miasta Kraśnika – Księga Wójtowsko-Ławnicza i Acta Fundorum (J23)",
     "Akta Miasta Kraśnika – Księga Wójtowsko-Ławnicza i Sądu Łączonego (J24)"),
    ("Księga Wójtowsko-Ławnicza i Acta Fundorum (1669–1684) • Partie 1–15 (100% — skany 1–360 z 360) • Sygn. 35/40/0/1/23",
     "Księga Wójtowsko-Ławnicza i Sądu Łączonego (1682–1760) • Partia 1 (skany 1–25 z 339) • Sygn. 35/40/0/1/24"),
    ("Rozdziały I–LIX", "Rozdziały I–IV"),
    ("Karty 1–59", "Karty 1–4"),
    ("Postęp Indeksacji Jednostki 22", "Postęp Indeksacji Jednostki 24"),
    ("Całość jednostki: skany 1–360 z 360 (fol. 1r–180v + metryki, 100%) • AP Lublin",
     "Partia 1: skany 1–25 z 339 (fol. 1r–10r + metryki) • AP Lublin"),
    ("<div class=\"stat-value\">1669–1684 r.</div>", "<div class=\"stat-value\">1682–1760 r.</div>"),
    ("59 kart analitycznych • 59 rozdziałów syntezy", "4 karty analityczne • 4 rozdziały syntezy"),
    ("https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990144",
     "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990159"),
]

for old, new in replacements:
    assert old in src, f"Nie znaleziono ciągu: {old}"
    src = src.replace(old, new)

# 3. Podmiana bloku monograph_html i analytics_html
new_monograph = """'''        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział I: Kodykologia i Metryka Księgi Nr 11 (skany 1–5)</h2>
          <div class="chapter-content">
            <p>Jednostka archiwalna o sygnaturze <strong>35/40/0/1/24</strong> (dawna sygnatura <strong>Nr 11</strong>, mikrofilm AP Lublin nr <code>110403</code> z <code>30 X 1959 r.</code>, przygotowana do mikrofilmowania <code>11 IV 1959 r.</code>, format <code>33,5 × 21,5 cm</code>, łącznie <code>339</code> skanów) nosi tytuł archiwalny <em>[Księga wótowsko-ławnicza i sądu łączonego] (1682–1760)</em>, a na rękopiśmiennej okładce (#4) tytuł <em>Książka Aktów rożnych czynności cywilnych Miasta Kraśnika</em> z wykazem roczników (1682, 1735, 1749, 1755, 1757–1759, 1775–1776). Karta wyklejkowa (#5) zawiera wtórnie użyty druk XIX-wiecznej roty przysięgi świadków.</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział II: Spór spadkowy Katarzyny Parsiny i proces Żyda Feliksa z Jakubem Lisem (skany 6–13)</h2>
          <div class="chapter-content">
            <p>Pierwsze karty aktowe z <strong>1682 r.</strong> (<code>fol. 1r–4v</code>) otwiera kontynuacja głośnego sporu spadkowego wdowy po rajcy <strong>Macieju Parszy</strong> — <strong>Katarzyny Parsiny</strong> (wspieranej przez <strong>Jana Grudniewicza</strong>) przeciwko rajcy <strong>Marcinowi Sitarskiemu</strong> o majątek po zmarłej <strong>Marynie Susowskiej</strong> (#7–#8). Równolegle toczył się wielowątkowy proces Żyda <strong>Feliksa</strong> przeciwko <strong>Jakubowi Lisowi</strong> o wykup ćwierci roli po zmarłym <strong>Wojciechu Kieliance</strong> (z zeznaniami siedmiu świadków, w tym wójta gromadzkiego <strong>Macieja Cwikiełki</strong>, #9–#10). W skanach zidentyfikowano dublet mikrofilmowy karty <code>fol. 4v</code> (#12 i #13) z protestacją pracowitego <strong>Jana Kota</strong> z Dzierzkowic.</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział III: Dyscyplina cechowa i proces Konwentu o wyderkaf Wardęgów (skany 14–20)</h2>
          <div class="chapter-content">
            <p>Skany #14–#16 dokumentują sprawy z marca 1682 r., m.in. wyrok przeciwko <strong>Kazimierzowi Rosońskiemu</strong> za bezprawne wpisanie ucznia do cechu bez zgody cechmistrzów (#16) oraz zeznania w sporze rodzinnym <strong>Babrawskich</strong> (#14). Na skanach #17–#20 pojawia się warstwa z grudnia <strong>1683 r.</strong> — proces Wielebnych Kanoników Zakonnych Konwentu Kraśnickiego (reprezentowanych przez organistę i plenipotenta <strong>Jana Strzelowskiego</strong>) przeciwko braciom <strong>Jakubowi i Wojciechowi Wardęgom</strong> oraz <strong>Stanisławowi Magierowskiemu</strong> o zaległe czynsze wyderkafowe od sumy głównej <code>50 złp</code> (po <code>25 złp</code> na każdego z braci).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział IV: Podlesie, Zarasów i cechy kraśnickie wiosną 1682 r. (skany 21–25)</h2>
          <div class="chapter-content">
            <p>Ostatnia sekwencja Partii 1 (#21–#25, <code>fol. 8r–10r</code>) przynosi cenne materiały majątkowe i topograficzne z marca 1682 r.: ugodę <strong>Grzegorza Wolaka</strong> z <strong>Maciejem Kowalikiem</strong> o grunt na Zarasowie za <code>12 złp</code> (#21), zeznanie 60-letniego świadka <strong>Kaspra Świstka</strong> o dawnym podziale ról na Podlesiu po <strong>Michale Bernaku</strong> i <strong>Wawrzyńcu Kowaliku</strong> (#24), protestację szewca <strong>Sebastiana Świderskiego</strong> przeciw <strong>Stanisławowi Pączkowi</strong> o pobicie w gospodzie szewskiej oraz sprzedaż chałupki z ogrodem na Podlesiu przez <strong>Grzegorza i Agnieszkę Szadzików</strong> na rzecz <strong>Andrzeja Jodłowskiego</strong> za <code>66 złp</code> (#25).</p>
          </div>
        </article>'''"""

new_analytics = """'''        <article class="analytic-card">
          <h2 class="card-title">📦 1. Kodykologia Księgi Nr 11 i wyklejka XIX-wieczna (skany #1–#5)</h2>
          <div class="card-content">
            <p>Wolumin <strong>35/40/0/1/24</strong> (dawna sygnatura <strong>Nr 11</strong>, mikrofilm <code>110403</code>, format <code>33,5 × 21,5 cm</code>, <code>339</code> skanów) zawiera okładkę z wykazem roczników 1682–1776 (#4) oraz wtórnie użytą wyklejkę z drukowanym formularzem roty przysięgi (#5).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">⚖️ 2. Spór spadkowy Parsiny i dublet mikrofilmowy fol. 4v (#7–#8, #12–#13)</h2>
          <div class="card-content">
            <p>Kontynuacja procesu <strong>Katarzyny Parsiny</strong> przeciw rajcy <strong>Marcinowi Sitarskiemu</strong> (#7–#8) łączy Jednostkę 24 bezpośrednio z aktami Jednostki 23, a skany #12–#13 stanowią zidentyfikowany dublet mikrofilmowy karty <code>fol. 4v</code>.</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">⛪ 3. Wyderkaf Konwentu Kraśnickiego od braci Wardęgów — 50 złp (#17–#20)</h2>
          <div class="card-content">
            <p>Organista <strong>Jan Strzelowski</strong> jako plenipotent Konwentu Kraśnickiego dochodził w grudniu 1683 r. zaległego wyderkafu od sumy głównej <code>50 złp</code> obciążającej braci <strong>Jakuba i Wojciecha Wardęgów</strong> oraz <strong>Magierowskiego</strong> (#17–#20).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🏡 4. Podlesie, Zarasów i gospoda cechu szewskiego w 1682 r. (#21, #24–#25)</h2>
          <div class="card-content">
            <p>Zeznanie 60-letniego <strong>Kaspra Świstka</strong> (#24), sprzedaż chałupki na Podlesiu za <code>66 złp</code> (#25) oraz protestacja szewca <strong>Sebastiana Świderskiego</strong> (#25) ukazują realia własnościowe i cechowe Kraśnika w 1682 r.</p>
          </div>
        </article>'''"""

src = re.sub(r"monograph_html = '''.*?'''\n\nanalytics_html = '''.*?'''",
             f"monograph_html = {new_monograph}\n\nanalytics_html = {new_analytics}",
             src, count=1, flags=re.DOTALL)

with open("generate_j24_html_part1_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Utworzono generate_j24_html_part1_authentic.py")
