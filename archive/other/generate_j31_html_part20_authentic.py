#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 20 (końcowa, 100% woluminu) Jednostki 31 (skany #1-#497 z 497) — Generator krasnik_j31_kompendium_calosc.html
Generuje kompletne kompendium J31 dla Partii 1-20 (497 skanów, 1375 profili genealogicznych, 0 duplikatów).
"""
import json

with open('/home/ubuntu/workspace/Gen/main_data_j31_part20.json', encoding='utf-8') as f:
    main_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/gen_data_j31_part20.json', encoding='utf-8') as f:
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
with open('/home/ubuntu/workspace/Gen/generate_j31_html_part11_authentic.py', encoding='utf-8') as f:
    j31_p11 = f.read()
with open('/home/ubuntu/workspace/Gen/generate_j31_html_part12_authentic.py', encoding='utf-8') as f:
    j31_p12 = f.read()
with open('/home/ubuntu/workspace/Gen/generate_j31_html_part13_authentic.py', encoding='utf-8') as f:
    j31_p13 = f.read()
with open('/home/ubuntu/workspace/Gen/generate_j31_html_part14_authentic.py', encoding='utf-8') as f:
    j31_p14 = f.read()
with open('/home/ubuntu/workspace/Gen/generate_j31_html_part15_authentic.py', encoding='utf-8') as f:
    j31_p15 = f.read()
with open('/home/ubuntu/workspace/Gen/generate_j31_html_part16_authentic.py', encoding='utf-8') as f:
    j31_p16 = f.read()
with open('/home/ubuntu/workspace/Gen/generate_j31_html_part17_authentic.py', encoding='utf-8') as f:
    j31_p17 = f.read()
with open('/home/ubuntu/workspace/Gen/generate_j31_html_part18_authentic.py', encoding='utf-8') as f:
    j31_p18 = f.read()
with open('/home/ubuntu/workspace/Gen/generate_j31_html_part19_authentic.py', encoding='utf-8') as f:
    j31_p19 = f.read()

def extract_var(src, var_name):
    marker = f"{var_name} = '''"
    s = src.index(marker) + len(marker)
    e = src.index("'''", s)
    return src[s:e]

ns = {}
exec(
    j28_src[:j28_src.index("monograph_html = '''")]
    .replace("main_data_j28_part10.json", "main_data_j31_part20.json")
    .replace("gen_data_j28_part10.json", "gen_data_j31_part20.json"),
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
mono_p11 = extract_var(j31_p11, 'monograph_p11')
mono_p12 = extract_var(j31_p12, 'monograph_p12')
mono_p13 = extract_var(j31_p13, 'monograph_p13')
mono_p14 = extract_var(j31_p14, 'monograph_p14')
mono_p15 = extract_var(j31_p15, 'monograph_p15')
mono_p16 = extract_var(j31_p16, 'monograph_p16')
mono_p17 = extract_var(j31_p17, 'monograph_p17')
mono_p18 = extract_var(j31_p18, 'monograph_p18')
mono_p19 = extract_var(j31_p19, 'monograph_p19')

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
anal_p11 = extract_var(j31_p11, 'analytics_p11')
anal_p12 = extract_var(j31_p12, 'analytics_p12')
anal_p13 = extract_var(j31_p13, 'analytics_p13')
anal_p14 = extract_var(j31_p14, 'analytics_p14')
anal_p15 = extract_var(j31_p15, 'analytics_p15')
anal_p16 = extract_var(j31_p16, 'analytics_p16')
anal_p17 = extract_var(j31_p17, 'analytics_p17')
anal_p18 = extract_var(j31_p18, 'analytics_p18')
anal_p19 = extract_var(j31_p19, 'analytics_p19')

monograph_p20 = '''
        <article id="rozdzial-77" class="chapter-card">
          <h3>Rozdział LXXVII. Komisja zamkowa W. Imć Pana Blumberga: sprawa winiarska Frugi oraz kradzież klejnotów Księdza Proboszcza (luty–marzec 1745, #476–#480)</h3>
          <p>Na <code>pag. 233–235</code> (#476–#480) odnotowano sprawę <strong>Icka Jarosławskiego</strong> z wdową <strong>Kazimierzową Tokarczykową</strong> o <code>23 zł</code> (#476), protestację <strong>Macieja Baryczka</strong> przeciw <strong>Jakubowi Bieleckiemu</strong> o poszczucie psami (#477) oraz manifestację <strong>Rafała Leyzorowicza</strong> przeciw <strong>Feydzy Saulowej Wigdorowiczowej</strong> o zniewagę w domu wójta <strong>Szymona Marszałka</strong> przy administratorze <strong>Kamińskim</strong> (#477).</p>
          <p>Centralnym wydarzeniem była sesja pod przewodnictwem marszałka sądów komisarskich Zamku Zamoyskiego <strong>W. Imć Pana Blumberga</strong> (#478–#480): rozstrzygnięto spór winiarski <strong>Macieja Frugi</strong> z <strong>Berkiem Markowiczem</strong> (inkwizycja winiarzy, #478) oraz wydano głośny wyrok w sprawie skradzionych przez chłopca klasztornego <code>4 czerwonych złotych</code> i diamentowego krzyżyka <strong>W. Imć Księdza Proboszcza Kraśnickiego</strong> przeciw Żydówkom <strong>Czarnej</strong> i <strong>Itusi</strong> oraz rzeźnikowi <strong>Gorayskiemu</strong> (podpisali własnoręcznie <code>M. S. Kamiński</code> oraz przeor <code>X. J. Pałkowski</code>, #479–#480).</p>
        </article>
        <article id="rozdzial-78" class="chapter-card">
          <h3>Rozdział LXXVIII. Wielki proces Grzymka ze Szubartowskim (40 grzywien i apelacja), dziedzictwo Truskawców i tkacze z Rzeszowa (marzec–kwiecień 1745, #481–#487)</h3>
          <p>Karty <code>pag. 235v–238v</code> (#481–#487) zawierają wyrok w sprawie <strong>Macieja Paździka</strong> pogryzionego przez psy <strong>Jakuba Bieleckiego</strong> (<code>14 zł</code>, #481), wyrok w sprawie <strong>Jana Morela</strong> z <strong>Wojciechem Żakowskim</strong> o chleb i wyzywanie od złodzieja (#481–#482) oraz surowy dekret za nocną zasadzkę pod kościołem parafialnym przeciw młynarzowi <strong>Janowi Szubartowskiemu</strong> (<code>30 grzywien</code> dla <strong>Krzysztofa Grzymka</strong>, <code>10 grzywien</code> sądowi) i jego czeladnikowi <strong>Adamowi</strong> (<code>10 grzywien + 4 grzywny</code>), od którego pozwani apelowali do Sądu Radzieckiego (#482–#483).</p>
          <p>W sprawach majątkowych rozliczono dziedzictwo <strong>Szymona i Mikołaja Truskawców</strong> między <strong>Wojciechem Busiem</strong> a <strong>Maciejem Wilczyńskim</strong> (#484–#485), przyjęto do miasta wędrownych tkaczy z Rzeszowa <strong>Łukasza i Szymona Trzeczowskich</strong> (#486) oraz przeprowadzono intromisję <strong>Marcina Morela</strong> i <strong>Heleny Ruchoniówny</strong> na chałupę po <strong>Benedykcie i Maryannie Strzałkowskich</strong> za Bramą Sandomierską za <code>120 zł</code> spłacone opiekunowi brackiemu <strong>Mikołajowi Biegayowi</strong> (w tym <code>13 zł 28 gr</code> na Bractwo Różańca Świętego, #485–#487).</p>
        </article>
        <article id="rozdzial-79" class="chapter-card">
          <h3>Rozdział LXXIX. Karta z 1713 r., zwada w cechu szewskim Pefsoniaków oraz bójka Kozów na półsznurku (maj 1745, #488–#492)</h3>
          <p>Na <code>pag. 239–241</code> (#488–#492) <strong>Augustyn Piotrowczyk</strong> wygrał spór z <strong>Jędrzejem Przybylskim</strong> na podstawie oryginalnej karty dłużnej z <code>3 czerwca 1713 r.</code> i ekstraktu z <code>1727 r.</code> (#488), <strong>Ewa Starczewna</strong> uzyskała doraźną pomoc <code>5 zł</code> na głodne czasy od <strong>Wojciecha Wilczyńskiego</strong> (#489), a starszy brat <strong>Adam Pefsoniak</strong> złożył manifestację przeciw bratu <strong>Wawrzyńcowi</strong> o zniewagę na sesji cechu szewskiego (#490).</p>
          <p>W tym samym czasie cechmistrze szewscy <strong>Wojciech Potokowicz</strong> i <strong>Michał Grzymek</strong> donieśli o dawnej kradzieży z komory <strong>Maryanny Soleckiej</strong> dokonanej przez braci <strong>Michała i Adama Sołoniaków</strong> (z udziałem <strong>Bartłomieja Zdyba</strong>, #491–#492), a sąd rozstrzygnął gwałtowną bójkę braci <strong>Marcina i Wojciecha Kozów</strong> przy wożeniu nawozu na półsznurek (#491–#492).</p>
        </article>
        <article id="rozdzial-80" class="chapter-card">
          <h3>Rozdział LXXX. Wyrok na szajkę Sołoniaków, kwitacja Konopkówny i atestacja Sądu Pokoju z 1827 r. — zamknięcie woluminu (maj 1745 / 1827 / 1959, #493–#497)</h3>
          <p>Ostatnie karty księgi (<code>pag. 241v–243</code>, #493–#497) zamykają najważniejsze wątki końcowej części tomu: <strong>Krzysztof Grzymek</strong>, <strong>Jan Szubartowski</strong> i <strong>Tomasz Kępka</strong> podpisali wspólną kwitację kończącą wielomiesięczne spory i apelację (#493), sąd wydał ostateczny wyrok na <strong>Michała i Adama Sołoniaków</strong>, <strong>Bartłomieja Zdyba</strong> i <strong>Wawrzyńca Pefsoniaka</strong> za włamanie do komory <strong>Maryanny Soleckiej</strong> i <strong>Agnieszki Furmanowej</strong> (#493–#495), a <strong>Maryanna Konopkówna</strong> z przedmieścia Piasek skwitowała <strong>Mikołaja Nowaczka</strong> z <code>16 zł</code> długu ojcowskiego (#495).</p>
          <p>Tom wieńczy urzędowa atestacja z <code>1827 r.</code> na <code>pag. 243</code> (#496), podpisana przez urzędnika <strong>Dolińskiego</strong> z pieczęcią <strong>Sądu Pokoju Powiatu Kraśnickiego</strong> (z polecenia Trybunału Cywilnego Województwa Lubelskiego z <code>14 lipca 1827 r., Nr 3076</code>), poświadczająca <code>242</code> karty księgi z lat <code>1738–1745</code>, oraz metryka końcowa mikrofilmu nr <code>110364</code> WAP Lublin z <code>22 października 1959 r.</code> (#497).</p>
        </article>
        <article id="aneks-syntetyczny-j31" class="chapter-card">
          <h3>Aneks Badawczy 100% Woluminu: Synteza Kodykologiczna, Ustrojowa i Demograficzna Jednostki 31 (1738–1745)</h3>
          <p>Pełne opracowanie wszystkich <strong>497 skanów</strong> (20 partii badawczych, <code>pag. 1–243</code> oraz metryki mikrofilmu z <code>1959 r.</code>) potwierdza, że <strong>Księga Nr 15</strong> (<em>Dekreta, Manifesta, Wizye, Intromissye y rezygnacye do Bractwa Różańca Świętego 1738–1745</em>) stanowi kompletny przekrój życia prawnego, gospodarczego i społecznego Kraśnika w latach <code>1738–1745</code> (z oblatami dokumentów sięgającymi <code>1657</code>, <code>1698</code>, <code>1713</code>, <code>1717</code> i <code>1720–1736</code>).</p>
          <p>W warstwie genealogicznej (Wariant 2) wyodrębniono <strong>1375 unikalnych profili</strong> osób fizycznych i rodzinnych w <strong>3930 wystąpieniach</strong> (`0` duplikatów, `100%` synchronizacji onomastycznej), dokumentując zarówno elity miejskie (wójtowie, burmistrzowie, ławnicy, cechmistrzowie szewscy i kowalscy), duchowieństwo konwentu kanoników regularnych, administrację Ordynacji Zamoyskiej, społeczność kahału żydowskiego, jak i mieszkańców przedmieść (Piaski, Góry, Podlesie, Zarzecze, Budzyń) oraz okolicznych wsi i miast (Wyżnica, Janów Lubelski, Urzędów, Chodel, Modliborzyce, Bełżyce, Rzeszów).</p>
        </article>'''

analytics_p20 = '''
        <div class="card">
            <div class="card-header"><span>Karta 77 • Skany #476–#480 (II–III 1745)</span><span class="tag">Komisja Blumberga / Krzyżyk Proboszcza</span></div>
            <p><strong>Zakres:</strong> <code>pag. 233–235</code>. Komisja marszałka Blumberga w sporze winiarskim Frugi z Markowiczem oraz wyrok w sprawie skradzionych <code>4 czerwonych zł</code> i diamentowego krzyżyka Proboszcza (podpisy Kamińskiego i przeora Pałkowskiego).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 78 • Skany #481–#487 (III–IV 1745)</span><span class="tag">Apelacja Szubartowskiego / Strzałkowscy</span></div>
            <p><strong>Zakres:</strong> <code>pag. 235v–238v</code>. Dekret na młynarza Szubartowskiego (<code>30 + 10 grzywien</code>) z apelacją do Sądu Radzieckiego, dział Truskawców, przyjęcie tkaczy z Rzeszowa oraz intromisja Morela na chałupę Strzałkowskich (<code>120 zł</code>).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 79 • Skany #488–#492 (V 1745)</span><span class="tag">Karta z 1713 r. / Sprawa Sołoniaków</span></div>
            <p><strong>Zakres:</strong> <code>pag. 239–241</code>. Karta dłużna z <code>3 VI 1713 r.</code>, konflikt braci Pefsoniaków w cechu szewskim, bójka braci Kozów na półsznurku oraz doniesienie cechmistrzów o włamaniu Sołoniaków do komory Soleckiej.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 80 • Skany #493–#497 (V 1745 / 1827 / 1959)</span><span class="tag">100% Woluminu / Atestacja 1827</span></div>
            <p><strong>Zakres:</strong> <code>pag. 241v–243</code> + metryka. Kwitacja Grzymka, Szubartowskiego i Kępki, wyrok na szajkę Sołoniaków i Zdyba, kwitacja M. Konopkówny (<code>16 zł</code>), atestacja Sądu Pokoju z <code>1827 r.</code> oraz metryka mikrofilmu z <code>1959 r.</code></p>
        </div>'''

monograph_html = mono_p1 + mono_p2 + mono_p3 + mono_p4 + mono_p5 + mono_p6 + mono_p7 + mono_p8 + mono_p9 + mono_p10 + mono_p11 + mono_p12 + mono_p13 + mono_p14 + mono_p15 + mono_p16 + mono_p17 + mono_p18 + mono_p19 + monograph_p20
analytics_html = anal_p1 + anal_p2 + anal_p3 + anal_p4 + anal_p5 + anal_p6 + anal_p7 + anal_p8 + anal_p9 + anal_p10 + anal_p11 + anal_p12 + anal_p13 + anal_p14 + anal_p15 + anal_p16 + anal_p17 + anal_p18 + anal_p19 + analytics_p20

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
        "Księga dekretów urzędu wójtowskiego i ławniczego (1738–1745) • Partie 1–20 (100% woluminu • skany 1–497 z 497) • Sygn. 35/40/0/1/31"
    )
    .replace(
        "Rozdziały I–XL (Kompletna Monografia)",
        "Rozdziały I–LXXX (Kompletna Monografia 100%)"
    )
    .replace(
        "<span>👥</span> Baza Genealogiczna &amp; Słownik Nazwisk",
        "<span>👥</span> Baza Genealogiczna & Słownik Nazwisk"
    )
    .replace(
        "Wersja kompletna (248 / 248 skanów, Partie 1–10)",
        "Wersja kompletna (497 / 497 skanów, Partie 1–20)"
    )
    .replace(
        "Archiwum Państwowe w Lublinie • Sygn. 35/40/0/1/28z • Akta miasta Kraśnika (1742–1743)",
        "Archiwum Państwowe w Lublinie • Sygn. 35/40/0/1/31 • Akta miasta Kraśnika (1738–1745)"
    )
    .replace(
        "Partie 1–10: 237 / 237 skanów (100% woluminu: metryki, oprawa, fol. 1r–119v) • AP Lublin • AP Lublin",
        "Partie 1–20: 497 / 497 skanów (100% woluminu: metryki, okładka, pag. 1–243) • AP Lublin"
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

print(f"Wygenerowano krasnik_j31_kompendium_calosc.html (Partie 1-20: {len(main_data)} skanów, {len(gen_data)} profili, {total_mentions} wzmianek).")
