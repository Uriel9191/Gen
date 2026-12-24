#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 6 Jednostki 31 (skany #1-#150 z 497) — Generator krasnik_j31_kompendium_calosc.html
Generuje pełne kompendium J31 dla Partii 1-6 (150 skanów, 401 profili genealogicznych, 0 duplikatów).
"""
import json

with open('/home/ubuntu/workspace/Gen/main_data_j31_part6.json', encoding='utf-8') as f:
    main_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/gen_data_j31_part6.json', encoding='utf-8') as f:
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

def extract_var(src, var_name):
    marker = f"{var_name} = '''"
    s = src.index(marker) + len(marker)
    e = src.index("'''", s)
    return src[s:e]

ns = {}
exec(
    j28_src[:j28_src.index("monograph_html = '''")]
    .replace("main_data_j28_part10.json", "main_data_j31_part6.json")
    .replace("gen_data_j28_part10.json", "gen_data_j31_part6.json"),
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

anal_p1 = extract_var(j31_p1, 'analytics_html')
anal_p2 = extract_var(j31_p2, 'analytics_p2')
anal_p3 = extract_var(j31_p3, 'analytics_p3')
anal_p4 = extract_var(j31_p4, 'analytics_p4')
anal_p5 = extract_var(j31_p5, 'analytics_p5')

monograph_p6 = '''
        <article id="rozdzial-21" class="chapter-card">
          <h3>Rozdział XXI. Sprawa złodzieja Pawła Kudreli, dekrety zamkowe i bójka cechowa (maj–czerwiec 1740, #126–#132)</h3>
          <p>Na <code>pag. 61–64</code> (#126–#132) dokończono proces <strong>Pawła Czaplińskiego</strong> z <strong>Marcinem Latosiewiczem</strong> (#126–#127) oraz wpisano głośny proces kryminalny przeciw <strong>Pawłowi Kudreli</strong> oskarżonemu przez <strong>Pawła Biegaja</strong>, <strong>Mikołaja Biegaja</strong> i <strong>Sebastiana Kozaczka</strong> o nocne kradzieże zboża, kosy, stalnicy, koszul i pszczół; mimo że sąd uznał, iż zasłużył na śmierć, na prośbę pokrzywdzonych zamieniono karę na grzywny (po <code>4 grzywny</code> Kaplicy Różańcowej, sądowi i P. Biegajowi) oraz leżenie krzyżem podczas rannej mszy z workiem w rękach (#127–#128).</p>
          <p>W czerwcu 1740 r. odnotowano także wykonanie dekretów komisarskich Zamku Zamoyskiego w sprawach żydowskich: <strong>Dawida Izraelowicza z Zaklikowa</strong> (<code>800 zł</code> ślaznej) i <strong>Oszyi Moskowicza</strong> (<code>250 zł</code>) przeciw <strong>Leybusiowi Ayzykowiczowi</strong> (#128, #133), manifestację <strong>Ezry Libermana</strong> przeciw <strong>Mortkowi Abramowiczowi</strong> o niewydanie skrzyni z <code>7</code> sztukami rzeczy do sądu duchownego (#129), wyrok w bójce kotlarza <strong>Franciszka Wietrzyckiego</strong> ze ślusarzem <strong>Jakubem Wojciechowskim</strong> (#130–#131) oraz surowy wyrok obyczajowy w sprawie tkacza <strong>Wojciecha Szachnowskiego</strong> i <strong>Maryanny Garczony ze Stróży</strong> (<code>30 plag</code> rózgami, #132).</p>
        </article>
        <article id="rozdzial-22" class="chapter-card">
          <h3>Rozdział XXII. Spór Rachoniów z młynarką grzebienną i intromisja przy Mogiłkach Żydowskich (czerwiec–lipiec 1740, #133–#139)</h3>
          <p>Karty <code>pag. 64v–67v</code> (#133–#139) dokumentują wielowątkowy spór sąsiedzki między <strong>Kazimierzem Rachoniem</strong> z małżonką a młynarką grzebienną <strong>Jakubową Bielecką</strong> o publiczne lżenie córki na rynku i przy paleniu sobótki (zeznawali m.in. <strong>Tomasz Rachoń</strong>, żołnierz <strong>Michał Dzięgielewski</strong> i <strong>Stanisławowa Kiliankowa</strong>; wyrok na pag. 67 nakazał przeprosiny przy sąsiadach i <code>2 grzywny</code> sądowi, #133–#135, #138–#139). Równolegle toczył się ostry zatarg w cechu szewskim między <strong>Maciejem i Stanisławem Kidaczami</strong> a braćmi <strong>Michałem, Adamem i Wawrzyńcem Sołoniakami</strong> (#134, #137–#139).</p>
          <p>Ważnym świadectwem współistnienia wyznań w przestrzeni miasta jest intromisja z 30 czerwca 1740 r. (#136): <strong>Grzegorz i Helena Sadowscy</strong> sprzedali za <code>34 zł</code> ogródek <em>Łokowski</em> ze śliwkami, leżący przy <strong>Mogiłkach Żydowskich</strong>, na rzecz <strong>Braci Starszych do Mogiłek Żydowskich</strong> (wwiązanie pod zieloną rózgą przez trzech burmistrzów, dwóch ławników, pisarza i sługę miejskiego <strong>Andrzeja Gawlika</strong>). Odnotowano też manifestację <strong>Macieja Latosiewicza</strong> przeciw <strong>Pawłowi Świetlińskiemu</strong> o owies i gęsi w Turobinie (#136–#137, #139) oraz wyrok w sprawie policzka między <strong>Janem Jakóbowiczem</strong> a <strong>Janem Kurzykiem</strong> (#139).</p>
        </article>
        <article id="rozdzial-23" class="chapter-card">
          <h3>Rozdział XXIII. Rozbój na gościńcu z Wilkołaza i wielki proces cechów szewskich Kraśnika i Janowa (lipiec 1740, #140–#146)</h3>
          <p>Na <code>pag. 68–71</code> (#140–#146) wpisano sprawę <strong>Stanisława Kilianka</strong> z <strong>Bartłomiejem Zdybem</strong> o zbiegłą służebną córkę (#140), obdukcję <strong>Mośka Wotkowicza</strong> i kramarza <strong>Szymona Szmulowicza</strong> pobitych na polu za karczmą <em>Piekło</em> przez chłopów z Wilkołaza (rabunek <code>8 czerwonych złotych</code> i <code>30 tynfów</code>, zeznanie parobka <strong>Tomasza Jastrzębskiego</strong>, #140–#141) oraz ugodę <strong>Szymona Seresińskiego</strong> z kramarzem <strong>Józefem Okrasińskim</strong> o pomówienie o kradzież podwiki (#142).</p>
          <p>Największe znaczenie ustrojowe ma seria aktów dotyczących zatargu między cechem szewskim z <strong>Janowa</strong> a cechem kraśnickim (#142–#145): najpierw spór <strong>Antoniego Czarneckiego</strong> z <strong>Kazimierzem Krolikiem</strong> (na tle egzekucji należności za sól administratora stróskiego <strong>Macieja Kamińskiego</strong>) i <strong>Wojciechem Boreckim</strong>, a następnie pełny wyrok z 16 lipca 1740 r. w sprawie cechmistrzów janowskich <strong>Antoniego Czerneckiego</strong> i <strong>Andrzeja Piaseckiego</strong> przeciw cechmistrzowi kraśnickiemu <strong>Adamowi Sołoniakowi</strong> o zabranie skóry na rynku (sąd zasądził <code>4 grzywny</code> aktorom i <code>2 grzywny</code> sądowi, a strona kraśnicka wniosła apelację do <strong>Trybunału Zamoyskiego</strong> na kadencję św. Bartłomieja, #144–#145). Na <code>pag. 71</code> (#146) zapisano także manifestację lubartowskiej obywatelki <strong>Gitli</strong> z <strong>Gierszonem</strong> przeciw <strong>Franciszkowi Potokowiczowi</strong> o <code>1 czerwony złoty</code> pożyczony na 5 lat.</p>
        </article>
        <article id="rozdzial-24" class="chapter-card">
          <h3>Rozdział XXIV. Wyrok za grzech na Stróży i napad na krawca z Sokoła na Gościńcu Sandomierskim (lipiec 1740, #147–#150)</h3>
          <p>Karty zamykające partię (<code>pag. 71v–73</code>, #147–#150) przynoszą protestację <strong>Wojciecha Potokowicza</strong> przeciw <strong>Matyaszowi Frudze</strong> i <strong>Mikołajowi Grzymkowi</strong> (#147), wizję szkody w owsie <strong>Grzegorza Prycińskiego</strong> wyrządzonej przez konie <strong>Gierszyna</strong> zięcia Mośka Eliaszowicza (#147) oraz drastyczny wyrok z 21 lipca 1740 r. w sprawie grzechu cielesności <strong>Kazimierza Biegaja ze Stróży</strong> z <strong>Katarzyną Szydłówną</strong> (rodzoną siostrą jego żony), skazanych na chłostę po <code>100 rózg</code> przez pięć piątków w mieście i cztery razy na Stróży (#147–#148).</p>
          <p>Szczegółowy obraz procedury dowodowej daje obdukcja i inkwizycja z 27–28 lipca 1740 r. (#148–#150) w sprawie ciężkiego pobicia za Bramą Sandomierską (w wąwozie przy domu Księży Kraśnickich) <strong>Iwana Bazylowicza</strong>, Rusina i krawca z miasta <strong>Sokoła spod Lublina</strong>, przez <strong>Matyasza Łatę</strong> ze wsi Blinowa/Suligostowa i czterech jego pomocników — zeznawali kotlarz <strong>Jan Tysior</strong>, młodzian <strong>Antoni Płaszczewicz</strong> oraz szewczyk <strong>Franciszek Janczyk</strong>. Partię otwiera ku dalszemu ciągowi manifestacja szlachcica <strong>Jana Politańskiego</strong> przeciw rezydentowi <strong>Franciszkowi Rosidle</strong> (#150).</p>
        </article>'''

analytics_p6 = '''
        <div class="card">
            <div class="card-header"><span>Karta 21 • Skany #126–#132 (1740)</span><span class="tag">Paweł Kudrela / Dekrety Zamoyskie</span></div>
            <p><strong>Zakres:</strong> <code>pag. 61–64</code>. Proces nocnego złodzieja <strong>Pawła Kudreli</strong> (zamiana kary śmierci na grzywny i pokutę w kościele), egzekucja dekretów Zamku Zamoyskiego (<code>800 zł</code> D. Izraelowicza), spór kotlarza F. Wietrzyckiego ze ślusarzem J. Wojciechowskim oraz kara rózg dla M. Garczony.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 22 • Skany #133–#139 (1740)</span><span class="tag">Mogiłki Żydowskie / Rachoń vs Młynarka</span></div>
            <p><strong>Zakres:</strong> <code>pag. 64v–67v</code>. Intromisja ogródka przy <strong>Mogiłkach Żydowskich</strong> dla Braci Starszych (<code>34 zł</code>), spór K. Rachonia z młynarką J. Bielecką (sobótka i rynek), zatarg Kidaczów z Sołoniakami w cechu oraz manifestacja M. Latosiewicza o Turobin.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 23 • Skany #140–#146 (1740)</span><span class="tag">Cechy Janów vs Kraśnik / Wilkołaz</span></div>
            <p><strong>Zakres:</strong> <code>pag. 68–71</code>. Rabunek <code>8 czerwonych zł</code> i <code>30 tynfów</code> na M. Wotkowiczu za karczmą <em>Piekło</em>, proces cechmistrzów janowskich <strong>A. Czerneckiego i A. Piaseckiego</strong> z A. Sołoniakiem (apelacja do Trybunału Zamoyskiego) oraz dług lubartowski Gitli.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 24 • Skany #147–#150 (1740)</span><span class="tag">Sokół pod Lublinem / Stróża</span></div>
            <p><strong>Zakres:</strong> <code>pag. 71v–73</code>. Wyrok w sprawie <strong>Kazimierza Biegaja ze Stróży</strong> i K. Szydłówny (chłosta rózgami), ciężkie pobicie krawca <strong>Iwana Bazylowicza z Sokoła</strong> za Bramą Sandomierską przez M. Łatę oraz początek manifestacji szlachcica J. Politańskiego.</p>
        </div>'''

monograph_html = mono_p1 + mono_p2 + mono_p3 + mono_p4 + mono_p5 + monograph_p6
analytics_html = anal_p1 + anal_p2 + anal_p3 + anal_p4 + anal_p5 + analytics_p6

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
        "Księga dekretów urzędu wójtowskiego i ławniczego (1738–1745) • Partie 1–6 (skany 1–150 z 497) • Sygn. 35/40/0/1/31"
    )
    .replace(
        "Rozdziały I–XL (Kompletna Monografia)",
        "Rozdziały I–XXIV (Partie 1–6)"
    )
    .replace(
        "<span>👥</span> Baza Genealogiczna &amp; Słownik Nazwisk",
        "<span>👥</span> Baza Genealogiczna & Słownik Nazwisk"
    )
    .replace(
        "Wersja kompletna (248 / 248 skanów, Partie 1–10)",
        "Partie 1–6 (150 / 497 skanów)"
    )
    .replace(
        "Archiwum Państwowe w Lublinie • Sygn. 35/40/0/1/28z • Akta miasta Kraśnika (1742–1743)",
        "Archiwum Państwowe w Lublinie • Sygn. 35/40/0/1/31 • Akta miasta Kraśnika (1738–1745)"
    )
    .replace(
        "Partie 1–10: 237 / 237 skanów (100% woluminu: metryki, oprawa, fol. 1r–119v) • AP Lublin • AP Lublin",
        "Partie 1–6: 150 / 497 skanów (metryki, okładka, pag. 1–73) • AP Lublin"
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

print(f"Wygenerowano krasnik_j31_kompendium_calosc.html (Partie 1-6: {len(main_data)} skanów, {len(gen_data)} profili, {total_mentions} wzmianek).")
