#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tworzy generate_j26_html_part18_authentic.py na bazie Partii 17 (Rozdziały LXIX–LXXII i Karty 69–72)."""

with open("generate_j26_html_part17_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

replacements = [
    ("main_data_j26_part17.json", "main_data_j26_part18.json"),
    ("gen_data_j26_part17.json", "gen_data_j26_part18.json"),
    ("Partie 1–17 (skany 1–425 z 835)", "Partie 1–18 (skany 1–450 z 835)"),
    (
        "Partie 1–17: skany 1–425 z 835 (metryki, okładka, fol. 1r–209v) • AP Lublin",
        "Partie 1–18: skany 1–450 z 835 (metryki, okładka, fol. 1r–221v) • AP Lublin",
    ),
    ("Rozdziały I–LXVIII", "Rozdziały I–LXXII"),
    ("Karty 1–68", "Karty 1–72"),
    ("68 kart analitycznych • 68 rozdziałów syntezy", "72 karty analityczne • 72 rozdziały syntezy"),
]

for old, new in replacements:
    assert old in src, f"Brak kotwicy: {old}"
    src = src.replace(old, new)

new_chapters = """        </article>
        <article class="synthesis-chapter" id="rozdzial-69">
          <h3>Rozdział LXIX. Spory o długi po Piotrowczyku, ochrzczoną Żydówkę i ćwierć Sobocińską (marzec 1726, skany #426–#432)</h3>
          <p>Wiosenne posiedzenia sądowe z marca 1726 r. przyniosły wyrok między Matyjaszem Wileńskim a Janem Grotką (#426), inkwizycję żyda Berka Ramorsnego z udziałem szlachetnego Antoniego Wilgockiego (#426) oraz proces Lachmana Słomowicza przeciw sukcesorom Michała Piotrowczyka o 7 zł (#427). Dziadek szpitalny Szymon Olchowski dochodził należności za nabożeństwo i pogrzeb od wdowy Maryny Piotrowczykowej (#428).</p>
          <p>Szczególnie interesująca jest sprawa Laybusia Ryzykowicza z Matyjaszem Koszykowiczem o oskarżenie o kradzież 24 zł i wzmianka o ochrzczonej żydówce Leybusiowej (#427, #429–#430). Po przekazaniu rezydencji burmistrzowskiej Adamowi Wilczyńskiemu (30 III 1726, #428) rozpatrzono proces Szymona Olchowskiego przeciw Wojciechowi Grządce o pustą ćwierć Sobocińską z zapisu z 1699 r. (#430–#431), dług 50 zł Jana Barankowicza w cechu kuśnierskim (#431–#432) oraz ugodę spadkową braci Stanisława i Andrzeja Zdybów (#432).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-70">
          <h3>Rozdział LXX. Okres wielkanocny 1726: zajścia jarmarczne, ogródki za Bramą Lubelską i spór o procesję (kwiecień–maj 1726, skany #433–#438)</h3>
          <p>Przed i po Wielkanocy 1726 r. sąd rozstrzygnął spór braci Pawła i Kazimierza Tokarczyków (#433), przyjął protestację Matyjasza Janikowskiego przeciw Grzegorzowi Rycierzowi o pobicie na jarmarku (#433–#434), skargi Kazimierza Grządki i Szymona Stankiewicza na Wawrzyńca Jardzyka (#434) oraz protestację Marcinowej Kępiny przeciw Mikołajowej Okoniowej (#435).</p>
          <p>W maju 1726 r. przeprowadzono intromisję Stanisława Kidacza na ogród Kanaskowski oraz Józefa Latosiewicza na ogród za Bramą Lubelską (#435–#436). Po świętym Stanisławie 1726 r. rozpoczęto inkwizycję Jana Malborskiego dotyczącą zajścia w nocy Wielkiego Czwartku (#436–#438, z dubletem mikrofilmowym fol. 215v na #437–#438) oraz zasądzono ratalną spłatę 50 zł w sprawie Jana Chudzika przeciw Matyjaszowi Kidaczowi (#437–#438).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-71">
          <h3>Rozdział LXXI. Spór o ogródek Więckowski, obdukcje z Wyżnicy i nadanie placu Samsonowi Dawidowiczowi (maj 1726, skany #439–#444)</h3>
          <p>Majowe roki 1726 r. przyniosły wyrok cechmistrzów szewskich Mikołaja Okonia i Marcina Kołyskiego przeciw Grzegorzowi Pilaszkiewiczowi (#439) oraz serię obdukcji i sporów majątkowych: Adama Płownika przeciw Andrzejowi Pionkowi (#440, #444), ciężkiego pobicia Wojciecha i Jędrzeja Chomulów z Wyżnicy (#441) i sporu o jałowicę Jędrzeja Młynarczyka z Adamem Głowackim (#441–#442).</p>
          <p>Główną osią procesową była sprawa pisarza Jana Chordejowskiego przeciw Marcinowi Kozie o ogródek Więckowski (sukcesor Ignacy Więckowski, ojczym Stanisław Grymuza), w której najpierw zawarto komplanację, a następnie wydano obszerny wyrok z apelacją do Trybunału Najwyższego (#440, #442–#443). Przed Zielonymi Świątkami urząd z polecenia komisarzy ordynata wymierzył również pusty plac żydowi Samsonowi Dawidowiczowi za 21 zł (#443).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-72">
          <h3>Rozdział LXXII. Kontrakt mieszkaniowy Nowackiego, inwentarz skradzionego srebra i czary przed żniwami (czerwiec–lipiec 1726, skany #445–#450)</h3>
          <p>Czerwiec 1726 r. zdominowały spory Antoniego Nowackiego z Marcinem Kozą o czynsz i podatki z kontraktu najmu (#445–#448), pobicia i zwady w gospodzie Jana Dawidowicza z udziałem Stanisława Relianka i Matyjasza Korczaka (#446) oraz wyrok między Stanisławem Biegajem a Jakubem Trojczakiem o szynę żelaza (#447).</p>
          <p>Wyjątkowym dokumentem jest szczegółowy inwentarz rzeczy odebranych złodziejowi przed św. Trójcą 1726 r.: 294 zł gotówki, kontusz, żupan atłasowy, sztuki płótna, 2 chorągwie kościelne (IHS i S.M.N.P.) oraz srebrne łyżki (#448). Końcowe skany partii dokumentują oskarżenie o czary i zabranie mleka między Pawłem Tokarczykiem a Mikołajem Nowaczkiem (#449), sprzedaż chałupki przez Antoniego Wilgockiego Stachowiczom za 46 zł (#449) oraz sprzedaż gruntu Maryasza Kidacza Błażejowi Jasińskiemu i Katarzynie Jardzykowej za 100 zł (#450).</p>
        </article>'''"""

old_ch_anchor = "        </article>'''\n\nanalytics_html"
assert old_ch_anchor in src, "Nie znaleziono kotwicy końca rozdziałów"
src = src.replace(old_ch_anchor, new_chapters + "\n\nanalytics_html", 1)

new_cards = """        </article>
        <article class="analytic-card">
          <h4>Karta 69. Dziadek szpitalny Olchowski i cech kuśnierski (skany #426–#432)</h4>
          <p>Sprawa o 70 zł za nabożeństwo i pogrzeb po Michale Piotrowczyku, wzmianka o ochrzczonej żydówce Leybusiowej, dług 50 zł Jana Barankowicza w cechu kuśnierskim oraz ugoda braci Zdybów.</p>
          <div class="meta">Skany: #426–#432 • Marzec 1726</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 70. Wielki Czwartek, ogródki i dublet fol. 215v (skany #433–#438)</h4>
          <p>Zajścia jarmarczne, intromisja na ogród Kanaskowski i za Bramą Lubelską, inkwizycja Jana Malborskiego o noc Wielkiego Czwartku oraz dublet mikrofilmowy karty 215v (#437–#438).</p>
          <div class="meta">Skany: #433–#438 • Kwiecień–Maj 1726</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 71. Ogródek Więckowski i plac dla Samsona Dawidowicza (skany #439–#444)</h4>
          <p>Proces Jana Chordejowskiego z Marcinem Kozą o ogródek Więckowski (apelacja do Trybunału), obdukcja Chomulów z Wyżnicy oraz nadanie placu Samsonowi Dawidowiczowi przez komisarzy ordynata.</p>
          <div class="meta">Skany: #439–#444 • Maj 1726</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 72. Inwentarz 294 zł i chorągwi kościelnych oraz proces o czary (skany #445–#450)</h4>
          <p>Kontrakt najmu Nowackiego z Kozą, szczegółowy spis rzeczy odebranych złodziejowi (294 zł, kontusz, chorągwie IHS), oskarżenie o czary i mleko (#449) oraz sprzedaż gruntu za 100 zł (#450).</p>
          <div class="meta">Skany: #445–#450 • Czerwiec–Lipiec 1726</div>
        </article>'''"""

old_card_anchor = "        </article>'''\nmain_data_json"
assert old_card_anchor in src, "Nie znaleziono kotwicy końca kart analitycznych"
src = src.replace(old_card_anchor, new_cards + "\nmain_data_json", 1)

with open("generate_j26_html_part18_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Utworzono generate_j26_html_part18_authentic.py")
