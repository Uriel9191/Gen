#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tworzy generate_j26_html_part19_authentic.py na bazie Partii 18 (Rozdziały LXXIII–LXXVI i Karty 73–76)."""

with open("generate_j26_html_part18_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

replacements = [
    ("main_data_j26_part18.json", "main_data_j26_part19.json"),
    ("gen_data_j26_part18.json", "gen_data_j26_part19.json"),
    ("Partie 1–18 (skany 1–450 z 835)", "Partie 1–19 (skany 1–475 z 835)"),
    (
        "Partie 1–18: skany 1–450 z 835 (metryki, okładka, fol. 1r–221v) • AP Lublin",
        "Partie 1–19: skany 1–475 z 835 (metryki, okładka, fol. 1r–233v) • AP Lublin",
    ),
    ("Rozdziały I–LXXII", "Rozdziały I–LXXVI"),
    ("Karty 1–72", "Karty 1–76"),
    ("72 karty analityczne • 72 rozdziały syntezy", "76 kart analitycznych • 76 rozdziałów syntezy"),
]

for old, new in replacements:
    assert old in src, f"Brak kotwicy: {old}"
    src = src.replace(old, new)

new_chapters = """        </article>
        <article class="synthesis-chapter" id="rozdzial-73">
          <h3>Rozdział LXXIII. Regestryk wyrobu gorzałki i piwa, zwolnienie z podatku na budowę oraz spór Pilaszkiewicza z Rudkowskim (lipiec 1726, skany #451–#457)</h3>
          <p>Po dublecie mikrofilmowym karty 221v (#451) na fol. 222r wpisano unikalny <em>Regestryk piwa, gorzałki, słodu</em> dokumentujący pełne koszty produkcji gorzałki (4 korce żyta 26 zł, arenda 9 zł 22 gr, drwa, winiarz, drożdże, anyż) oraz piwa (36 zł 19 gr), a także rejestr depozytu Pana Trybalskiego (3 czerwone złote, 92 tynfy, szabla i suknia karmazynowa, #452).</p>
          <p>10 VII 1726 r. urząd zwolnił Marcina Zdyba z podatku na jeden rok na budowę domu na ojcowiźnie (#453). W tym samym okresie deputowani przeprowadzili wizję szkody w zbożu Augustyna Piotrowczyka (#453), rozstrzygnięto sprawę Matyjasza Pawłowskiego przeciw Reliankowi, Jardzykowi i Grządce (#454) oraz skazano Marcina Ryssaka w sporze z Bartoszem Zdybem (#456), a Kazimierz Pilaszkiewicz wniósł z żoną głośną manifestację przeciw ojczymowi Matyjaszowi Rudkowskiemu (#455, #457).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-74">
          <h3>Rozdział LXXIV. Wyrok eksmisyjny przeciw Rudkowskiemu, inwentarz dobytku i sprawa wesela u Pilaszkiewicza (lipiec–sierpień 1726, skany #458–#463)</h3>
          <p>Po wysłuchaniu zeznań pasierbicy i obrony Matyjasza Rudkowskiego (#458–#459) sąd wydał przed św. Jakubem 1726 r. obszerny wyrok: choć nie udowodniono cudzołóstwa, nakazano Rudkowskiemu ustąpić w ciągu roku z domu i gruntu na rzecz pasierba Kazimierza Pilaszkiewicza oraz oddać 6 funtów wosku do kaplicy NMP Różańcowej (#460–#461). Już po św. Annie 1726 r. wpisano szczegółowy spis przekazania wołów, krów, pługa, bron i chlewa (#462–#463).</p>
          <p>Równolegle na fol. 226r–227v odnotowano wyrok Adama Potokowicza przeciw Matyjaszowi Kidaczowi (#460), protestacje Jana Więckowskiego i Jana Barankowicza przeciw Janowi Chordejowskiemu (#461), inkwizycję Jana Wiącka o ogródek odkupiony od Soleckich (#461–#462) oraz wyrok przeciw Grzegorzowi Pilaszkiewiczowi za pobicie córki Matyjasza Kidacza na weselu (#463).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-75">
          <h3>Rozdział LXXV. Bójki w Stróży i Wilkołazie, wyrok w sprawie rotmistrza i spory cechowe (sierpień 1726, skany #464–#468)</h3>
          <p>Sierpniowe akta 1726 r. ukazują kontakty sądowe okolicznych wsi: obdukcję pracowitego Michała Tkaczyka z Wilkołaza po pobiciu w Stróży przez Tomasza Pająkowskiego oraz obdukcję Wojciecha Pydki ze Stróży przeciw Wilkołazanom (#464–#465). Przed św. Bartłomiejem sąd skazał kobiety miejskie (Radaczową i Szymkową Wdowę) na grzywny do zakrystii i więzienie za zniewagi wobec rotmistrza polnego skarbu i rzucanie kamieniami w strażników miejskich (#465–#466).</p>
          <p>Przed św. Augustynem 1726 r. Kazimierz Tokarczyk wygrał proces przeciw Mikołajowi Nowaczkowi o wyciągnięcie poduszki spod ciężko chorej żony, która następnie zmarła (#466–#467). Podcechmistrz Jędrzej Jankowicz zaprotestował przeciw cechmistrzowi Mikołajowi Okoniowi za zaniedbywanie sądów cechowych (#467), a we wrześniu Antoni Nowacki, Wojciech Tokarz i Marcin Kępa wnieśli kolejne obdukcje i protestacje (#467–#468).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-76">
          <h3>Rozdział LXXVI. Kuna z workiem za kradzież żyta, taksacja Balasy i spory z Chordejowskim (wrzesień–październik 1726, skany #469–#475)</h3>
          <p>We wrześniu 1726 r. sąd skazał Stanisława Balasę w sprawie żyda Ichima Dawidowicza o kradzież żyta z winiarni na zwrot należności oraz na siedzenie w niedzielę w kunie od różańca aż po sumie z workiem zawieszonym nad głową (#469). Krótko później przeprowadzono szczegółową taksację majątku Balasy (kontusz błękitny, żupan, kocioł, chałupka) na poczet długu 93 zł 15 gr (#473).</p>
          <p>Ponadto odnotowano wyrok Zofii Kępkowej przeciw Stanisławowi Reliankowi (#470), protestację Michała Żmindy przeciw Laybusiowi Dawidowiczowi (#470–#471), protestację żydów przeciw Abramowi i Mandlowi o rozbicie domu (#472), wyrok dla Elżbiety Macałowej przeciw Michałowi Żmindzie o ogródek Ruciński sprzed 32 lat (#474) oraz serię sporów i protestacji wokół Jana Chordejowskiego, Kazimierza Barankowicza i Antoniego Nowackiego (#474–#475).</p>
        </article>'''"""

old_ch_anchor = "        </article>'''\n\nanalytics_html"
assert old_ch_anchor in src, "Nie znaleziono kotwicy końca rozdziałów"
src = src.replace(old_ch_anchor, new_chapters + "\n\nanalytics_html", 1)

new_cards = """        </article>
        <article class="analytic-card">
          <h4>Karta 73. Regestryk piwa i gorzałki oraz zwolnienie podatkowe (skany #451–#457)</h4>
          <p>Dublet fol. 221v (#451), szczegółowy rachunek kosztów wyrobu gorzałki (46 zł 17 gr) i piwa (36 zł 19 gr), depozyt Trybalskiego oraz zwolnienie z podatku na rok dla Marcina Zdyba.</p>
          <div class="meta">Skany: #451–#457 • Lipiec 1726</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 74. Eksmisja Rudkowskiego i spis dobytku dla Pilaszkiewicza (skany #458–#463)</h4>
          <p>Dekret nakazujący Matyjaszowi Rudkowskiemu ustąpienie z domu i 6 funtów wosku do kaplicy NMP Różańcowej, inwentarz przekazanego dobytku (#462) oraz wyrok za pobicie na weselu (#463).</p>
          <div class="meta">Skany: #458–#463 • Lipiec–Sierpień 1726</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 75. Bójki w Stróży i Wilkołazie oraz opór przeciw strażnikom (skany #464–#468)</h4>
          <p>Obdukcje chłopów z Wilkołaza i Stróży (#464–#465), wyrok na Radaczową i Szymkową Wdowę za rzucanie kamieniami w strażników w sprawie rotmistrza oraz protestacja w cechu (#467).</p>
          <div class="meta">Skany: #464–#468 • Sierpień–Wrzesień 1726</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 76. Kuna z workiem nad głową i taksacja Balasy (skany #469–#475)</h4>
          <p>Kara kuny z workiem dla Stanisława Balasy w sprawie Ichima Dawidowicza (#469), taksacja ruchomości Balasy na 93 zł 15 gr (#473), sprawa o ogródek Ruciński oraz spory z Chordejowskim (#474–#475).</p>
          <div class="meta">Skany: #469–#475 • Wrzesień–Październik 1726</div>
        </article>'''"""

old_card_anchor = "        </article>'''\nmain_data_json"
assert old_card_anchor in src, "Nie znaleziono kotwicy końca kart analitycznych"
src = src.replace(old_card_anchor, new_cards + "\nmain_data_json", 1)

with open("generate_j26_html_part19_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Utworzono generate_j26_html_part19_authentic.py")
