#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 16 Jednostki 31 (skany #1-#400 z 497) — Generator krasnik_j31_kompendium_calosc.html
Generuje pełne kompendium J31 dla Partii 1-16 (400 skanów, 1090 profili genealogicznych, 0 duplikatów).
"""
import json

with open('/home/ubuntu/workspace/Gen/main_data_j31_part16.json', encoding='utf-8') as f:
    main_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/gen_data_j31_part16.json', encoding='utf-8') as f:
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

def extract_var(src, var_name):
    marker = f"{var_name} = '''"
    s = src.index(marker) + len(marker)
    e = src.index("'''", s)
    return src[s:e]

ns = {}
exec(
    j28_src[:j28_src.index("monograph_html = '''")]
    .replace("main_data_j28_part10.json", "main_data_j31_part16.json")
    .replace("gen_data_j28_part10.json", "gen_data_j31_part16.json"),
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

monograph_p16 = '''
        <article id="rozdzial-61" class="chapter-card">
          <h3>Rozdział LXI. Finał sprawy Bartoszkowskiej, spory braci Pefsoniaków i pozwy Ordynata Zamoyskiego (kwiecień–maj 1744, wzm. 1745, #376–#386)</h3>
          <p>Na <code>pag. 183v–188v</code> (#376–#386) zakończono wieloetapowy proces o ćwierć <em>Bartoszkowską</em> między <strong>Augustynem i Maryanną Piaseckimi</strong> a <strong>Janem i Gertrudą Garczyńskimi</strong>: najpierw komplanatorowie (<strong>Mikołaj Biegaj</strong>, <strong>Kazimierz Zdyb</strong>, <strong>Jan Czelej</strong>, <strong>Bartłomiej Rzadkowski</strong>) orzekli spłatę <code>40 zł</code> (#376), następnie otaksowano chałupę (<code>50 zł</code>) i stodołę (<code>35 zł</code>, #377–#378), a ostatecznie sąd skasował ugodę i przyznał Piaseckim grunt po spłacie zabudowań (#380–#381). Zapisano też rozliczenie <strong>Oszyi Moskowicza</strong> z <strong>Balcerem Racimirskim</strong> (<code>74 zł</code> pomniejszone o <code>34 zł</code> za wożenie wody do warów piwa i drogi do Chełma i Zamościa, #381–#382).</p>
          <p>Ważnym epizodem była oblatowana przed Sądami Komisarskimi Zamku Zamoyskiego seria dwóch pozwów <strong>Tomasza Antoniego Ordynata Zamoyskiego</strong> z <code>30 kwietnia 1744 r.</code> w głośnym konflikcie żydowskim między <strong>Józefem Saulowiczem</strong> a <strong>Szymonem Eliaszowiczem</strong> o zdarte z szyi perły z dukatami, korale z rubinami i nocne najście domu (#378–#380, #385–#386).</p>
        </article>
        <article id="rozdzial-62" class="chapter-card">
          <h3>Rozdział LXII. Sukcesja po Tomaszu Tokarzu, ogród Rybakowski i kontrakt Bartoszkowski (maj 1744, wzm. 1745, #386–#391)</h3>
          <p>Na <code>pag. 188v–191</code> (#386–#391) sąd skazał <strong>Kazimierza Ćwiekę</strong> za pobicie braci <strong>Marcina i Jana Ćwieków</strong> (#386) oraz <strong>Pawła Biegaja</strong> za przeoranie miedzy na ćwierci <em>Tyrawskiego</em> (#387), a <strong>Stanisław Wolak</strong> poręczył za osadzonych w więzieniu <strong>Piotra Rodzonka</strong> i Kazimierza Ćwiekę (#387). Równocześnie <strong>Jan Ragan</strong> pokwitował <strong>Jana Jayczyka</strong> z <code>20 zł</code> za ogród <em>Rybakowski</em> (#383–#384, #390), a <strong>Augustyn Piasecki</strong> z <strong>Janem Garczyńskim</strong> zawarli ostateczny kontrakt o ćwierć <em>Bartoszkowską</em> na Piasku (<code>40 zł</code>, #389).</p>
          <p>Kluczową sprawą majątkową był dział spadkowy po <strong>Tomaszu Tokarzu</strong> i jego żonie <strong>Agnieszce</strong> na instancję <strong>Wojciecha i Anny Wilczyńskich</strong> oraz niezamężnej <strong>Ewy</strong> przeciw ojczymowi <strong>Janowi Kępie</strong>: wyceniono grunty (ćwierci <em>Siedziana</em>, <em>Tokarowska</em>, <em>Smokowska</em>) i zabudowania na <code>200–250 zł</code>, wydzielając udziały dla Ewy (<code>50 zł</code>), Wilczyńskich (<code>35 zł</code>), zaginionego na żołnierce brata <strong>Kazimierza</strong> (<code>35 zł</code>), wnuczki po <strong>Wojciechu Czeleju</strong> (<code>20 zł</code>) oraz <code>44 zł 10 gr</code> dożywocia dla ojczyma (#388, #390–#391, #393).</p>
        </article>
        <article id="rozdzial-63" class="chapter-card">
          <h3>Rozdział LXIII. Groźby podpalenia trzech chałup, uderzenie żołnierza i nadania pustych ogródków (maj–czerwiec 1744, #391–#397)</h3>
          <p>Na <code>pag. 191–194</code> (#391–#397) odnotowano spór burmistrza <strong>Grzegorza Pilaszkiewicza</strong> z rezydentem <strong>Franciszkem Potokowiczem</strong> o obelgi i cztery bite szóstaki (#391–#392), ugodę <strong>Szapsy Żydówki</strong> z <strong>Bartłomiejem Rzadkowskim</strong> (#393) oraz intromisję <strong>Pawła i Jadwigi Bieńków</strong> na ćwierć <em>Wójtowską</em> na Piasku kupioną od <strong>Macieja i Maryanny Wilczyńskich</strong> za <code>50 zł</code> (#394).</p>
          <p>Sąd rozpatrzył także sprawę <strong>Antoniego Latoszowicza</strong>, który po pijanemu uderzył w gębę nowozaciągnionego żołnierza (<code>6 grzywien</code> kary łącznie dla żołnierza, cechu i sądu oraz przeprosiny WJM Pana Kapitana, #395), oraz nakazał <strong>Tomaszowi Rachoniowi</strong> z żoną przysięgę oczyszczającą w oskarżeniu <strong>Stanisława Kilianka</strong>, wdowy <strong>Jazdzykowej</strong> (prezentującej skorupę z węglami) i wdowy <strong>Koziukowej</strong> o groźby spalenia trzech chałup przed św. Janem (zeznanie <strong>Zofii Piotrowskiej</strong>, #392, #395–#396). Ponadto nadano puste ogródki miejskie <strong>Janowi Zdybiowi</strong> (po słudze miejskim) oraz <strong>Janowi Kępie</strong> (po zbiegłym bracie <strong>Grzegorzu Kępie</strong>, #397).</p>
        </article>
        <article id="rozdzial-64" class="chapter-card">
          <h3>Rozdział LXIV. Zbicie cechmistrza Potokowicza laską, taksa kontusza cieśli klasztornego i kwatera Kościńskiego (czerwiec 1744, #398–#400)</h3>
          <p>Ostatnie karty partii (<code>pag. 194v–195v</code>, #398–#400) dokumentują ostry incydent przedizbowy, w którym <strong>Antoni Okoń</strong> wyrwał laskę zza pazuchy rezydenta <strong>Franciszka Potokowicza</strong>, pobił nią ławnika i cechmistrza szewskiego <strong>Wojciecha Potokowicza</strong> i poobrywał guziki u żupana ojca (sąd nakazał stawienie świadków spoza cechu, #397–#398). Zapisano też taksę kontusza granatowego za <code>22 zł</code> należącego do cieśli i magistra klasztornego <strong>Kazimierza Radziwita</strong>, zastawionego u <strong>Berka Markowicza</strong> (#398).</p>
          <p>Ponadto <strong>Stanisław Kilianek</strong> protestował przeciw <strong>Mikołajowi Okoniowi</strong> i <strong>Adamowi Pefsoniakowi</strong> o konfuzję po procesji Bożego Ciała (#399), <strong>Zofia Bartoszkowa</strong> z siostrą wygrała zasługi od <strong>Bartłomieja Rzadkowskiego</strong> (#399), a sąd zamknął długi spór między <strong>Janem Jayczykiem</strong> a <strong>Marcinem Zdybem</strong> o kwaterę pola <em>Kościńskiego</em> z chałupą po <strong>Sebastianie Sowie</strong> (kupioną od <strong>Macieja Czeleja</strong>), przyznając kwaterę Jayczykowi za <code>22 zł</code> z rozliczeniem Kilianka (#394, #399–#400).</p>
        </article>'''

analytics_p16 = '''
        <div class="card">
            <div class="card-header"><span>Karta 61 • Skany #376–#386 (IV–V 1744, wzm. 1745)</span><span class="tag">Pozwy Ordynata / Ćwierć Bartoszkowska</span></div>
            <p><strong>Zakres:</strong> <code>pag. 183v–188v</code>. Finał procesu o ćwierć Bartoszkowską, wyrok Oszyi Moskowicza z Balcerem Racimirskim oraz dwa pozwy Ordynata Tomasza Antoniego Zamoyskiego w sporze Saulowicza z Eliaszowiczem.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 62 • Skany #387–#391 (V 1744, wzm. 1745)</span><span class="tag">Dział po Tomaszu Tokarzu / Kontrakt</span></div>
            <p><strong>Zakres:</strong> <code>pag. 189–191</code>. Poręczenia S. Wolaka, kwitacja ogrodu Rybakowskiego (<code>20 zł</code>), kontrakt wieczysty o ćwierć Bartoszkowską oraz taksa i dział majątku po Tomaszu Tokarzu i Agnieszce (<code>200–250 zł</code>).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 63 • Skany #392–#397 (V–VI 1744)</span><span class="tag">Groźby podpalenia / Żołnierz</span></div>
            <p><strong>Zakres:</strong> <code>pag. 191v–194</code>. Inkwizycja i dekret o groźbę spalenia trzech chałup (T. Rachoń vs S. Kilianek i wdowy), wyrok na A. Latoszowicza za uderzenie żołnierza oraz nadania pustych ogródków J. Zdybiowi i J. Kępie.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 64 • Skany #398–#400 (VI 1744)</span><span class="tag">Cieśla klasztorny / Kwatera Kościńskiego</span></div>
            <p><strong>Zakres:</strong> <code>pag. 194v–195v</code>. Pobicie cechmistrza W. Potokowicza jego własną laską przez A. Okonia, taksa kontusza cieśli klasztornego K. Radziwita (<code>22 zł</code>) oraz wyrok o kwaterę pola Kościńskiego (J. Jayczyk vs M. Zdyb).</p>
        </div>'''

monograph_html = mono_p1 + mono_p2 + mono_p3 + mono_p4 + mono_p5 + mono_p6 + mono_p7 + mono_p8 + mono_p9 + mono_p10 + mono_p11 + mono_p12 + mono_p13 + mono_p14 + mono_p15 + monograph_p16
analytics_html = anal_p1 + anal_p2 + anal_p3 + anal_p4 + anal_p5 + anal_p6 + anal_p7 + anal_p8 + anal_p9 + anal_p10 + anal_p11 + anal_p12 + anal_p13 + anal_p14 + anal_p15 + analytics_p16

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
        "Księga dekretów urzędu wójtowskiego i ławniczego (1738–1745) • Partie 1–16 (skany 1–400 z 497) • Sygn. 35/40/0/1/31"
    )
    .replace(
        "Rozdziały I–XL (Kompletna Monografia)",
        "Rozdziały I–LXIV (Partie 1–16)"
    )
    .replace(
        "<span>👥</span> Baza Genealogiczna &amp; Słownik Nazwisk",
        "<span>👥</span> Baza Genealogiczna & Słownik Nazwisk"
    )
    .replace(
        "Wersja kompletna (248 / 248 skanów, Partie 1–10)",
        "Partie 1–16 (400 / 497 skanów)"
    )
    .replace(
        "Archiwum Państwowe w Lublinie • Sygn. 35/40/0/1/28z • Akta miasta Kraśnika (1742–1743)",
        "Archiwum Państwowe w Lublinie • Sygn. 35/40/0/1/31 • Akta miasta Kraśnika (1738–1745)"
    )
    .replace(
        "Partie 1–10: 237 / 237 skanów (100% woluminu: metryki, oprawa, fol. 1r–119v) • AP Lublin • AP Lublin",
        "Partie 1–16: 400 / 497 skanów (metryki, okładka, pag. 1–195v) • AP Lublin"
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

print(f"Wygenerowano krasnik_j31_kompendium_calosc.html (Partie 1-16: {len(main_data)} skanów, {len(gen_data)} profili, {total_mentions} wzmianek).")
