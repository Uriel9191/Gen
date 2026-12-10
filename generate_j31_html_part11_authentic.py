#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 11 Jednostki 31 (skany #1-#275 z 497) — Generator krasnik_j31_kompendium_calosc.html
Generuje pełne kompendium J31 dla Partii 1-11 (275 skanów, 765 profili genealogicznych, 0 duplikatów).
"""
import json

with open('/home/ubuntu/workspace/Gen/main_data_j31_part11.json', encoding='utf-8') as f:
    main_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/gen_data_j31_part11.json', encoding='utf-8') as f:
    gen_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/generate_j28_html_part10_authentic.py', encoding='utf-8') as f:
    j28_src = f.read()

with open('/home/ubuntu/workspace/Gen/generate_j31_html_part1_authentic.py', encoding='utf-8') as f:
    j31_p1 = f.read()
with open('/home/ubuntu/workspace/Gen/generate_j31_html_part2_authentic.py', encoding='utf-8') as f:
    j31_p2 = f.read()
with open('/home/ubuntu/workspace/Gen/generate_j31_html_part3_authentic.py', encoding='utf-8') as f:
    j31_p3 = f.read()
with open('/home/ubuntu/workspace/Gen/generate_j31_html_part4_authentic.py', encoding='utf-8') as f:
    j31_p4 = f.read()
with open('/home/ubuntu/workspace/Gen/generate_j31_html_part5_authentic.py', encoding='utf-8') as f:
    j31_p5 = f.read()
with open('/home/ubuntu/workspace/Gen/generate_j31_html_part6_authentic.py', encoding='utf-8') as f:
    j31_p6 = f.read()
with open('/home/ubuntu/workspace/Gen/generate_j31_html_part7_authentic.py', encoding='utf-8') as f:
    j31_p7 = f.read()
with open('/home/ubuntu/workspace/Gen/generate_j31_html_part8_authentic.py', encoding='utf-8') as f:
    j31_p8 = f.read()
with open('/home/ubuntu/workspace/Gen/generate_j31_html_part9_authentic.py', encoding='utf-8') as f:
    j31_p9 = f.read()
with open('/home/ubuntu/workspace/Gen/generate_j31_html_part10_authentic.py', encoding='utf-8') as f:
    j31_p10 = f.read()

def extract_var(src, var_name):
    marker = f"{var_name} = '''"
    s = src.index(marker) + len(marker)
    e = src.index("'''", s)
    return src[s:e]

ns = {}
exec(
    j28_src[:j28_src.index("monograph_html = '''")]
    .replace("main_data_j28_part10.json", "main_data_j31_part11.json")
    .replace("gen_data_j28_part10.json", "gen_data_j31_part11.json"),
    ns
)
head_part = ns['head_part'].replace(
    "Jednostka 28 – Liber Electionum Miasta Kraśnika (1708–1768)",
    "Jednostka 31 – Księga dekretów urzędu wójtowskiego i ławniczego Miasta Kraśnika (1738–1745)"
)

mono_p1 = extract_var(j31_p1, 'monograph_html')
mono_p2 = extract_var(j31_p2, 'monograph_p2')
mono_p3 = extract_var(j31_p3, 'monograph_p3')
mono_p4 = extract_var(j31_p4, 'monograph_p4')
mono_p5 = extract_var(j31_p5, 'monograph_p5')
mono_p6 = extract_var(j31_p6, 'monograph_p6')
mono_p7 = extract_var(j31_p7, 'monograph_p7')
mono_p8 = extract_var(j31_p8, 'monograph_p8')
mono_p9 = extract_var(j31_p9, 'monograph_p9')
mono_p10 = extract_var(j31_p10, 'monograph_p10')

anal_p1 = extract_var(j31_p1, 'analytics_html')
anal_p2 = extract_var(j31_p2, 'analytics_p2')
anal_p3 = extract_var(j31_p3, 'analytics_p3')
anal_p4 = extract_var(j31_p4, 'analytics_p4')
anal_p5 = extract_var(j31_p5, 'analytics_p5')
anal_p6 = extract_var(j31_p6, 'analytics_p6')
anal_p7 = extract_var(j31_p7, 'analytics_p7')
anal_p8 = extract_var(j31_p8, 'analytics_p8')
anal_p9 = extract_var(j31_p9, 'analytics_p9')
anal_p10 = extract_var(j31_p10, 'analytics_p10')

monograph_p11 = '''
        <article id="rozdzial-41" class="chapter-card">
          <h3>Rozdział XLI. Czerwiec 1742: rozliczenie Cechu Szewskiego z Adamem Pefsoniakiem, czeladnik z Warszawy i sprawa ruszniczki (czerwiec 1742, #251–#256)</h3>
          <p>Na <code>pag. 123–125v</code> (#251–#256) dokończono dekret <strong>Samsona Majerowicza</strong> przeciw <strong>Franciszkowi Barankowiczowi</strong> (<code>10 zł</code> poręczone przez <strong>Franciszka Potokowicza</strong>, #251), a następnie rozgrywa się ostry konflikt wewnątrz <strong>Cechu Kunsztu Szewskiego</strong>. Cechmistrze <strong>Stanisław Kidacz</strong> i <strong>Michał Grymuza</strong> oskarżyli przeszłego cechmistrza <strong>Adama Pefsoniaka</strong> o zatajenie rachunków z trzech lat (regestr <code>100 zł 18 gr</code>, w tym <code>10 zł 15 gr</code> za 7 Mszy Św., <code>47 zł 7 gr</code> ekspensy potocznej i <code>39 zł 18 gr</code> spornej) oraz o bezprawne grabienie warsztatu Kidacza z zabraniem czeladnika z Warszawy (#251–#252, #254–#255).</p>
          <p>Równolegle <strong>Bartłomiej Rzadkowski</strong> dochodził u <strong>Wojciecha Jazdzyka</strong> zaginionej ruszniczki schowanej w pustej kamienicy przez syna <strong>Michała Banaszka</strong> z Budzynia (kara <code>2 tynfy</code>, #253, #255–#256), <strong>Jakub Troyczak</strong> zeznawał o wymiarze we młynie podmiejskim (#253), zaś <strong>Mikołaj Nowaczek</strong> obdukował rany zadane podkówkami przez młynarza grzebiennego <strong>Jakuba Bieleckiego</strong> (#256).</p>
        </article>
        <article id="rozdzial-42" class="chapter-card">
          <h3>Rozdział XLII. Zwady sąsiedzkie, bójka trzewikiem i skarga na organistę Dominika Frankiewicza (czerwiec 1742, #257–#260)</h3>
          <p>Karty <code>pag. 126–127v</code> (#257–#260) przynoszą głośną sprawę kłótni na gospodzie między <strong>Marcinową Ćwiekową</strong>, <strong>Pawłową Świetlińską</strong> i <strong>Franciszkową Potokowiczową</strong>. W zeznaniach <strong>Wojciecha Żakowskiego</strong>, <strong>Szymona Marszałka</strong>, <strong>Stanisława Kilianka</strong> i <strong>Dzieciołowskiej Żołnierki</strong> odtworzono zarówno zarzuty o „wkupienie się” <strong>Antoniego Tokarczyka</strong> na wójtostwo, jak i rękoczyny (bicie drewnem i trzewikiem zdjętym z nogi) — sąd ukarał obie strony grzywnami, więzieniem i vadium <code>10 grzywien</code> (#257–#260).</p>
          <p>Na <code>pag. 127v</code> (#260) deputat Trybunału Zamoyskiego <strong>Szymon Marszałek</strong> z żoną <strong>Małgorzatą</strong> manifestowali się przeciw szwagrowi, organiście kraśnickiemu <strong>Dominikowi Frankiewiczowi</strong> i jego żonie o kradzież ośmiorga kur, wynoszenie warzyw z ogrodu do Żydów oraz złorzeczenia w domu. Wpisano też taksę zastawionej spódniczki i pierzynki u <strong>Szmula Eliaszowicza</strong> (<code>5 zł</code>, #260).</p>
        </article>
        <article id="rozdzial-43" class="chapter-card">
          <h3>Rozdział XLIII. Lipiec 1742: sendyk Lachman Słomowicz (1737), mieszczanin z Turbina i zeznanie Łukasza Macała (lipiec 1742, wzm. 1735, 1737, #261–#267)</h3>
          <p>Na <code>pag. 128–131</code> (#261–#267) wpisano m.in. zeznanie <strong>Andrzeja Zdyba</strong> o <code>30 zł</code> zastawu na roli <em>Maćkowskiej</em> (#260–#261), obdukcję <strong>Wojciechowey Żakowskiej</strong> przeciw burmistrzowi <strong>Adamowi Pefsoniakowi</strong> (#261) oraz oblatę zaświadczenia z <code>19 czerwca 1737 r.</code> podpisanego przez <strong>Lachmana Słomowicza</strong> sendyka synagogi kraśnickiej w sprawie wywołania w szkole asekuracji <strong>Herszka Lewkowicza</strong> (<code>150 zł</code> z 1735 r.) i „Kopię Zgodnego Kwitału” z <strong>Berkiem Markowiczem</strong> (#261–#262).</p>
          <p>Ważne sprawy kryminalne i majątkowe to wyrok w sprawie <strong>Antoniego Lesieckiego</strong> mieszczanina turbińskiego przeciw <strong>Szymonowi Dudkowskiemu</strong> o <code>12 zł</code> zgubionych u pozwanego (#263–#264), bójka <strong>Jana Jazdzyka</strong> z <strong>Grzegorzem Kępką</strong> i <strong>Bartłomiejem Rzadkowskim</strong> (#262–#265), protestacja o tatarkę z Budzynia (#265–#266) oraz zeznanie <strong>Łukasza Macała</strong> dla rajcy urzędowskiego <strong>Piotra Korucha</strong> i <strong>Łukasza Goszała</strong> o sukcesji po Józefie Macale w Urzędowie przed landwójtem <strong>Jakubem Gurskim</strong> (#266–#267).</p>
        </article>
        <article id="rozdzial-44" class="chapter-card">
          <h3>Rozdział XLIV. Sierpień 1742: uniwersał ordynata o parkany zwierzynieckie, chłopi z Wilkołaza i finał sporu o kwaterę Wójcikowską (lipiec–sierpień 1742, wzm. 1731, #268–#275)</h3>
          <p>Ostatnie karty partii (<code>pag. 131v–135</code>, #268–#275) otwiera ugoda <strong>Tomasza Poniatowskiego</strong> z <strong>Majerem Eliaszowiczem</strong> o dwa czerwone złote (<code>20 zł</code>, #268), proces <strong>Macieja Wilczyńskiego</strong> i żony z <strong>Marcinem Morelem</strong> po kłótni we młynie i bójce cegłą na rynku (zeznania <strong>Stanisława Kozy</strong>, <strong>Jadwigi Strażniczonki</strong> i <strong>Tomasza Szymańskiego</strong>, #267, #269–#270) oraz obdukcja pobitego poddanego z Wilkołaza <strong>Jakuba Kowalczyka</strong> przez parobka dworskiego z Kłodnicy (#271).</p>
          <p>Na <code>pag. 133v</code> (#272) oblatowano uniwersał ordynata <strong>Tomasza Antoniego Zamoyskiego</strong> z <code>2 stycznia 1742 r.</code> nakazujący gromadom naprawę parkanów zwierzynieckich pod rygorem egzekucji, obok noty o pozwie <strong>Berka Markowicza</strong> przeciw <strong>Herszkowi Lewkowiczowi</strong> ze Szczebrzeszyna o <code>600 zł</code>. Rozstrzygnięto też spór <strong>Bartłomieja Rzadkowskiego</strong> z <strong>Szymonem Kotłonkiem</strong> (#271, #273) oraz ostatecznie sfinalizowano wieloletni proces o kwaterę <em>Wójcikowską</em> na Piasku między <strong>Pawłową Rymarzową</strong> (z córkami <strong>Zofią i Maryanną Stosiówczankami</strong>), <strong>Janem Czołejem</strong> i wdową <strong>Maryanną Antonikową</strong> (wypłata i kwitacja wiecznymi czasy z <code>34 zł 20 gr</code> i <code>13 zł 10 gr</code>, #273–#275).</p>
        </article>'''

analytics_p11 = '''
        <div class="card">
            <div class="card-header"><span>Karta 41 • Skany #251–#256 (1742)</span><span class="tag">Cech Szewski / Ruszniczka</span></div>
            <p><strong>Zakres:</strong> <code>pag. 123–125v</code>. Rozliczenie rachunków Cechu Szewskiego (<code>100 zł 18 gr</code>) z byłym cechmistrzem A. Pefsoniakiem, zabranie czeladnika z Warszawy z warsztatu S. Kidacza, sprawa ruszniczki syna M. Banaszka z Budzynia (<code>2 tynfy</code>) oraz pobicie M. Nowaczka przez J. Bieleckiego.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 42 • Skany #257–#260 (1742)</span><span class="tag">Bójka trzewikiem / Organista</span></div>
            <p><strong>Zakres:</strong> <code>pag. 126–127v</code>. Zwada M. Ćwiekowej, P. Świetlińskiej i F. Potokowiczowej (bicie drewnem i trzewikiem, vadium <code>10 grzywien</code>), skarga deputata Sz. Marszałka na organistę <strong>Dominika Frankiewicza</strong> o kradzież kur i warzyw oraz taksa zastawu u Sz. Eliaszowicza.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 43 • Skany #261–#267 (1742, wzm. 1735–1737)</span><span class="tag">Sendyk Słomowicz / Urzędów</span></div>
            <p><strong>Zakres:</strong> <code>pag. 128–131</code>. Oblata zaświadczenia sendyka <strong>Lachmana Słomowicza</strong> z 1737 r. i zgoda B. Markowicza z H. Lewkowiczem, proces A. Lesieckiego z Turbina o <code>12 zł</code> oraz zeznanie Ł. Macała przed P. Koruchem o sukcesji w Urzędowie.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 44 • Skany #268–#275 (1742, wzm. 1731)</span><span class="tag">Uniwersał Ordynata / Piasek</span></div>
            <p><strong>Zakres:</strong> <code>pag. 131v–135</code>. Uniwersał ordynata T. A. Zamoyskiego o naprawę parkanów zwierzynieckich (2 I 1742), pozew na <code>600 zł</code> przeciw H. Lewkowiczowi ze Szczebrzeszyna, sprawa chłopa J. Kowalczyka z Wilkołaza oraz finałowa kwitacja kwatery Wójcikowskiej na Piasku.</p>
        </div>'''

monograph_html = mono_p1 + mono_p2 + mono_p3 + mono_p4 + mono_p5 + mono_p6 + mono_p7 + mono_p8 + mono_p9 + mono_p10 + monograph_p11
analytics_html = anal_p1 + anal_p2 + anal_p3 + anal_p4 + anal_p5 + anal_p6 + anal_p7 + anal_p8 + anal_p9 + anal_p10 + analytics_p11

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
        "Liber electionum miasta Kraśnika (1708–1768) • Partie 1–10 (100% woluminu • skany 1–237 z 237) • Sygn. 35/40/0/1/28",
        "Księga dekretów urzędu wójtowskiego i ławniczego (1738–1745) • Partie 1–11 (skany 1–275 z 497) • Sygn. 35/40/0/1/31"
    )
    .replace(
        "Rozdziały I–XL (Kompletna Monografia)",
        "Rozdziały I–XLIV (Partie 1–11)"
    )
    .replace(
        "<span>👥</span> Baza Genealogiczna &amp; Słownik Nazwisk",
        "<span>👥</span> Baza Genealogiczna & Słownik Nazwisk"
    )
    .replace(
        "Wersja kompletna (248 / 248 skanów, Partie 1–10)",
        "Partie 1–11 (275 / 497 skanów)"
    )
    .replace(
        "Archiwum Państwowe w Lublinie • Sygn. 35/40/0/1/28z • Akta miasta Kraśnika (1742–1743)",
        "Archiwum Państwowe w Lublinie • Sygn. 35/40/0/1/31 • Akta miasta Kraśnika (1738–1745)"
    )
    .replace(
        "Partie 1–10: 237 / 237 skanów (100% woluminu: metryki, oprawa, fol. 1r–119v) • AP Lublin • AP Lublin",
        "Partie 1–11: 275 / 497 skanów (metryki, okładka, pag. 1–135) • AP Lublin"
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

print(f"Wygenerowano krasnik_j31_kompendium_calosc.html (Partie 1-11: {len(main_data)} skanów, {len(gen_data)} profili, {total_mentions} wzmianek).")
