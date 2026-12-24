#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 4 Jednostki 30 (skany #1-#100 z 176) — Generator krasnik_j30_kompendium_calosc.html
w pełnej zgodności z kanonem UI/DOM J40.
"""
import json

with open('/home/ubuntu/workspace/Gen/main_data_j30_part4.json', encoding='utf-8') as f:
    main_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/gen_data_j30_part4.json', encoding='utf-8') as f:
    gen_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/generate_j30_html_part3_authentic.py', encoding='utf-8') as f:
    j30_p3_src = f.read()

with open('/home/ubuntu/workspace/Gen/generate_j30_html_part2_authentic.py', encoding='utf-8') as f:
    j30_p2_src = f.read()

with open('/home/ubuntu/workspace/Gen/generate_j30_html_part1_authentic.py', encoding='utf-8') as f:
    j30_p1_src = f.read()

with open('/home/ubuntu/workspace/Gen/generate_j28_html_part10_authentic.py', encoding='utf-8') as f:
    j28_src = f.read()

ns = {}
exec(
    j28_src[:j28_src.index("monograph_html = '''")]
    .replace("main_data_j28_part10.json", "main_data_j30_part4.json")
    .replace("gen_data_j28_part10.json", "gen_data_j30_part4.json"),
    ns
)
head_part = ns['head_part'].replace(
    "Jednostka 28 – Liber Electionum Miasta Kraśnika (1708–1768)",
    "Jednostka 30 – Dekreta, Manifesta, Wizje i Regestra Miasta Kraśnika (1733–1752)"
)

mono_p1 = j30_p1_src[j30_p1_src.index("monograph_html = '''") + len("monograph_html = '''"):j30_p1_src.index("'''\n\nanalytics_html")]
anal_p1 = j30_p1_src[j30_p1_src.index("analytics_html = '''") + len("analytics_html = '''"):j30_p1_src.index("'''\n\nmain_data_json")]

mono_p2 = j30_p2_src[j30_p2_src.index("monograph_p2 = '''") + len("monograph_p2 = '''"):j30_p2_src.index("'''\n\nanalytics_p2")]
anal_p2 = j30_p2_src[j30_p2_src.index("analytics_p2 = '''") + len("analytics_p2 = '''"):j30_p2_src.index("'''\n\nmonograph_html")]

mono_p3 = j30_p3_src[j30_p3_src.index("monograph_p3 = '''") + len("monograph_p3 = '''"):j30_p3_src.index("'''\n\nanalytics_p3")]
anal_p3 = j30_p3_src[j30_p3_src.index("analytics_p3 = '''") + len("analytics_p3 = '''"):j30_p3_src.index("'''\n\nmonograph_html")]

monograph_p4 = '''
        <article id="rozdzial-13" class="chapter-card">
          <h3>Rozdział XIII. Sympla na Górach i Podlesiu oraz kontrybucje dla wojsk moskiewskich 1733–1736 (#76–#82)</h3>
          <p>Na <code>pag. 35</code> (#76) zamyka się wykaz podatników sympli dla <strong>Przedmieścia Góry i Podlesie</strong> pod wójtostwem <strong>Tomasza Młynarczyka</strong> (<code>23</code> pozycje, suma <code>78 zł 24 gr</code>). Od <code>pag. 35v</code> (#77) rozpoczyna się wieloletni cykl zbiorczych rachunków podatkowych i wojskowych z lat <strong>1733–1736</strong>.</p>
          <p>W Mieście i Około Miasta (#77) szafarze <strong>Mikołaj Grzymek</strong>, <strong>Grzegorz Pilaszkiewicz</strong>, <strong>Matyasz Fruga</strong> i <strong>Matyasz Łaszkowicz</strong> zebrali łącznie <code>1515 zł 17 gr</code> na pogłówne marcowe i wrześniowe, szarwark do Zamościa, dług <strong>Szauła Wigdorowicza</strong> (<code>140 zł 25 gr</code>), chorągwie polskie, puszkarza oraz comiesięczne kontrybucje na prowiant i siano dla wojsk moskiewskich (m.in. dostawy do Kocka). Na <code>pag. 36–38</code> (#78–#82) zestawiono równoległe kontrybucje w zbożu i gotówce z trzech przedmieść (Piasek: <strong>Sebastian Bartoszek</strong>, <strong>Kazimierz Tokarczyk</strong>; Zarzecze: <strong>Paweł Wiatrek</strong>, <strong>Stanisław Decyk</strong>, <strong>Stanisław Kilianek</strong>; Góry i Podlesie: <strong>Tomasz Młynarczyk</strong>, <strong>Józef Zdyb</strong>) oraz rozliczenie zakupu <code>15</code> korcy żyta po <code>5 zł</code> u <strong>Pinkwasa Dawidowicza</strong> (#78).</p>
        </article>
        <article id="rozdzial-14" class="chapter-card">
          <h3>Rozdział XIV. Rachunki wójtów i dziesiętników przedmiejskich z lat 1735–1737 (#83–#89)</h3>
          <p>Na <code>pag. 38v–42</code> (#83–#88) utrwalono szczegółowe rachunki poborców z lat <strong>1735–1737</strong>: <strong>Jana Czeleja</strong> i dziesiętnika <strong>Wojciecha Jasiowicza</strong> na Piasku (#83–#84), <strong>Bartosza Rzadkowskiego</strong>, <strong>Wojciecha Jazdyka</strong> i dziesiętnika <strong>Kazimierza Łyssaka</strong> na Zarzeczu (#85–#86, <code>671 zł 23 gr</code>) oraz <strong>Tomasza Młynarczyka</strong> na Górach i Podlesiu (#87–#88, <code>377 zł 25 gr + 232 zł 27 gr</code>).</p>
          <p>Obok pogłównego, kontrybucji na prowiant i furaż oraz spłat długu <strong>Szauła Wigdorowicza</strong>, rachunki te dokumentują stałe składki na puszkarzy, <em>salarium</em> dla <strong>Pana Jaruchowicza</strong> pisarza Trybunału Zamoyskiego, kamień do młyna (#85, #88) oraz specjalną składkę na gwardycerów na 7 miesięcy zimowych 1737/1738 r. na <code>pag. 42v</code> (#89, łącznie <code>236 zł 5 gr</code> dla całego miasta i przedmieść). Puste strony odwrotne <code>39v</code> i <code>40v</code> nie były mikrofilmowane zgodnie z kartą informacyjną (#3).</p>
        </article>
        <article id="rozdzial-15" class="chapter-card">
          <h3>Rozdział XV. Uchwały podatkowe lat 1738–1741: Miasto, Piasek, Zarzecze oraz Góry i Podlesie (#90–#99)</h3>
          <p>Karty <code>pag. 43–49</code> (#90–#99) rejestrują coroczne uchwały podatkowe po elekcjach z <strong>1738 r.</strong> i <strong>31 XII 1738 r.</strong> dla wszystkich czterech dzielnic Kraśnika: <strong>Miasta i Około Miasta</strong> (<code>609 zł 20 gr</code> w 1738 r., poborcy <strong>Mikołaj Biegay</strong>, <strong>Grzegorz Pilaszkiewicz</strong>, <strong>Wojciech Wilczyński</strong>; <code>1101 zł 22 gr</code> w latach 1739–1741 z udziałem <strong>Stanisława Sidacza</strong> i <strong>Antoniego Petrykowskiego</strong>, #90, #94), <strong>Piasku</strong> (<strong>Matyasz Taraszkiewicz</strong>, <strong>Maciej Łapka</strong>, <strong>Zdyb</strong>, <strong>Mikołaj Nowaczek</strong>, #91, #95, #98), <strong>Zarzecza</strong> (<strong>Bartłomiej Rzadkowski</strong>, <strong>Andrzej Rymarczyk</strong>, #92, #96, #98) oraz <strong>Gór i Podlesia</strong> (<strong>Maciej Wilczek</strong>, <strong>Bartłomiej Zdyb</strong>, <strong>Jakub Troyczak</strong>, #93, #97, #99).</p>
          <p>Wszystkie dzielnice w 1741 r. poniosły także osobną składkę na <em>podwody po sól białą</em> (<code>6 zł</code> w Mieście, <code>20 zł 24 gr</code> na Piasku, <code>18 zł 26 gr</code> na Zarzeczu, <code>19 zł 4 gr</code> na Górach i Podlesiu). Karta informacyjna (#3) odnotowała przy tym niefilmowane puste odwrocia <code>43v, 44v, 45v</code>.</p>
        </article>
        <article id="rozdzial-16" class="chapter-card">
          <h3>Rozdział XVI. Skarbowość miejska w latach 1742–1744 (#100)</h3>
          <p>Ostatni skan Partii 4 (<code>pag. 49v</code>, #100) otwiera <em>Regestr Składek Uchwalonych y Pogłownego w Roku 1742</em> dla Miasta i Około Miasta, prowadzony dalej przez lata <strong>1743–1744</strong>. W kolejnych pozycjach odnotowano m.in. poborców <strong>Antoniego Petrykowskiego</strong>, <strong>Michała Sołoniaka</strong> (za rezydencji <strong>Adama Sołoniaka</strong>), <strong>Jana Fiszera</strong> oraz <strong>Macieja Łaszkowicza</strong>, dokumentując ustabilizowany wymiar pojedynczej sympli miejskiej na <code>23 zł 24 gr</code>, potrójnej na <code>71 zł 12 gr</code> (lub <code>69 zł 27 gr</code>) i poczwórnej na <code>95 zł 6 gr</code> (łącznie <code>1163 zł 20 gr</code> w 14 pozycjach).</p>
        </article>'''

analytics_p4 = '''
        <div class="card">
            <div class="card-header"><span>Karta 13 • Skany #76–#82 (1733–1736)</span><span class="tag">Prowiant Moskwie / Symple</span></div>
            <p><strong>Zakres:</strong> <code>pag. 35–38</code>. Wykaz 23 podatników Gór i Podlesia (<code>78 zł 24 gr</code>), zbiorczy rachunek Miasta 1733–1736 (<code>1515 zł 17 gr</code>), kontrybucje w owsie, życie, krupach i sianie dla wojsk moskiewskich, rozliczenie z P. Dawidowiczem oraz rachunki wójtów przedmiejskich (S. Bartoszek, P. Wiatrek, T. Młynarczyk, J. Zdyb, K. Tokarczyk, S. Decyk, S. Kilianek).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 14 • Skany #83–#89 (1735–1738)</span><span class="tag">Poborcy / Puszkarze / Gwardycerowie</span></div>
            <p><strong>Zakres:</strong> <code>pag. 38v–42v</code> (luki puste <code>39v, 40v</code>). Rachunki J. Czeleja, W. Jasiowicza, B. Rzadkowskiego, W. Jazdyka, K. Łyssaka (<code>671 zł 23 gr</code>) i T. Młynarczyka (<code>377 zł 25 gr + 232 zł 27 gr</code>), spłaty długu Szauła Wigdorowicza, salarium pisarza Trybunału Zamoyskiego Jaruchowicza oraz składka na gwardycerów (<code>236 zł 5 gr</code>).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 15 • Skany #90–#99 (1738–1741)</span><span class="tag">Uchwały podatkowe / Sól biała</span></div>
            <p><strong>Zakres:</strong> <code>pag. 43–49</code> (luki puste <code>43v, 44v, 45v</code>). Kompletny cykl rachunków z lat 1738–1741 dla wszystkich 4 dzielnic Kraśnika (Miasto <code>609 zł 20 gr</code> i <code>1101 zł 22 gr</code>, Piasek <code>482 zł 23 gr</code> i <code>523 zł 12 gr</code>, Zarzecze <code>489 zł 2 gr</code> i <code>606 zł 8 gr</code>, Góry i Podlesie <code>382 zł 25 gr</code> i <code>474 zł 7 gr</code>) oraz składki na podwody po sól białą z 1741 r.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 16 • Skan #100 (1742–1744)</span><span class="tag">Skarbowość 1742–1744</span></div>
            <p><strong>Zakres:</strong> <code>pag. 49v</code>. Regestr składek i pogłównego Miasta i Około Miasta z lat 1742–1744 (<code>1163 zł 20 gr</code> w 14 pozycjach): poborcy A. Petrykowski, M. Sołoniak (za rezydencji A. Sołoniaka), J. Fiszer i M. Łaszkowicz; stały wymiar sympli miejskiej (<code>23 zł 24 gr</code> za 1 symplę).</p>
        </div>'''

monograph_html = mono_p1 + mono_p2 + mono_p3 + monograph_p4
analytics_html = anal_p1 + anal_p2 + anal_p3 + analytics_p4

main_data_json = json.dumps(main_data, ensure_ascii=False)
gen_data_json = json.dumps(gen_data, ensure_ascii=False)
total_mentions = sum(p.get('liczba_wystapien', len(p.get('wystapienia', []))) for p in gen_data)

tmpl_start = j28_src.index('html_template = ("""__HEAD_PART__') + len('html_template = ("""')
tmpl_end = j28_src.index('"""\n    .replace("__HEAD_PART__"')
raw_tmpl = j28_src[tmpl_start:tmpl_end]

raw_tmpl = (
    raw_tmpl
    .replace(
        "AP Lublin • Zespół 35/40/0 • Sygn. 35/40/0/1/28 (dawna sygn. 12 / mikr. 110361) [1708–1768]",
        "AP Lublin • Zespół 35/40/0 • Sygn. 35/40/0/1/30 (dawna sygn. 14 / mikr. 110363) [1733–1752]"
    )
    .replace(
        "Akta Miasta Kraśnika – Liber Electionum Miasta Kraśnika (J28)",
        "Akta Miasta Kraśnika – Dekreta, Manifesta, Wizje i Regestra (J30)"
    )
    .replace(
        "Liber electionum miasta Kraśnika (1708–1768) • Partie 1–10 (100% woluminu • skany 1–237 z 237) • Sygn. 35/40/0/1/28",
        "[Księga ogólna burmistrzowsko-radziecka] / Dekreta, Manifesta, Wizje, Regestra i Symplowe (1733–1752) • Partie 1–4 (skany 1–100 z 176) • Sygn. 35/40/0/1/30"
    )
    .replace(
        "Rozdziały I–XL (Kompletna Monografia)",
        "Rozdziały I–XVI (Partie 1–4)"
    )
    .replace(
        "Karty 1–40 (Pełna Synteza)",
        "Karty 1–16 (Partie 1–4)"
    )
    .replace(
        "Postęp Indeksacji Jednostki 27",
        "Postęp Indeksacji Jednostki 30"
    )
    .replace(
        "Partie 1–10: 237 / 237 skanów (100% woluminu: metryki, oprawa, fol. 1r–119v) • AP Lublin • AP Lublin",
        "Partie 1–4: 100 / 176 skanów (metryki, oprawa, pag. 1–49v) • AP Lublin"
    )
    .replace(
        "krasnik_j28_slownik_genealogiczny.csv",
        "krasnik_j30_slownik_genealogiczny.csv"
    )
    .replace(
        "Jednostki 28",
        "Jednostki 30"
    )
    .replace(
        "jednostka/6990228",
        "jednostka/6990251"
    )
)

html_out = (
    raw_tmpl
    .replace("__HEAD_PART__", head_part)
    .replace("__MAIN_COUNT__", str(len(main_data)))
    .replace("__GEN_COUNT__", str(len(gen_data)))
    .replace("__TOTAL_MENTIONS__", str(total_mentions))
    .replace("__MONOGRAPH_HTML__", monograph_html)
    .replace("__ANALYTICS_HTML__", analytics_html)
    .replace("__MAIN_DATA_JSON__", main_data_json)
    .replace("__GEN_DATA_JSON__", gen_data_json)
)

output_path = '/home/ubuntu/workspace/Gen/krasnik_j30_kompendium_calosc.html'
with open(output_path, 'w', encoding='utf-8') as f:
    f.write(html_out)

print(f"Generated {output_path} successfully ({len(html_out)} bytes).")
