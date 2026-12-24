#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 1 Jednostki 31 (skany #1-#25 z 497) — Generator krasnik_j31_kompendium_calosc.html
Generuje pełne kompendium J31 zgodne ze standardem J40 (25 skanów, 77 profili genealogicznych, 0 duplikatów).
"""
import json

with open('/home/ubuntu/workspace/Gen/main_data_j31_part1.json', encoding='utf-8') as f:
    main_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/gen_data_j31_part1.json', encoding='utf-8') as f:
    gen_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/generate_j28_html_part10_authentic.py', encoding='utf-8') as f:
    j28_src = f.read()

ns = {}
exec(
    j28_src[:j28_src.index("monograph_html = '''")]
    .replace("main_data_j28_part10.json", "main_data_j31_part1.json")
    .replace("gen_data_j28_part10.json", "gen_data_j31_part1.json"),
    ns
)
head_part = ns['head_part'].replace(
    "Jednostka 28 – Liber Electionum Miasta Kraśnika (1708–1768)",
    "Jednostka 31 – Księga dekretów urzędu wójtowskiego i ławniczego Miasta Kraśnika (1738–1745)"
)

monograph_html = '''
        <article id="rozdzial-1" class="chapter-card">
          <h3>Rozdział I. Kodykologia księgi nr 15 oraz początek protokołów z 1738 r. (#1–#8)</h3>
          <p>Jednostka archiwalna <strong>35/40/0/1/31</strong> (nr tomu <code>15</code>, mikrofilm <code>110364</code> z <code>21–22 X 1959 r.</code>) to czystopisowa <em>Księga dekretów urzędu woytowskiego y ławniczych przysiężnych kraśnickich</em> z lat <strong>1738–1745</strong> (<code>pag. 1–243</code>, wymiary <code>32,5 × 19,5 cm</code>). Pierwsze skany (#1–#4) zawierają metryki AP Lublin i oryginalną okładkę z etykietą tytułową (<em>Dekreta, Manifesta, Wizye, Intromissye, Rezygnacye do Bractwa Różańca Świętego</em>).</p>
          <p>Na <code>pag. 1–2</code> (#5–#8, z dubletem mikrofilmowym karty pag. 1 na skanie #6) otwarto księgę <strong>8 stycznia 1738 r.</strong>: sprawa pracowitego <strong>Wojciecha Matyasika</strong> ze Skorczyc przeciw <strong>Tomaszowi Rępce</strong> o wzięcie worka z sań na jarmarku (#5), proces burmistrza <strong>Szymona Marszałka</strong> przeciw <strong>Wojciechowi Wilczyńskiemu</strong> i jego żonie o zniesławienie kradzieżą kury (#7–#8) oraz wizja <code>12 snopów</code> żyta znalezionego w stodole <strong>Mikołaja Biegaja</strong> ze stodoły <strong>Sebastyana Kozaczka</strong> (#8).</p>
        </article>
        <article id="rozdzial-2" class="chapter-card">
          <h3>Rozdział II. Kontrakt ciesielski, podpalenie u Eliasza Moskowicza i intromisje wiosenne (#9–#12)</h3>
          <p>Karty <code>pag. 2v–4</code> (#9–#12) ukazują różnorodność spraw sądu wójtowskiego wiosną <strong>1738 r.</strong>: spór <strong>Markusa Josekowicza</strong> z cieślą <strong>Kacprem Żyworowskim</strong> o wykończenie izby, komory i ganku (#9), rozliczenie długu zbożowego <strong>Macieja Frugi</strong> (<code>45 zł</code>) wobec <strong>Gierszona Lautowicza</strong> i <strong>Ickowej Ofcykowiczowej</strong> (#9–#10) oraz dramatyczną wizję nocnego podpalenia owsa u <strong>Eliasza Moskowicza</strong>, ugaszonego dzięki przytomności nocujących szlachciców <strong>Józefa Suchodolskiego</strong> i <strong>Alexandra Wronowskiego</strong> (#10).</p>
          <p>Uzupełnieniem są taksa konia <strong>Leybusia Łyżkowicza</strong> w obecności administratora klucza kraśnickiego <strong>Macieja Kamińskiego</strong> (#11) oraz dwie intromisje z kwietnia 1738 r.: <strong>Tomasza Błasikowicza</strong> na połowę niwki <strong>Kazimierza Pilaszkiewicza</strong> (<code>46 zł 12 gr</code>, #11) i <strong>Piotra Potokowicza</strong> na staje w niwce <em>Grymozińskiej</em> od <strong>Michała Grymuzy</strong> (<code>24 zł</code>, #12).</p>
        </article>
        <article id="rozdzial-3" class="chapter-card">
          <h3>Rozdział III. Bójki, sprawy familijne oraz dyspozycja majątku zbiegłego Stanisława Myśliwca (#13–#19)</h3>
          <p>Na <code>pag. 4v–7v</code> (#13–#19) wpisano obszerną dokumentację karną i upadłościową z kwietnia–maja <strong>1738 r.</strong>: obdukcję, zeznania świadków i surowy wyrok w sprawie bójki <strong>Macieja Łapki</strong> ze <strong>Stanisławem Kiliankiem</strong> i jego synem (#13–#15) oraz dekret rodzinny braci <strong>Adama i Wawrzyńca Sołoniaków</strong> z bratem <strong>Michałem Sołoniakiem</strong> o utrzymanie matki i <code>40 zł</code> (#15–#16).</p>
          <p>Unikalną wartość źródłową ma kopia listu komisarza generalnego Ordynacji Zamojskiej <strong>Franciszka Dzierżanowskiego</strong> z <code>25 kwietnia 1738 r.</code> (#16–#17) oraz szczegółowa dyspozycja administratora <strong>Macieja Kamińskiego</strong> dzieląca majątek zbiegłego z Kraśnika <strong>Stanisława Myśliwca</strong> (chałupa, ogród i niwka otaksowane na <code>260 zł</code>) między wierzycieli: <strong>Semochę Żydówkę</strong>, <strong>Nawtola Leyzorowicza</strong>, <strong>Ofzyję Moskowicza</strong>, <strong>Symona Mazurowicza</strong>, <strong>Żyda spod Zamościa</strong> oraz <strong>Stanisława Wolaka</strong> (#17–#19).</p>
        </article>
        <article id="rozdzial-4" class="chapter-card">
          <h3>Rozdział IV. Oblaty z lat 1720–1736, obdukcje wojskowe i wygon na Podlesiu (#20–#25)</h3>
          <p>Karty <code>pag. 8–10v</code> (#20–#25) otwierają oblaty dawnych zapisów majątkowych rodu <strong>Czostkowiczów</strong>: ugody z <strong>Pinkwasem Dawidowiczem</strong> z <code>20 maja 1720 r.</code> na <code>100 zł</code> po <strong>Jakubie Letopie</strong> (#20), kwitacji z <code>10 kwietnia 1726 r.</code> za wójta <strong>Kaspra Frankiewicza</strong> (#21) oraz karty zastawnej <strong>Kazimierza i Magdaleny Pilaszkiewiczów</strong> z <code>2 marca 1736 r.</code> na <code>26 zł</code> (#21–#22).</p>
          <p>W dalszej części zapisano wyrok w sprawie pobicia dzieci wdowy <strong>Szymonowej Tokarczykowej</strong> przez <strong>Jana Ragaskę</strong> (#22–#23), obdukcję pocztowego chorągwi <strong>Leona Krzeczowskiego</strong> — <strong>Jana Godłowskiego</strong> — pobitego przez braci <strong>Rępków</strong> (#23), manifestację <strong>Michała Grymuzy</strong> przeciw <strong>Piotrowi Potokowiczowi</strong> (#24), obdukcję <strong>Szapsy Lewkowicza</strong> pobitego przez <strong>Stanisława Mendałę</strong> oraz uchwałę Urzędu Obojnego o czasowym zasiewie prosa na wygonie przez przedmieszczan z <strong>Podlesia</strong> (#25).</p>
        </article>'''

analytics_html = '''
        <div class="card">
            <div class="card-header"><span>Karta 1 • Skany #1–#8 (1738, 1959)</span><span class="tag">Kodykologia / Otwarcie 1738</span></div>
            <p><strong>Zakres:</strong> metryki AP Lublin, okładka księgi nr <code>15</code>, <code>pag. 1–2</code> (z dubletem #6). Sprawa kradzieży na jarmarku (W. Matyasik vs T. Rępka), proces burmistrza <strong>Szymona Marszałka</strong> przeciw W. Wilczyńskiemu i wizja <code>12 snopów</code> żyta.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 2 • Skany #9–#12 (1738)</span><span class="tag">Pożar / Ciesielstwo / Intromisje</span></div>
            <p><strong>Zakres:</strong> <code>pag. 2v–4</code>. Kontrakt ciesielski M. Josekowicza z K. Żyworowskim, dług <code>45 zł</code> M. Frugi, wizja podłożenia ognia u <strong>Eliasza Moskowicza</strong> oraz dwie intromisje na gruntach miejskich (<code>46 zł 12 gr</code> i <code>24 zł</code>).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 3 • Skany #13–#19 (1738)</span><span class="tag">Ordynacja / Upadłość Myśliwca</span></div>
            <p><strong>Zakres:</strong> <code>pag. 4v–7v</code>. Bójka M. Łapki ze S. Kiliankiem, dekret Sołoniaków (<code>40 zł</code>), list komisarza Ordynacji Zamojskiej <strong>Franciszka Dzierżanowskiego</strong> oraz pełna dyspozycja majątku zbiegłego <strong>Stanisława Myśliwca</strong> (<code>260 zł</code>).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 4 • Skany #20–#25 (1720–1738)</span><span class="tag">Oblaty / Wojsko / Podlesie</span></div>
            <p><strong>Zakres:</strong> <code>pag. 8–10v</code>. Oblaty Czostkowiczów z lat <code>1720, 1726, 1736</code> (<code>100 zł</code> i <code>26 zł</code>), obdukcja pocztowego <strong>Jana Godłowskiego</strong>, spór o staje pola w niwce Grymozińskiej (<code>18 zł</code>) oraz pozwolenie na zasiew prosa na wygonie Podlesia.</p>
        </div>'''

main_data_json = json.dumps(main_data, ensure_ascii=False)
gen_data_json = json.dumps(gen_data, ensure_ascii=False)
total_mentions = sum(p.get('liczba_wystapien', len(p.get('wystapienia', []))) for p in gen_data)

tmpl_start = j28_src.index('html_template = ("""__HEAD_PART__') + len('html_template = ("""')
tmpl_end = j28_src.index('"""\n    .replace("__HEAD_PART__"')
raw_tmpl = j28_src[tmpl_start:tmpl_end]

raw_tmpl = (
    raw_tmpl
    .replace(
        "Kompendium Źródłowe Miasta Kraśnika (1742–1743) • Sygn. 35/40/0/1/28z",
        "Kompendium Źródłowe Miasta Kraśnika (1738–1745) • Sygn. 35/40/0/1/31"
    )
    .replace(
        "Archiwum Państwowe w Lublinie • Zespół 35/40/0/1/28z (Akta miasta Kraśnika)",
        "Archiwum Państwowe w Lublinie • Zespół 35/40/0/1/31 (Akta miasta Kraśnika)"
    )
    .replace(
        "Księga wójtowsko-radziecka spraw sądowych (1742–1743) • Partie 1–10 (komplet: skany 1–248 z 248) • Sygn. 35/40/0/1/28z",
        "Księga dekretów urzędu wójtowskiego i ławniczego (1738–1745) • Partia 1 (skany 1–25 z 497) • Sygn. 35/40/0/1/31"
    )
    .replace(
        "Rozdziały I–XL (Kompletna Monografia)",
        "Rozdziały I–IV (Partia 1)"
    )
    .replace(
        "<span>👥</span> Baza Genealogiczna &amp; Słownik Nazwisk",
        "<span>👥</span> Baza Genealogiczna & Słownik Nazwisk"
    )
    .replace(
        "Wersja kompletna (248 / 248 skanów, Partie 1–10)",
        "Partia 1 (25 / 497 skanów)"
    )
    .replace(
        "Archiwum Państwowe w Lublinie • Sygn. 35/40/0/1/28z • Akta miasta Kraśnika (1742–1743)",
        "Archiwum Państwowe w Lublinie • Sygn. 35/40/0/1/31 • Akta miasta Kraśnika (1738–1745)"
    )
    .replace(
        "Komplet: 248 / 248 skanów (1742–1743) • AP Lublin",
        "Partia 1: 25 / 497 skanów (metryki, okładka, pag. 1–10v) • AP Lublin"
    )
    .replace(
        "Baza nazwisk (J28z):",
        "Baza nazwisk (J31):"
    )
    .replace(
        "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990228",
        "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990269"
    )
    .replace(
        "krasnik_j28_kompendium_calosc.html",
        "krasnik_j31_kompendium_calosc.html"
    )
    .replace(
        "krasnik_j28_slownik_genealogiczny.csv",
        "krasnik_j31_slownik_genealogiczny.csv"
    )
)

html_out = (
    raw_tmpl
    .replace("__HEAD_PART__", head_part)
    .replace("__MONOGRAPH_HTML__", monograph_html)
    .replace("__ANALYTICS_HTML__", analytics_html)
    .replace("__MAIN_LEN__", str(len(main_data)))
    .replace("__GEN_LEN__", str(len(gen_data)))
    .replace("__TOTAL_MENTIONS__", str(total_mentions))
    .replace("__MAIN_DATA_JSON__", main_data_json)
    .replace("__GEN_DATA_JSON__", gen_data_json)
)

with open('/home/ubuntu/workspace/Gen/krasnik_j31_kompendium_calosc.html', 'w', encoding='utf-8') as f:
    f.write(html_out)

print(f"Wygenerowano krasnik_j31_kompendium_calosc.html (Partia 1: {len(main_data)} skanów, {len(gen_data)} profili, {total_mentions} wzmianek).")
