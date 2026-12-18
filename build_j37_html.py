#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generator pliku krasnik_j37_kompendium_calosc.html na kanonicznym wzorcu J40/J36.
"""
import json
import re

with open("/home/ubuntu/workspace/Gen/krasnik_j36_kompendium_calosc.html", "r", encoding="utf-8") as f:
    tpl = f.read()

with open("/home/ubuntu/workspace/Gen/main_data_j37_part1_20.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

with open("/home/ubuntu/workspace/Gen/gen_data_j37_part1_20.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

total_mentions = sum(p["liczba_wystapien"] for p in gen_data)

# 1. Tytuł i nagłówek
tpl = re.sub(
    r"<title>.*?</title>",
    "<title>Jednostka 37 – Acta consularia (1757–1760) | Cyfrowe Kompendium Źródłowe</title>",
    tpl,
    count=1,
    flags=re.S,
)

tpl = re.sub(
    r'AP Lublin • Zespół 35/40/0 • Sygn\. 35/40/0/1/36[^\n<]*',
    'AP Lublin • Zespół 35/40/0 • Sygn. 35/40/0/1/37 (tom nr 21 / mikr. 110370) [1757–1760]',
    tpl,
    count=1,
)

tpl = re.sub(
    r'<h1>.*?</h1>',
    '<h1>Akta Miasta Kraśnika – Acta consularia (J37)</h1>',
    tpl,
    count=1,
    flags=re.S,
)

tpl = re.sub(
    r'<div class="subtitle">.*?</div>',
    '<div class="subtitle">Księga radziecka: Dekreta, Manifesta, Wizje, Rezygnacje, Aresta (1757–1760) • Partie 1–20/20 (100% woluminu: 482/482 skanów) • Sygn. 35/40/0/1/37</div>',
    tpl,
    count=1,
    flags=re.S,
)

tpl = tpl.replace("Rozdziały I–XXXI (Kompletna Monografia)", "Rozdziały I–VII (Kompletna Monografia J37)")

# 2. Podmiana KPI w main-tab i genealogy-tab
tpl = tpl.replace("Postęp Indeksacji Jednostki 27", "Postęp Indeksacji Jednostki 37")
tpl = tpl.replace(
    "Partie 1–15: 375 / 375 skanów (100% woluminu: metryki, okładka, pag. 1, fol. 1v–184, luźne karty) • AP Lublin",
    "Partie 1–20/20: 482 / 482 skanów (100% woluminu: metryki, okładka, k. 1, fol. 2r–237v) • AP Lublin",
)
tpl = tpl.replace("__MAIN_COUNT__", str(len(main_data)))
tpl = tpl.replace("__GEN_COUNT__", str(len(gen_data)))
tpl = re.sub(
    r'(<div class="stat-value" id="genMentionsCount">)\d+(</div>)',
    rf"\g<1>{total_mentions}\g<2>",
    tpl,
)

# 3. Filtry lat w mainCenturyFilter
old_century = re.search(r'<select id="mainCenturyFilter".*?</select>', tpl, flags=re.S).group(0)
new_century = """<select id="mainCenturyFilter" onchange="filterMainData()">
            <option value="">Wszystkie lata / okresy</option>
            <option value="1757">Rok 1757</option>
            <option value="1758">Rok 1758</option>
            <option value="1759">Rok 1759</option>
            <option value="1760">Rok 1760</option>
            <option value="1827">Klauzula 1827</option>
            <option value="1959">Metryki 1959</option>
          </select>"""
tpl = tpl.replace(old_century, new_century, 1)

# 4. Sekcja monograph-tab (Kompletna Monografia J37: skany #1–#482)
new_monograph = """<section id="monograph-tab" class="tab-content">
      <div class="monograph-content">
        <article id="rozdzial-1" class="chapter-card">
          <h3>Rozdział I. Kodykologia i proweniencja tomu nr 21 (sygn. 35/40/0/1/37)</h3>
          <p>Wolumin nr 21 (sygn. <code>35/40/0/1/37</code>, SwA: <em>Acta consularia</em>, lata <code>1757–1760</code>) obejmuje <strong>482 skany cyfrowe</strong> (100% zachowanego rękopisu, mikrofilm nr <code>110370</code> z XI–XII <code>1959 r.</code>, wymiary <code>31,5 × 19,5 cm</code>, wykaz pustych stron <code>1v, 237v</code>, #1–#3, #482). Na okładce widnieje pierwotny tytuł: <em>Dekreta Manifesta Wizye Rezygnacye Aresta etc. etc. Od Roku 1757 do 1760</em> (#4).</p>
          <p>Łacińska karta tytułowa (<code>fol. 1r</code>, #5) została założona w <code>1757 r.</code> przez pisarza i rajcę kraśnickiego <strong>Stanisława Bryszkiewicza</strong> (<em>Notarium et Consulem Crasnicensem</em>). Na końcu księgi (#481, <code>fol. 237v</code>) znajduje się klauzula rewizyjna Sądu Pokoju Powiatu Kraśnickiego z <code>14 VII 1827 r.</code> (nr 3076, podpis sędziego <strong>Feliksa Dolińskiego</strong> i odcisk pieczęci), potwierdzająca oprawienie księgi w półskórek (karty 1–235). Na skanach #477–#480 zachowały się ponadto wszyte karty z lat <code>1757</code> i <code>1759</code> (wizja winiarni Berusia Szymonowicza z 9 IX 1757 r., ważenie kotłów blinowskich z 25 VI 1757 r. oraz rewizja Wygania Miejskiego z 1759 r.).</p>
        </article>
        <article id="rozdzial-2" class="chapter-card">
          <h3>Rozdział II. Ustrój miasta i elity władzy (1757–1760)</h3>
          <p>Księga dokumentuje praktykę sądu łączonego wójtowsko-ławniczo-radzieckiego (<em>Officium Advocatiale, Scabinale et Consulare Juratum Crasnicense</em> / <em>Officium Compositum</em>). W latach <code>1757–1760</code> na czele władz miejskich stali kolejno wójtowie i pisarze: <strong>Michał Ignacy Krzywicki</strong> (wójt i pisarz), <strong>Stanisław Bryszkiewicz</strong> (burmistrz, rajca i pisarz), burmistrzowie i prezydenci: <strong>Łukasz Trzeszkowski / Knieszowski</strong> (33 wzmianki), <strong>Grzegorz Pilaszkiewicz</strong> (35 wzmianek), <strong>Szymon Frankiewicz</strong>, <strong>Antoni Tokarz</strong>, <strong>Mikołaj Biegaj</strong>, oraz ławnicy i urzędnicy: <strong>Szymon Pniewowski / Knieszowski</strong> (68 wzmianek), <strong>Jan Szubertowski</strong> (41 wzmianek), <strong>Franciszek Barankiewicz</strong> (36 wzmianek), <strong>Antoni Pilaszkiewicz</strong> (36 wzmianek), <strong>Antoni Suliczyński / Sulik</strong> (32 wzmianki), <strong>Adam Radła / Radło</strong> (30 wzmianek) i exaktor miejski <strong>Andrzej Rzatkowski</strong> (33 wzmianki).</p>
          <p>Ważnym świadectwem ustrojowym jest ceremonia zdania prezydencji miejskiej z <code>12 VIII 1760 r.</code> (#354–#355), kiedy <strong>Łukasz Knieszowski</strong> przekazał urząd <strong>Grzegorzowi Pilaszkiewiczowi</strong> w obecności całego magistratu, exaktora, dziesiętnika <strong>Tomasza Młynarczyka</strong> i pospólstwa.</p>
        </article>
        <article id="rozdzial-3" class="chapter-card">
          <h3>Rozdział III. Gospodarka, rzemiosło, cechy i obrót nieruchomościami</h3>
          <p>Dominującym nurtem gospodarczym w J37 są intromisje, rezygnacje i komplanacje dotyczące placów miejskich, chałup, sadów, półłanków i kwater na przedmieściach (<em>Zarzyce, Piaski, Podlesie, Góry, Wyganie Miejskie, Rokicina, Stawisko, Łysakowskie, Madeyczykowskie, Janiczkowskie</em>). Zwracają uwagę dokładne taksy majątkowe (m.in. dom za <code>200 złt</code> przy wale od Zarzyca, #359; ćwierć Madeyczykowska za <code>110 złt</code>, #414; kwatera na Zarzycach za <code>60 złt</code>, #459; chałupka po rodzicach za <code>40 złt</code>, #454; ważenie kotłów miedzianych gorzałczanego i piwnego z folwarku blinowskiego, #479).</p>
          <p>Szczególnie cenne są liczne manifestacje cechowe z <code>1760 r.</code> (cech szewski pod przewodnictwem cechmistrzów <strong>Kazimierza Młynarskiego</strong>, 45 wzmianek, i <strong>Jana Przesławskiego</strong>; cech mularski reprezentowany przez <strong>Józefa Kaliszyńskiego</strong>), ukazujące spory o jurysdykcję cechową między mistrzami (<strong>Szymon Nowacki</strong>, <strong>Stanisław Pilaszkiewicz</strong>, <strong>Antoni Sulik</strong>) a burmistrzem <strong>Łukaszem Knieszowskim</strong> oraz odwołania do konfirmacji <strong>Ordynata Zamoyskiego</strong> (#431).</p>
        </article>
        <article id="rozdzial-4" class="chapter-card">
          <h3>Rozdział IV. Sądownictwo, obdukcje, dyscyplina i relacje chrześcijańsko-żydowskie</h3>
          <p>Księga zawiera dziesiątki szczegółowych obdukcji ran, wizji szkód polowych i dekretów karnych (kary grzywien „sądowi per medium”, dobrowolnego więzienia „za kładką”, wadium od <code>14</code> do <code>56 grzywien</code>, deprekacje honorowe, a w drastycznych recydywach chłosta — m.in. zamiana kary gardła na <code>50 grzywien cielesnych</code> dla <strong>Józefa Kozy</strong> za czwarte pobicie macochy, #439–#440, oraz uroczysta abjuracja pijaństwa <strong>Heleny/Elżbiety Morelowej</strong> pod karą <code>200 rózg</code> na rynku, #417).</p>
          <p>Społeczność starozakonna Kraśnika (m.in. <strong>Aaron Abrahamowicz</strong>, <strong>Beruś Abrahamowicz</strong>, <strong>Beruś Szymonowicz</strong>, <strong>Chaim Moszkowicz</strong>, <strong>Nauch Lejzurowicz</strong>, <strong>Lewek Szymonowicz</strong>, <strong>Icek Eliaszowicz</strong>, <strong>Icek Lejbusiewicz</strong>, <strong>Lewek Judkowicz</strong>, <strong>Gresława Boruchowa</strong>) aktywnie korzysta z miejskiego sądownictwa w sprawach majątkowych, kontraktowych (siano, bydło, krawiectwo), posagowych (<code>400 złt</code> posagu Marianny Ickówny, #462) oraz o zniesławienie kupieckie (sprawa statków w Gdańsku, #374).</p>
        </article>
        <article id="rozdzial-5" class="chapter-card">
          <h3>Rozdział V. Tablica chronologiczna woluminu (1757–1760, 1827, 1959)</h3>
          <p><strong>1757 r.</strong> (87 skanów): sesje od <code>8 VI</code> do <code>IX 1757 r.</code> (#6–#92) oraz wszyte karty z <code>25 VI</code> i <code>9 IX 1757 r.</code> (#477, #479). • <strong>1758 r.</strong> (21 skanów): wpisy i oblaty z <code>1758 r.</code> • <strong>1759 r.</strong> (72 skany): sesje sądowe i rewizja Wygania Miejskiego (#480). • <strong>1760 r.</strong> (300 skanów): główny trzon księgi od wiosny do późnej jesieni/grudnia <code>1760 r.</code> (#181–#478). • <strong>1827 r.</strong> (1 skan): klauzula rewizyjna Sądu Pokoju (#481). • <strong>1959 r.</strong> (4 skany): metryki mikrofilmowe WAP Lublin (#1–#3, #482).</p>
        </article>
      </div>
    </section>"""

tpl = re.sub(
    r'<section id="monograph-tab" class="tab-content">.*?</section>',
    new_monograph,
    tpl,
    count=1,
    flags=re.S,
)

# 5. Sekcja analytics-tab (Kluczowe Odkrycia i Przełomy J37: 100% woluminu)
new_analytics = """<section id="analytics-tab" class="tab-content">
      <div class="analytics-content">
        <div class="card">
          <div class="card-header"><span>Przełom 1 • Skany #1–#482 (100% woluminu)</span><span class="tag">Baza demograficzna i kodykologia</span></div>
          <p><strong>Pełna indeksacja 482 skanów (1757–1760):</strong> wyodrębniono <strong>606 unikalnych profili genealogicznych</strong> (<code>2394 wzmianki</code>, <code>0 duplikatów</code>) zsynchronizowanych ze słownikiem CSV oraz wariantami onomastycznymi. Wykryto i oznaczono dublety mikrofilmu (m.in. skan #400 = #399) oraz wszyte na końcu księgi karty z lat <code>1757</code> i <code>1759</code> (#477–#480).</p>
        </div>
        <div class="card">
          <div class="card-header"><span>Przełom 2 • Ustrój, elity i spory cechowe</span><span class="tag">Samorząd miejski i cech szewski</span></div>
          <p>Księga ujawnia strukturę urzędu łączonego (<em>Officium Compositum</em>), procedurę przekazania prezydencji miejskiej z <code>12 VIII 1760 r.</code> (#354–#355), zawieszenie ławnika <strong>Szymona Knieszowskiego</strong> w prawach głosu czynnego i biernego (<em>carebit voce activa et passiva</em>) za pobicie strony w sądzie (#371), a także ostry spór o autonomię sądownictwa cechowego między cechmistrzami szewskimi (<strong>Kazimierz Młynarski</strong>, <strong>Jan Przesławski</strong>) a burmistrzem <strong>Łukaszem Knieszowskim</strong> (#430–#434, #441–#443).</p>
        </div>
        <div class="card">
          <div class="card-header"><span>Przełom 3 • Mikrohistoria społeczna i relacje z okolicznymi wsiami</span><span class="tag">Prawo karne, handel i przedmieścia</span></div>
          <p>Akta dokumentują rzadkie przypadki kryminalne i obyczajowe (zamiana kary śmierci na <code>50 grzywien cielesnych</code> dla <strong>Józefa Kozy</strong>, #439–#440; przysięga trzeźwości <strong>Heleny/Elżbiety Morelowej</strong> pod karą <code>200 rózg</code>, #417), dalekosiężne powiązania handlowe kupców żydowskich Kraśnika aż po Gdańsk (#374) oraz intensywne kontakty sądowe miasta z poddanymi okolicznych wsi: <em>Stróży, Wilkołaza, Polichny, Sulowa, Grabówki, Opola Wielkiego i Blinowa</em>.</p>
        </div>
      </div>
    </section>"""

tpl = re.sub(
    r'<section id="analytics-tab" class="tab-content">.*?</section>',
    new_analytics,
    tpl,
    count=1,
    flags=re.S,
)

# 6. Wstrzyknięcie mainData i genData
main_json_str = json.dumps(main_data, ensure_ascii=False)
gen_json_str = json.dumps(gen_data, ensure_ascii=False)

tpl = re.sub(
    r"const mainData = \[.*?\];",
    lambda _: f"const mainData = {main_json_str};",
    tpl,
    count=1,
    flags=re.S,
)
tpl = re.sub(
    r"const genData = \[.*?\];",
    lambda _: f"const genData = {gen_json_str};",
    tpl,
    count=1,
    flags=re.S,
)

# 7. Linki SwA w tekście JS (gdyby gdzieś był stary ID J36)
tpl = tpl.replace("6990314", "6990317")
tpl = tpl.replace("35/40/0/1/36", "35/40/0/1/37")

out_html = "/home/ubuntu/workspace/Gen/krasnik_j37_kompendium_calosc.html"
with open(out_html, "w", encoding="utf-8") as f:
    f.write(tpl)

print(f"Wygenerowano {out_html} ({len(tpl)} znaków, {len(main_data)} skanów, {len(gen_data)} profili)")
