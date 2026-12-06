#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tworzy generate_j26_html_part20_authentic.py na bazie Partii 19 (Rozdziały LXXVII–LXXX i Karty 77–80)."""

with open("generate_j26_html_part19_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

replacements = [
    ("main_data_j26_part19.json", "main_data_j26_part20.json"),
    ("gen_data_j26_part19.json", "gen_data_j26_part20.json"),
    ("Partie 1–19 (skany 1–475 z 835)", "Partie 1–20 (skany 1–500 z 835)"),
    (
        "Partie 1–19: skany 1–475 z 835 (metryki, okładka, fol. 1r–233v) • AP Lublin",
        "Partie 1–20: skany 1–500 z 835 (metryki, okładka, fol. 1r–245v) • AP Lublin",
    ),
    ("Rozdziały I–LXXVI", "Rozdziały I–LXXX"),
    ("Karty 1–76", "Karty 1–80"),
    ("76 kart analitycznych • 76 rozdziałów syntezy", "80 kart analitycznych • 80 rozdziałów syntezy"),
]

for old, new in replacements:
    assert old in src, f"Brak kotwicy: {old}"
    src = src.replace(old, new)

new_chapters = """        </article>
        <article class="synthesis-chapter" id="rozdzial-77">
          <h3>Rozdział LXXVII. Spory Chordejowskiego z Nowackim, winiarnia Rubinka i napaść Kołodyńskich (październik–listopad 1726, skany #476–#482)</h3>
          <p>Październikowe roki 1726 r. przyniosły wyrok między Antonim Nowackim a Janem Chordejowskim o zabrane mięso, szafel, siekierę i 25 wieprzków (#476–#477), dekret w sprawie Pana Rotmistrza przeciw Józefowi Jardzykowi (#477) oraz spory o tatarkę między Michałem Grządką, Pawłem Tokarczykiem, Marcinem Kępą i Wojciechem Wardęgą przeciw Stanisławowi Pyzikowi (#477–#481).</p>
          <p>W aktach pojawiły się także ważne dokumenty gospodarcze: pozew z sądów komisarskich Zamku Zamojskiego dla Xendra Eliaszowicza przeciw Szmulowi Wigdorowiczowi doręczony przez woźnego Wojciecha Rejka oraz intromisja winiarni sprzedanej przez Moszka Rubinka Szymonowi Eliaszowiczowi i Rochli Pinkwasowej za wiedzą Berka Chayki (#479–#480). Po Szymonie i Judzie 1726 r. obdukcje złożyli Andrzej Pełka, Adam Głowacki i sługa książęcy z Ćmielowa Józef Lwarski przeciw braciom Kołodyńskim o napaść z szablami w domu żydówki Rochli (#481–#482).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-78">
          <h3>Rozdział LXXVIII. Prawo miejskie pod koniec 1726 r. oraz początek roku 1727: spór o kwit na 50 czerwonych złotych (listopad 1726 – styczeń 1727, skany #483–#487)</h3>
          <p>Listopad 1726 r. przyniósł przyjęcia prawa miejskiego przez Błażeja Pędowskiego, Mikołaja Grymka, Pawła Biegaja i Matyjasza Mazurka (#483), rozliczenia ratalne braci Wolaków z Matyjaszem Koszykowiczem (#484) oraz wadia między Kazimierzem Tokarczykiem a Mikołajem Nowaczkiem (#485).</p>
          <p>Nowy rok sądowy 1727 otworzył dekret podleśniczego Jana Janickiego przeciw Annie Hapaliowej o 30 snopów zboża (#485–#486). Szczególne znaczenie ma protestacja z 1727 r. Wigdora Markowicza (starszego lubelskiego i obywatela kraśnickiego) przeciw Józefowi Rabinowi Opolskiemu o podarcie i spalenie w ogniu kwitu na 50 czerwonych złotych z asygnacji wojewody lubelskiego (#486) oraz wyrok ratalny Lachmana Słomowicza przeciw Matyjaszowi Mazurkowi na podstawie zeznań warty (#487).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-79">
          <h3>Rozdział LXXIX. Furman do Wrocławia, taksa odzieży i zbóż oraz chłosta pod pręgierzem (luty–kwiecień 1727, skany #488–#494)</h3>
          <p>Luty 1727 r. udokumentował proces żyda Berka Chayki przeciw furmanowi Frankowi Prędocie o niewykonany przewóz towaru do Wrocławia po 9 zł od cetnara (#488–#490, z dubletem mikrofilmowym fol. 240r na #488–#489). W marcu 1727 r. prezydent Szymon Stankiewicz i Herszko Wargat otaksowali zastawioną u Szapsy Lewkowicza odzież Matyjasza Zagoyskiego na 22 zł 1 gr (#490), a Berek Ratuszny złożył skargę o sprzedaż naczyń wielkosocnych dla prowentu ratusznego (#490–#491).</p>
          <p>Wiosenne sesje przyniosły ponadto wyrok chłosty postronkami pod pręgierzem na rynku na Kazimierzu Kępie za kradzież jęczmienia i słomy u Benedykta Strzałkowskiego (#492), obszerny spór o chałupę Jana Jarzyńskiego i Antoniego Latosiewicza z Matyjaszem Zagoyskim (#493–#494) oraz cenną oficjalną <em>Taksę śródpostnego targu na różne zboża</em> (pszenica ozima 15 zł, żyto 10 zł, jęczmień i tatarka 6 zł 15 gr, owies 3 zł 15 gr, #494).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-80">
          <h3>Rozdział LXXX. Zamiana nieruchomości za Bramą Krakowską, obraza wójta Frankiewicza i fura do Kazimierza (kwiecień–czerwiec 1727, skany #495–#500)</h3>
          <p>Po Wielkanocy 1727 r. wpisano intromisję chałupki za Bramą Krakowską ku kościółkowi Loretańskiemu sprzedanej przez Kazimierza Stachowicza i Jana Grymuzę za 40 zł (#494–#495) oraz inkwizycję wójta kraśnickiego Kaspra Frankiewicza przeciw Janowi Łodzonkowi o publiczną obrazę urzędu wójtowskiego (#495).</p>
          <p>Majowe i czerwcowe akta 1727 r. objęły dylację żydówki Rochli przeciw Tomaszowi Tyrawskiemu o wywiezienie żyda winiarza (#496), wyrok o dwie niwki Boruniowskiej zastawione u Lachmana Słomowicza (#498), zakup pustego placu po Franciszku Sirawskim przez Chaima Herszkowicza za 36 zł (#499), przekazanie rezydencji burmistrzowskiej Adamowi Wilczyńskiemu (16 V 1727, #499), proces Szai Markowicza Koplika z Tomaszem Tyrawskim o najętą furę do Kazimierza (#499–#500) oraz inkwizycję Lewka Szymonowicza i Eliasza Cyrulika o zgubę na gościńcu sandomierskim (#500).</p>
        </article>'''"""

old_ch_anchor = "        </article>'''\n\nanalytics_html"
assert old_ch_anchor in src, "Nie znaleziono kotwicy końca rozdziałów"
src = src.replace(old_ch_anchor, new_chapters + "\n\nanalytics_html", 1)

new_cards = """        </article>
        <article class="analytic-card">
          <h4>Karta 77. Winiarnia Rubinka i napaść Kołodyńskich (skany #476–#482)</h4>
          <p>Wyrok Antoniego Nowackiego z Janem Chordejowskim, pozew z Zamku Zamojskiego, intromisja winiarni Moszka Rubinka (#479) oraz obdukcje po napaści braci Kołodyńskich (#481–#482).</p>
          <div class="meta">Skany: #476–#482 • Październik–Listopad 1726</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 78. Prawo miejskie i spór o 50 czerwonych złotych (skany #483–#487)</h4>
          <p>Wpisy prawa miejskiego z końca 1726 r. (#483), pierwsze akta 1727 r. (#485) oraz protestacja starszego lubelskiego Wigdora Markowicza przeciw Józefowi Rabinowi Opolskiemu o spalony kwit na 50 czerwonych złotych (#486).</p>
          <div class="meta">Skany: #483–#487 • Listopad 1726 – Styczeń 1727</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 79. Furman do Wrocławia, taksa zbóż i chłosta pod pręgierzem (skany #488–#494)</h4>
          <p>Dublet fol. 240r (#488–#489), spór Berka Chayki z furmanem Prędotą o kurs do Wrocławia, taksacja odzieży (22 zł 1 gr), chłosta Kazimierza Kępy pod pręgierzem (#492) i taksa śródpostna zbóż z 1727 r. (#494).</p>
          <div class="meta">Skany: #488–#494 • Luty–Kwiecień 1727</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 80. Obraza wójta Frankiewicza i fura do Kazimierza (skany #495–#500)</h4>
          <p>Chałupka za Bramą Krakowską ku kościółkowi Loretańskiemu (#495), sprawa wójta Kaspra Frankiewicza z Janem Łodzonkiem, plac Chaima Herszkowicza za 36 zł oraz proces Szai Koplika o furę do Kazimierza (#499–#500).</p>
          <div class="meta">Skany: #495–#500 • Kwiecień–Czerwiec 1727</div>
        </article>'''"""

old_card_anchor = "        </article>'''\nmain_data_json"
assert old_card_anchor in src, "Nie znaleziono kotwicy końca kart analitycznych"
src = src.replace(old_card_anchor, new_cards + "\nmain_data_json", 1)

with open("generate_j26_html_part20_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Utworzono generate_j26_html_part20_authentic.py")
