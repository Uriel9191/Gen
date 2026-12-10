#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 3 Jednostki 31 (skany #1-#75 z 497) — Generator krasnik_j31_kompendium_calosc.html
Generuje pełne kompendium J31 dla Partii 1-3 (75 skanów, 192 profili genealogicznych, 0 duplikatów).
"""
import json

with open('/home/ubuntu/workspace/Gen/main_data_j31_part3.json', encoding='utf-8') as f:
    main_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/gen_data_j31_part3.json', encoding='utf-8') as f:
    gen_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/generate_j28_html_part10_authentic.py', encoding='utf-8') as f:
    j28_src = f.read()

with open('/home/ubuntu/workspace/Gen/generate_j31_html_part1_authentic.py', encoding='utf-8') as f:
    j31_p1 = f.read()
with open('/home/ubuntu/workspace/Gen/generate_j31_html_part2_authentic.py', encoding='utf-8') as f:
    j31_p2 = f.read()

def extract_var(src, var_name):
    marker = f"{var_name} = '''"
    s = src.index(marker) + len(marker)
    e = src.index("'''", s)
    return src[s:e]

ns = {}
exec(
    j28_src[:j28_src.index("monograph_html = '''")]
    .replace("main_data_j28_part10.json", "main_data_j31_part3.json")
    .replace("gen_data_j28_part10.json", "gen_data_j31_part3.json"),
    ns
)
head_part = ns['head_part'].replace(
    "Jednostka 28 – Liber Electionum Miasta Kraśnika (1708–1768)",
    "Jednostka 31 – Księga dekretów urzędu wójtowskiego i ławniczego Miasta Kraśnika (1738–1745)"
)

mono_p1 = extract_var(j31_p1, 'monograph_html')
mono_p2 = extract_var(j31_p2, 'monograph_p2')

anal_p1 = extract_var(j31_p1, 'analytics_html')
anal_p2 = extract_var(j31_p2, 'analytics_p2')

monograph_p3 = '''
        <article id="rozdzial-9" class="chapter-card">
          <h3>Rozdział IX. Zajście Wilgockich z Frugą oraz ugody cechowe 1738 r. (#51–#56)</h3>
          <p>Na <code>pag. 23v–26</code> (#51–#56) zapisano głośny zatarg szlachcica <strong>Antoniego Wilgockiego</strong> z małżonką przeciw <strong>Maciejowi Frudze</strong> o oskarżenie o kradzież trzech cynowych lichtarzyków z kościoła oraz bójkę w gospodzie z rzucaniem półgarncówki i talerza cynowego (#51–#53), zakończony ugodą pod wysokim vadium <code>14 grzywien</code> na rzecz Kaplicy Matki Najświętszej Różańcowej (#55).</p>
          <p>Równolegle na <code>pag. 24v–26</code> rozwiązano spory wewnętrzne w cechu szewskim: wyrok na <strong>Michała Sołoniaka</strong> za łamanie komplanacji z <code>1734 r.</code> wobec cechmistrza <strong>Piotra Potokowicza</strong> (#53–#54) oraz dwie ugody pod wysokimi zakładami — braci <strong>Michała i Adama Sołoniaków</strong> z <strong>Mikołajem Okuniem</strong> (vadium <code>28 grzywien</code>, w tym <code>14</code> do ołtarza św. Anny, #55–#56) i burmistrza <strong>Stanisława Sidacza</strong> z <strong>Wojciechem Żakowskim</strong> (<code>14 grzywien</code>, #56).</p>
        </article>
        <article id="rozdzial-10" class="chapter-card">
          <h3>Rozdział X. Niwka Janczarkowska, spór Jana Morela z Latosiewiczami i kredyty jesieni 1738 r. (#57–#63)</h3>
          <p>Karty <code>pag. 26v–29v</code> (#57–#63) otwierają obdukcja <strong>Kissiela Lewkowicza</strong> pobitego przez Baczka z Rzeczycy (#57) oraz intromisja wdowy <strong>Pinkwasowej Dawidowiczowej</strong> do niwki <em>Janczarkowskiej</em> na Górach ustąpionej przez <strong>Matyasza Frugę</strong> w ramach rozliczenia długu <code>80 zł 18 gr</code> (z kopią dekretu podpisanego przez <strong>Stefana Sawicza</strong>, #57–#58).</p>
          <p>W dalszej części rozstrzygnięto wielowątkowy konflikt w cechu między ławnikiem <strong>Janem Morelem</strong> a braćmi <strong>Maciejem i Józefem Latosiewiczami</strong> (rzucanie czapki przed cechmistrzami, kalumnie o 'Nanka' i 'pieniądze pogorzeliskowe', przy czym ławnik <strong>Franciszek Potokowicz</strong> został ukarany <code>2 grzywnami</code> za podburzanie stron podczas mediacji, #57, #59–#63), a także sprawy o padłą szkapę w Wilkołazie (#61) i długi u <strong>Nawtola Leyzorowicza</strong> (#61–#62).</p>
        </article>
        <article id="rozdzial-11" class="chapter-card">
          <h3>Rozdział XI. Rozliczenia Zdybów, proces młynarki Bieleckiej i rzeczy skradzione z Bychawy (#64–#70)</h3>
          <p>Na <code>pag. 30–33</code> (#64–#70) wpisano wyrok w sprawie <strong>Szauła Wigdorowicza</strong> przeciw braciom <strong>Bartłomiejowi i Marcinowi Zdybom</strong> oraz bratowej <strong>Józefowej Zdybiowej</strong> o dług pogrzebowy (<code>32 zł 15 gr</code>, #64–#65), inkwizycję o pobicie <strong>Pawła Żychowskiego</strong> i <strong>Antoniego Szulcińskiego</strong> przez <strong>Kacpra Chabla</strong> (#65) oraz sprawę młynarki grzebiennej <strong>Jakubowej Bieleckiej</strong> z <strong>Kazimierzem Tokarczykiem</strong> o bójkę w gospodzie (zakończoną nakazem <code>2 grzywien</code> i wykopania młodej śliwy, #66–#67, #69).</p>
          <p>Karty zamyka rezygnacja ogródka <em>Boroniowskiego</em> przez <strong>Wojciecha Woirowskiego</strong> i jego siostrę <strong>Zofię</strong> z Lublina na rzecz <strong>Stanisława Kidackiego</strong> (#68–#69), pokwitowanie żydowskiej wdowy <strong>Rubinowej</strong> z Bychawy z odbioru skradzionych spódnic i obrusów odzyskanych w Kraśniku oraz zeznania przeciw <strong>Janowi Bogucie</strong> za pobicie <strong>Stanisława Janczyka</strong> (#70).</p>
        </article>
        <article id="rozdzial-12" class="chapter-card">
          <h3>Rozdział XII. Otwarcie roku 1739: sprawa o słód w Popkowicach, dług wojenny z 1733 r. i depozyt Klenowicza (#71–#75)</h3>
          <p>Na <code>pag. 33v–35v</code> (#71–#75) otwarto księgę na rok <strong>1739</strong> zeznaniem <strong>Szlomy Herszkowicza</strong> i protestacją arendarza kraśnickiego <strong>Icka</strong> przeciw <strong>Augustynowi Piotrowczykowi</strong> i <strong>Stanisławowi Kiliankowi</strong> o mełcie słodu poza Kraśnikiem — w młynie W. IMci Pani Stolnikowej w <strong>Popkowicach</strong> (#71–#72). Ważnym świadectwem obciążeń z czasów bezkrólewia <strong>1733 r.</strong> jest rozliczenie <code>30 zł</code> (<code>2 czerwonych złotych</code>) pożyczonych przez <strong>Jana Kępę</strong> u <strong>Zyska Jarosławskiego Garbatego</strong> na potrzeby granadierów (#73).</p>
          <p>Partię zamykają prezentacja i odbiór depozytu szlacheckiego po <strong>Wojciechu Klenowiczu</strong> (kulbaka z oporządzeniem) przez jego brata ciotecznego, notariusza <strong>Jana Majowskiego</strong> (#74), oraz protestacje z lutego 1739 r. przeciw <strong>Krzysztofowi Grzymkowi</strong> (pobicie <strong>Bartłomieja Zdyba</strong> z córką i wdowy <strong>Stanisławowej Rządkowskiej</strong>) i <strong>Marcinowej Ćwiekowej</strong> (#74–#75).</p>
        </article>'''

analytics_p3 = '''
        <div class="card">
            <div class="card-header"><span>Karta 9 • Skany #51–#56 (1738, wzm. 1734)</span><span class="tag">Wilgocki / Cech szewski</span></div>
            <p><strong>Zakres:</strong> <code>pag. 23v–26</code>. Zatarg szlachcica <strong>Antoniego Wilgockiego</strong> z M. Frugą (zarzut kradzieży lichtarzyków kościelnych, ugoda pod vadium <code>14 grzywien</code>), wyrok na M. Sołoniaka w sprawie komplanacji z <code>1734 r.</code> oraz ugody M. Okunia z Sołoniakami (<code>28 grzywien</code>) i S. Sidacza z W. Żakowskim.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 10 • Skany #57–#63 (1738, wzm. 1734)</span><span class="tag">Pinkwasowa / Morel vs Latosiewicze</span></div>
            <p><strong>Zakres:</strong> <code>pag. 26v–29v</code>. Intromisja <strong>Pinkwasowej Dawidowiczowej</strong> do niwki <em>Janczarkowskiej</em> na Górach (dekret na <code>80 zł 18 gr</code>), wieloetapowy spór <strong>Jana Morela</strong> z braćmi Latosiewiczami (ukaranie mediatora F. Potokowicza) oraz długi u N. Leyzorowicza.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 11 • Skany #64–#70 (1738)</span><span class="tag">Zdybowie / Bychawa / Młynarka</span></div>
            <p><strong>Zakres:</strong> <code>pag. 30–33</code>. Dług pogrzebowy Zdybów u Sz. Wigdorowicza (<code>32 zł 15 gr</code>), spór młynarki grzebiennej <strong>Jakubowej Bieleckiej</strong> z K. Tokarczykiem, donacja ogródka przez W. Woirowskiego dla S. Kidackiego oraz kwit wdowy <strong>Rubinowej z Bychawy</strong> z odbioru skradzionych rzeczy.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 12 • Skany #71–#75 (1739, wzm. 1733)</span><span class="tag">Popkowice / Granadierzy 1733 / Klenowicz</span></div>
            <p><strong>Zakres:</strong> <code>pag. 33v–35v</code>. Protestacja arendarza Icka o słód w młynie w Popkowicach, rozliczenie pożyczki z <code>1733 r.</code> na granadierów (<code>30 zł</code> u Zyska Jarosławskiego), odbiór kulbaki po <strong>Wojciechu Klenowiczu</strong> przez notariusza J. Majowskiego oraz pobicia K. Grzymka.</p>
        </div>'''

monograph_html = mono_p1 + mono_p2 + monograph_p3
analytics_html = anal_p1 + anal_p2 + analytics_p3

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
        "Księga dekretów urzędu wójtowskiego i ławniczego (1738–1745) • Partie 1–3 (skany 1–75 z 497) • Sygn. 35/40/0/1/31"
    )
    .replace(
        "Rozdziały I–XL (Kompletna Monografia)",
        "Rozdziały I–XII (Partie 1–3)"
    )
    .replace(
        "<span>👥</span> Baza Genealogiczna &amp; Słownik Nazwisk",
        "<span>👥</span> Baza Genealogiczna & Słownik Nazwisk"
    )
    .replace(
        "Wersja kompletna (248 / 248 skanów, Partie 1–10)",
        "Partie 1–3 (75 / 497 skanów)"
    )
    .replace(
        "Archiwum Państwowe w Lublinie • Sygn. 35/40/0/1/28z • Akta miasta Kraśnika (1742–1743)",
        "Archiwum Państwowe w Lublinie • Sygn. 35/40/0/1/31 • Akta miasta Kraśnika (1738–1745)"
    )
    .replace(
        "Komplet: 248 / 248 skanów (1742–1743) • AP Lublin",
        "Partie 1–3: 75 / 497 skanów (metryki, okładka, pag. 1–35v) • AP Lublin"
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

print(f"Wygenerowano krasnik_j31_kompendium_calosc.html (Partie 1-3: {len(main_data)} skanów, {len(gen_data)} profili, {total_mentions} wzmianek).")
