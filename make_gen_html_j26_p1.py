# -*- coding: utf-8 -*-
with open('generate_j25_html_part1_authentic.py', 'r', encoding='utf-8') as f:
    src = f.read()

replacements = [
    ("main_data_j25_part1.json", "main_data_j26_part1.json"),
    ("gen_data_j25_part1.json", "gen_data_j26_part1.json"),
    ("krasnik_j25_kompendium_calosc.html", "krasnik_j26_kompendium_calosc.html"),
    ("6990171", "6990198"),
    ("Jednostka 25 – Akta Miasta Kraśnika (1689–1690)", "Jednostka 26 – Akta Miasta Kraśnika (1698–1737)"),
    ("Sygn. 35/40/0/1/25 (dawna sygn. 14 / mikr. 110406) [1689–1690]", "Sygn. 35/40/0/1/26 (dawna sygn. 13 / mikr. 110405) [1698–1737]"),
    ("Akta Miasta Kraśnika – Księga Wójtowska (J25)", "Akta Miasta Kraśnika – Księga Różnych Czynności Cywilnych (J26)"),
    ("Promptuarium Causarum et Inscriptionum coram Iudicio Aduocatali et Scabinali (1689–1690) • Partia 1 (skany 1–25 z 179) • Sygn. 35/40/0/1/25", "Księga wójtowsko-ławnicza, radziecka i sądu łączonego. Rejestry podatkowe (1698–1737) • Partia 1 (skany 1–25 z 835) • Sygn. 35/40/0/1/26"),
    ("Postęp Indeksacji Jednostki 25", "Postęp Indeksacji Jednostki 26"),
    ("Partia 1: skany 1–25 z 179 (metryki, okładka, fol. 1r–10r) • AP Lublin", "Partia 1: skany 1–25 z 835 (metryki, okładka, fol. 1r–11r) • AP Lublin"),
    ("1689–1690 r.", "1698–1737 r."),
    ('<option value="1656">Rok 1656</option>', '<option value="1701">Rok 1701</option>'),
    ('<option value="1657">Rok 1657</option>', '<option value="1703">Rok 1703</option>'),
    ('<option value="1658">Rok 1658</option>', '<option value="1719">Rok 1719</option>'),
    ('<option value="1664">Rok 1664</option>', '<option value="1959">Metryki 1959</option>'),
    ('<option value="1668">Rok 1668</option>\n            <option value="1683">Rok 1683</option>\n            <option value="1686">Rok 1686</option>\n            <option value="1695">Rok 1695</option>\n            <option value="1697">Lata 1697–1700</option>', ''),
]

for old, new in replacements:
    assert old in src, f"Nie znaleziono kotwicy: {old}"
    src = src.replace(old, new)

start_m = src.index("monograph_html = '''")
end_m = src.index("analytics_html = '''")
new_monograph = """monograph_html = '''        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział I: Kodykologia Księgi Nr 13, metryki mikrofilmu 110405 i protokoły z 1701 r. (skany 1–8)</h2>
          <div class="chapter-content">
            <p>Jednostka archiwalna <strong>35/40/0/1/26</strong> (dawna sygnatura <strong>Nr 13</strong>, mikrofilm AP Lublin nr <code>110405</code> z <code>1 XI 1959 r.</code>, przygotowana do mikrofilmowania <code>13 IV 1959 r.</code>, wymiary <code>22,5 × 20 cm</code>, <code>835</code> skanów w paczce cyfrowej wobec <code>815</code> zadeklarowanych na metryczce) nosi na przedniej okładce tytuł <em>Książka różnych czynności gruntnych miasta Kraśnika</em> z wykazem lat <code>1701–1737 (1791)</code>, liczbą <code>410</code> kart oraz rosyjską adnotacją inwentarzową <code>По описи № 465</code> (#1–#5; skan #2 jest dubletem metryki początkowej). Karta informacyjna (#4) odnotowuje strony puste niefilmowane (<code>2v, 31v, 118v, 385v, 408v, 409v, 411</code>). Otwierające księgę protokoły z <strong>3–10 I 1701 r.</strong> dokumentują protestację <strong>Jakuba Golca</strong> z Zakrzowa w sprawie kradzionego konia wartości <code>60 zł</code> (#6), obdukcje ran <strong>Macieja Pietrowczyka</strong> pobitego w karczmie <strong>Barucha</strong> i Żyda <strong>Jakuba</strong> obrabowanego na drodze z jarmarku (#7) oraz skargę starozakonnego <strong>Arona Mojżeszowicza</strong> przeciw <strong>Antoniemu Grymuzie</strong> i <strong>Janowi Barankiewiczowi</strong> (#8).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział II: Przeskok do roku 1719, karta z 1703 r. na Piaskach i taksa zbożowa (skany 9–15)</h2>
          <div class="chapter-content">
            <p>Po pustym odwrociu <code>fol. 2v</code> księga przechodzi zgodnie z wykazem okładki do roku <strong>1719</strong> (<code>fol. 3r–6r</code>), przy czym między kartami z 1719 r. wszyto oryginalną kartę z <strong>30 IV 1703 r.</strong> (#13) zawierającą sprzedaż roli na Przedmieściu Piaski przez <strong>Wojciecha</strong> i <strong>Mateusza Kosteckich</strong> na rzecz <strong>Bartłomieja Kosteckiego</strong> i <strong>Agnieszki Tokarzówny</strong> za <code>237 zł</code> (za burmistrza <strong>Stanisława Soleckiego</strong> i wójta <strong>Tomasza Janiewicza</strong>). W aktach z marca <strong>1719 r.</strong> odnotowano proces burmistrza <strong>Kazimierza Soleckiego</strong> z <strong>Janem Bielą</strong> o zasianie pola (plon wartości <code>85 zł</code>, #11), ugodę <strong>Kazimierza Barankiewicza</strong> z <strong>Janem Bielą</strong> na <code>36 zł</code> (#12), intromisję w długu ks. <strong>Michała Żmijewskiego</strong> (#15) oraz niezwykle cenną urzędową <strong>taksę zboża</strong> z 19 III <strong>1719 r.</strong> na korcu lubelskim (żyto <code>5 zł 15 gr</code>, pszenica <code>9 zł 15 gr</code>, jęczmień <code>4 zł 20 gr</code>, tatarka <code>4 zł</code>, owies <code>2 zł 9 gr</code>, groch <code>11 zł</code>, #15).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział III: Proces o pasamany Icka Jarosławskiego i mandat ordynata Zamoyskiego (skany 16–20)</h2>
          <div class="chapter-content">
            <p>Sesje z 20 III – 28 IV <strong>1719 r.</strong> (<code>fol. 6v–8v</code>) przynoszą wyrok karny przeciw <strong>Stanisławowi Bębikowi</strong> za kradzieże zboża, w którym sąd łaskawie zamienił szubienicę i pręgierz na rózgi lub wygnanie ze względu na młody wiek i dzieci skazanego (#16). Centralnym procesem jest sprawa kupca żydowskiego <strong>Icka Jarosławskiego</strong> przeciw <strong>Stanisławowi Biegajowi</strong> o kradzież <code>14</code> sztuk pasamanów aksamitnych i jedwabnych oraz koronek wartości <code>142 zł</code> na jarmarku św. Franciszka (#17, #19), powiązana z oblatowanym mandatem ordynata <strong>Tomasza Józefa Zamoyskiego</strong> z 24 III <strong>1719 r.</strong> (#18). Ponadto kantor kościoła kraśnickiego <strong>Jakub Zieliński</strong> sprzedał ogród po śp. <strong>Adamie</strong> i <strong>Zofii Zalewskich</strong> za <code>12 zł</code> (#17), a wdowa <strong>Katarzyna Lisowa</strong> z synem <strong>Jakubem</strong> sprzedali pół roli na Górach <strong>Rozalii</strong> za <code>100 zł</code> (#19–#20).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział IV: Trybunał Zamoyski, składka 300 zł i spór o dom za 1700 zł (skany 21–25)</h2>
          <div class="chapter-content">
            <p>Końcowe karty Partii 1 (<code>fol. 9r–11r</code>, 3–16 V <strong>1719 r.</strong>) dokumentują skazanie <strong>Jana Sardzika</strong> na grzywny i tydzień więzienia za pobicie syna <strong>Michała Kępy</strong> przy orce (#20–#21), obdukcję Żyda <strong>Gyda Moszkowicza</strong> (#21), obwieszczenie sesji <strong>Trybunału Zamoyskiego</strong> i komisji przy łaźni żydowskiej z 9 V <strong>1719 r.</strong> (#22) oraz głośny spór żydowskich kupców <strong>Eliasza Moszkowicza</strong> i <strong>Ofsi Moszkowicza</strong> o kupno domu w Kraśniku za <code>1700 zł</code> (#23–#24). Na karcie <code>fol. 10v</code> (#24) wpisano uchwaloną 12 V <strong>1719 r.</strong> składkę podatkową <code>300 zł</code> na rezydencję J.P. <strong>Michała Żmigrodzkiego</strong> (Miasto i Góry/Podlesie <code>95 zł</code>, Piaski <code>108 zł 17 gr</code>, Zarzyce <code>95 zł 9 gr</code>), a partię zamyka proces spadkowy <strong>Wojciecha Wąsowika</strong> z <strong>Adamem Głowackim</strong> o sukcesję po <strong>Wawrzyńcu Wiatrze</strong> (#25).</p>
          </div>
        </article>'''

"""

start_a = src.index("analytics_html = '''")
end_a = src.index("main_data_json = json.dumps")
new_analytics = """analytics_html = '''        <article class="analytic-card">
          <h2 class="card-title">📖 1. Metryki mikrofilmu 110405, rosyjski opis i akta z 1701 r. (#1–#8)</h2>
          <div class="card-content">
            <p>Księga <strong>35/40/0/1/26</strong> (<code>Nr 13</code>, <code>22,5 × 20 cm</code>) otwiera się metrykami z <strong>1959 r.</strong> (dublet na #1–#2), okładką z XIX-wieczną adnotacją <em>По описи № 465</em> (#5) oraz protokołami ze stycznia <strong>1701 r.</strong> (#6–#8).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🌾 2. Taksa zbożowa z 19 marca 1719 r. i wszyta karta z 1703 r. (#13, #15)</h2>
          <div class="card-content">
            <p>Między protokoły z <strong>1719 r.</strong> wszyto sprzedaż roli na Piaskach z <strong>1703 r.</strong> za <code>237 zł</code> (#13), a pod datą 19 III <strong>1719 r.</strong> zapisano pełną taksę cen zbóż na korcu lubelskim (#15).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🧵 3. Kradzież pasamanów za 142 zł i mandat ordynata Zamoyskiego (#17–#19)</h2>
          <div class="card-content">
            <p>Kupiec <strong>Icek Jarosławski</strong> dochodził przed sądem miejskim skradzionych na jarmarku pasamanów wartości <code>142 zł</code> (#17, #19), a w aktach oblatowano mandat ordynata <strong>Tomasza Józefa Zamoyskiego</strong> (#18).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🏘️ 4. Spór o dom za 1700 zł i składka podatkowa 300 zł (#23–#24)</h2>
          <div class="card-content">
            <p>Żydzi <strong>Eliasz</strong> i <strong>Ofsia Moszkowiczowie</strong> procesowali się o dom wartości <code>1700 zł</code> (#23–#24), a 12 V <strong>1719 r.</strong> miasto uchwaliło składkę <code>300 zł</code> na rezydencję <strong>Michała Żmigrodzkiego</strong> z podziałem na dzielnice (#24).</p>
          </div>
        </article>'''
"""

src = src[:start_m] + new_monograph + src[start_a:]
start_a2 = src.index("analytics_html = '''")
end_a2 = src.index("main_data_json = json.dumps")
src = src[:start_a2] + new_analytics + src[end_a2:]

with open('generate_j26_html_part1_authentic.py', 'w', encoding='utf-8') as f:
    f.write(src)

print("Zapisano generate_j26_html_part1_authentic.py.")
