#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 13 Jednostki 31 (skany #1-#325 z 497) — Generator krasnik_j31_kompendium_calosc.html
Generuje pełne kompendium J31 dla Partii 1-13 (325 skanów, 912 profili genealogicznych, 0 duplikatów).
"""
import json

with open('/home/ubuntu/workspace/Gen/main_data_j31_part13.json', encoding='utf-8') as f:
    main_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/gen_data_j31_part13.json', encoding='utf-8') as f:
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

def extract_var(src, var_name):
    marker = f"{var_name} = '''"
    s = src.index(marker) + len(marker)
    e = src.index("'''", s)
    return src[s:e]

ns = {}
exec(
    j28_src[:j28_src.index("monograph_html = '''")]
    .replace("main_data_j28_part10.json", "main_data_j31_part13.json")
    .replace("gen_data_j28_part10.json", "gen_data_j31_part13.json"),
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

monograph_p13 = '''
        <article id="rozdzial-49" class="chapter-card">
          <h3>Rozdział XLIX. Cesja ćwierci z 1657 r. oraz sprawa oderwania Krucyfiksu w Szpitalu Św. Ducha (1743–1744, wzm. 1657, #301–#306)</h3>
          <p>Na <code>pag. 146–148v</code> (#301–#306) mieszczanie urzędowscy <strong>Jan i Barbara Kondukowie</strong> odstąpili krewnemu <strong>Pawłowi Biegajowi</strong> ćwierć na Zarzeczu trzymaną od <code>1657 r.</code> za konsensem wojewody brzeskiego Samuela Wierzbowskiego (#301). Najdonioślejszą sprawą tej części księgi jest wizja i inkwizycja przeprowadzona na instancję kaznodziei <strong>ks. Józefa Falkowskiego</strong> i prepozyta <strong>ks. Tomasza Banaszowskiego</strong> (przy wójcie <strong>Szymonie Szankiewiczu</strong>, deputacie <strong>Szymonie Marszałku</strong> i administratorze <strong>Macieju Kamińskim</strong>) przeciw Niewiernemu <strong>Herszkowi Oszyiowiczowi</strong> o oderwanie Krucyfiksu ze ściany Szpitala Św. Ducha w 4. niedzielę Adwentu 1743 r. Zeznawali parobczak szpitalny <strong>Maciej Zdyb</strong> i gospodarz szpitalny <strong>Stanisław Bryczek</strong>, a sąd sformułował punkty dowodowe o poczytalność psychiczną obwinionego (#302–#304).</p>
          <p>Karty <code>pag. 148–148v</code> (#305–#306) zawierają również chwilowy przeskok chronologiczny do roku <strong>1744</strong> (pobicie służebnej <strong>Jana Jazdzyka</strong> przez <strong>Łukasza Macała</strong> oraz sprawa <strong>Adama Pefsoniaka</strong> z <strong>Michałem Bratkiem</strong> o zarzut kradzieży pszenicy — <code>5 funtów wosku</code> do ołtarza św. Anny), po czym księga wraca do roku <strong>1743</strong> (#306).</p>
        </article>
        <article id="rozdzial-50" class="chapter-card">
          <h3>Rozdział L. Rzeźnicy lubelscy, spór braci Pefsoniaków i konflikty pastuchów oraz cechu szewskiego (lipiec–sierpień 1743, #307–#316)</h3>
          <p>Na <code>pag. 149–150v</code> (#307–#310) wpisano poręczenie <strong>Pawła Biegaja</strong> za byłą młynarkę kraśnicką <strong>Maryannę Wilczyńską</strong> z Bełżyc (<code>22 zł</code> i 2 skóry dla <strong>Leybusia Ayzykowicza</strong>, #307), proces rzeźników <strong>Dawida, Mośka i Jakuba</strong> przeciw <strong>Antoniemu Tokarczykowi</strong> o cielę z Pańskiego Dzieńca w Lublinie (#307–#308), pobicie talerzem <strong>Macieja Kapuścińskiego</strong> z Urzędowa (#308), skargę o szkodę końską na <em>Suchyńskich półłankach</em> (#309) oraz zaoczny wyrok przeciw burmistrzowi <strong>Adamowi Pefsoniakowi</strong> w sporze z bratem <strong>Michałem</strong> z apelacją do Trybunału Zamoyskiego (#309–#310).</p>
          <p>Kolejne karty (<code>pag. 151–153v</code>, #311–#316) dokumentują wizje szkód <strong>Macieja Frugi</strong>, pobicie pastuchów na wygonie miejskim przez <strong>Józefa Zyskę</strong> i <strong>Wojciecha Ćwiekę</strong> (#312), spór młodszego cechmistrza szewskiego <strong>Michała Grymuzy</strong> z <strong>Piotrem Potokowiczem</strong> o policzki i dług za podszycie (#313–#314) oraz głośną sprawę o dwie gęsi sprzedane Żydowi <strong>Leybusiowi Eliaszowiczowi</strong> przez wdowę <strong>Jędrzejową Zdybiowiczową</strong> i <strong>Kazimierza Słomkowskiego</strong> — komplanację czterech arbitrów (<strong>Józef Godowski</strong>, <strong>Michał Grymuza</strong>, <strong>Antoni Petrykowski</strong>, <strong>Maciej Latoszowicz</strong>) i obrazę sądu przez Adama Pefsoniaka (#314–#316).</p>
        </article>
        <article id="rozdzial-51" class="chapter-card">
          <h3>Rozdział LI. Nocna napaść na eleemozynariusza Bractwa Różańca Św. i powrót do jesieni 1742 r. (wrzesień–październik 1742, #317–#320)</h3>
          <p>Od <code>pag. 154</code> (#317) księga powraca w układzie składek do jesieni <strong>1742 roku</strong>. Głównym wątkiem kart <code>pag. 154–155</code> (#317–#319) jest nocna napaść <strong>Wojciecha Zakowskiego</strong> na eleemozynariusza Bractwa Różańca Św. <strong>Franciszka Jazdzyka</strong> i <strong>Bartłomieja Zdyba</strong> (pokrwawienie kapy brackiej i złamanie laski). Po zaprzysiężeniu Jazdzyka na krucyfiksie sąd skazał Zakowskiego na <code>kamień wosku</code>, <code>5 grzywien</code> Bractwu, <code>5 grzywien</code> Jazdzykowi, <code>5 grzywien</code> sądowi i <code>3 grzywny</code> Zdybowi (#318). Już <code>3 października 1742 r.</code> przeor i promotor <strong>ks. Szymkowski</strong> własnoręcznie pokwitował odbiór grzywien, uwalniając skazanego z więzienia za wstawiennictwem <strong>Szymka Sołtysa Prąskowskiego</strong> (#319).</p>
          <p>W tym samym czasie <strong>Maciej Frug</strong> i Żyd <strong>Jakub Ceralik</strong> protestowali przeciw Zakowskiemu o pomówienie o czary i zniewagi (#317), <strong>Wojciech Grzesek</strong> ścigał <strong>Marcina Ćwieka</strong> o <code>50 snopów</code> jarej pszenicy (#319), a Żyd czapnik <strong>Szloma</strong> uzyskał <code>8 zł</code> odszkodowania od <strong>Jakuba Wojciechowskiego</strong> za krowę stłuczoną w najętym sadku (#320).</p>
        </article>
        <article id="rozdzial-52" class="chapter-card">
          <h3>Rozdział LII. Spór o niwkę Barankowiczowską (wzm. 1726), pobicie Barankowicza i szkody w tatarce (październik 1742, #321–#325)</h3>
          <p>Na <code>pag. 156–157</code> (#321–#323) rozpatrywano proces <strong>Kazimierza Barankowicza</strong> przeciw <strong>Antoniemu i Zofii Tokarczykom</strong> (primo voto Zdybiowej) o niwkę <em>Barankowiczowską</em> obciążoną <code>50 zł</code> długu dla <strong>Cechu Kuśnierskiego</strong> (zapis ojca Jana Barankowicza z <code>1726 r.</code>) i <code>30 zł</code> długu rymarskiego od lat 60; po apelacji do Trybunału Zamoyskiego Barankowicz z żoną <strong>Agnieszką</strong> i córką <strong>Anną Młynarską</strong> sprzedał tę niwkę <strong>Jakubowi Latoszowiczowi</strong> za <code>66 zł</code> (#321–#322).</p>
          <p>Dalsze wpisy z października 1742 r. (<code>pag. 157–158</code>, #323–#325) dokumentują ciężkie pobicie Kazimierza Barankowicza przy kopach i gwałtowne odbicie koni ze szpitala przez <strong>Grzegorza Pilaszkiewicza</strong> (na szkodę organisty <strong>Dominika Frankiewicza</strong>, #323–#324), proces <strong>Pawła Świetlińskiego</strong> z <strong>Augustynem Piaseckim</strong> o <code>9 snopów</code> pszenicy (#324), manifestację sądu przeciw pijanemu <strong>Stanisławowi Kidaczowi</strong> za obrazę urzędu (#325) oraz dekret <strong>Augustyna Piotrowczyka</strong> przeciw pastuchowi <strong>Sebastianowi Kozaczkowi</strong> o spasienie tatarki (#325).</p>
        </article>'''

analytics_p13 = '''
        <div class="card">
            <div class="card-header"><span>Karta 49 • Skany #301–#306 (1743–1744, wzm. 1657)</span><span class="tag">Krucyfiks / Szpital Św. Ducha</span></div>
            <p><strong>Zakres:</strong> <code>pag. 146–148v</code>. Cesja ćwierci Kondukowskiej z <code>1657 r.</code> dla P. Biegaja, śledztwo o oderwanie Krucyfiksu ze ściany Szpitala Św. Ducha przez Herszka Oszyiowicza z pytaniami o jego poczytalność oraz przemieszane wpisy z <code>1744 r.</code> i <code>1743 r.</code></p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 50 • Skany #307–#316 (1743)</span><span class="tag">Rzeźnicy / Pefsoniakowie / Cech szewski</span></div>
            <p><strong>Zakres:</strong> <code>pag. 149–153v</code>. Poręczenie za młynarkę M. Wilczyńską (<code>22 zł</code>), proces rzeźników lubelskich, skazanie zaoczne burmistrza A. Pefsoniaka, wyrok w cechu szewskim (M. Grymuza vs P. Potokowicz) oraz komplanacja w sprawie dwóch gęsi.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 51 • Skany #317–#320 (1742)</span><span class="tag">Bractwo Różańca Św. / Ks. Szymkowski</span></div>
            <p><strong>Zakres:</strong> <code>pag. 154–155v</code>. Powrót do jesieni 1742 r.: dekret o napaść nocną W. Zakowskiego na eleemozynariusza F. Jazdzyka (<code>kamień wosku</code> i grzywny), własnoręczna kwitacja przeora ks. Szymkowskiego, zarzuty czarów oraz sprawa krowy czapnika Szlomy (<code>8 zł</code>).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 52 • Skany #321–#325 (1742, wzm. 1726)</span><span class="tag">Niwka Barankowiczowska / Obraza sądu</span></div>
            <p><strong>Zakres:</strong> <code>pag. 156–158</code>. Proces o niwkę Barankowiczowską z zapisem z <code>1726 r.</code> i donacją dla J. Latoszowicza (<code>66 zł</code>), pobicie K. Barankowicza przez G. Pilaszkiewicza, sprawa organisty D. Frankiewicza oraz obraza sądu przez pijanego S. Kidacza.</p>
        </div>'''

monograph_html = mono_p1 + mono_p2 + mono_p3 + mono_p4 + mono_p5 + mono_p6 + mono_p7 + mono_p8 + mono_p9 + mono_p10 + mono_p11 + mono_p12 + monograph_p13
analytics_html = anal_p1 + anal_p2 + anal_p3 + anal_p4 + anal_p5 + anal_p6 + anal_p7 + anal_p8 + anal_p9 + anal_p10 + anal_p11 + anal_p12 + analytics_p13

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
        "Księga dekretów urzędu wójtowskiego i ławniczego (1738–1745) • Partie 1–13 (skany 1–325 z 497) • Sygn. 35/40/0/1/31"
    )
    .replace(
        "Rozdziały I–XL (Kompletna Monografia)",
        "Rozdziały I–LII (Partie 1–13)"
    )
    .replace(
        "<span>👥</span> Baza Genealogiczna &amp; Słownik Nazwisk",
        "<span>👥</span> Baza Genealogiczna & Słownik Nazwisk"
    )
    .replace(
        "Wersja kompletna (248 / 248 skanów, Partie 1–10)",
        "Partie 1–13 (325 / 497 skanów)"
    )
    .replace(
        "Archiwum Państwowe w Lublinie • Sygn. 35/40/0/1/28z • Akta miasta Kraśnika (1742–1743)",
        "Archiwum Państwowe w Lublinie • Sygn. 35/40/0/1/31 • Akta miasta Kraśnika (1738–1745)"
    )
    .replace(
        "Partie 1–10: 237 / 237 skanów (100% woluminu: metryki, oprawa, fol. 1r–119v) • AP Lublin • AP Lublin",
        "Partie 1–13: 325 / 497 skanów (metryki, okładka, pag. 1–158) • AP Lublin"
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

print(f"Wygenerowano krasnik_j31_kompendium_calosc.html (Partie 1-13: {len(main_data)} skanów, {len(gen_data)} profili, {total_mentions} wzmianek).")
