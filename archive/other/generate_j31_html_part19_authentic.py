#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 19 Jednostki 31 (skany #1-#475 z 497) — Generator krasnik_j31_kompendium_calosc.html
Generuje pełne kompendium J31 dla Partii 1-19 (475 skanów, 1313 profili genealogicznych, 0 duplikatów).
"""
import json

with open('/home/ubuntu/workspace/Gen/main_data_j31_part19.json', encoding='utf-8') as f:
    main_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/gen_data_j31_part19.json', encoding='utf-8') as f:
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

def extract_var(src, var_name):
    marker = f"{var_name} = '''"
    s = src.index(marker) + len(marker)
    e = src.index("'''", s)
    return src[s:e]

ns = {}
exec(
    j28_src[:j28_src.index("monograph_html = '''")]
    .replace("main_data_j28_part10.json", "main_data_j31_part19.json")
    .replace("gen_data_j28_part10.json", "gen_data_j31_part19.json"),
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

monograph_p19 = '''
        <article id="rozdzial-73" class="chapter-card">
          <h3>Rozdział LXXIII. Uniwersał Ordynata Zamoyskiego o skórach, libertacja budowlana i taksy zastawów (listopad 1744, #451–#456)</h3>
          <p>Na <code>pag. 221–223</code> (#451–#456, z dubletem mikrofilmu <code>pag. 221v</code> na #452–#453) wpisano <strong>Uniwersał Tomasza Antoniego Ordynata Zamoyskiego</strong> z <code>9 listopada 1744 r.</code> do magistratów miast Ordynacji i synagog żydowskich o oddawanie skór szewcom, garbarzom i rzeźnikom na dyspozycję <strong>Imci Pana Blumdorga</strong> (#451–#453). Odnotowano też 6-niedzielną libertację budowlaną dla <strong>Macieja Piotrowczyka</strong> (#454), pobicie magistra ciesielskiego <strong>Kazimierza Rachwita</strong> przez mularza <strong>Stanisława Glińskiego</strong> w karczmie Szymona Żyda (#454–#455), taksę odzienia u <strong>Białki Lewkowej</strong> (<code>15 zł</code>, #455), spór <strong>Borka Markowicza</strong> z winiarzem <strong>Maciejem Frugą</strong> o żyto do winiarni (#455) oraz dekret <strong>Łukasza Maculona</strong> z <strong>Marcinem Morelem</strong> o rozdarty kożuch przy wyjściu z cechu (#456).</p>
        </article>
        <article id="rozdzial-74" class="chapter-card">
          <h3>Rozdział LXXIV. Sprawy młynarza Szubartowskiego, komplanacja z kowalem Żakowskim i kwitacje po napadzie z Wyżnicy (grudzień 1744, #457–#463)</h3>
          <p>Karty <code>pag. 223v–226v</code> (#457–#463) dokumentują spory o zboże i zaginiony świderek we młynie <strong>Jana Szubartowskiego</strong> (z udziałem <strong>Krzysztofa Grzymka</strong>, <strong>Tomasza Kępy</strong> oraz <strong>Michała i Norberta Szyszków</strong>, #457–#459), komplanację zawartą przez <strong>Wojciecha Żakowskiego kowala</strong> z okaleczoną kuflem żelaznym wdową <strong>Leybusiową Boruchowiczową</strong> (<code>16 zł</code> dla wdowy, <code>6 zł</code> cyrulikowi, <code>5 grzywien</code> Urzędowi, <code>2 grzywny</code> komplanatorom <strong>Antoniemu Sorytkowskiemu</strong>, <strong>Mikołajowi Bieganowi</strong> i <strong>Ickowi Jarosławskiemu</strong>, #458, #460), sprawę <strong>Grzegorza Rycerza</strong> z <strong>Wojciechem Drogą</strong> o owies (#461–#462) oraz kwitację cechmistrza szewskiego janowskiego <strong>Jędrzeja Piaseckiego</strong> i <strong>Jakuba Życia</strong> z odbioru <code>200 zł</code> od administratora wyżnickiego <strong>Marcina Zbystawa</strong> za napaść braci Lazarzów (#462–#463).</p>
        </article>
        <article id="rozdzial-75" class="chapter-card">
          <h3>Rozdział LXXV. Jurament w bożnicy, otwarcie roku 1745 i tragedia Zofii Płagutowej (grudzień 1744 – styczeń 1745, #464–#467)</h3>
          <p>Na <code>pag. 227–228v</code> (#464–#467) <strong>Majer Eliaszowicz</strong> z żoną złożyli <code>29 grudnia 1744 r.</code> przysięgę na rodał w bożnicy przed wójtem <strong>Szymonem Marszałkiem</strong> i plenipotentem <strong>Antonim Choteckim</strong> w sprawie kradzieży u dominikanina <strong>ks. Bobrowskiego</strong> (#464). Pierwsze akty roku <strong>1745</strong> otwierają: kwitacja <strong>Pawła Kowalusa</strong> z Modliborzyc z odbioru <code>210 zł</code> odszkodowania po napadzie na św. Marcin (#464), inkwizycja z instancji wójta Chodla <strong>Stanisława Zarzyckiego</strong> o zakup klaczy od <strong>Kazimierza Modrzyckiego</strong> (#464–#465), kwitacja <strong>Wojciecha Łuczkiewicza</strong> z <strong>Marcinem Morelem</strong> przy staroście lubelskim <strong>Stanisławie Wybranowskim</strong> (#466), dekret <strong>Saula Wigdorowicza</strong> z <strong>Krzysztofem Grzymkiem</strong> o <code>48 zł 1 gr</code> (#466–#467) oraz wstrząsająca manifestacja <strong>Jędrzeja i Zofii Płagutów</strong> przeciw <strong>Joskowi Baranowi</strong> o uderzenie ciężarnej Zofii i śmierć przedwcześnie urodzonego dziecka (przy przeorze <strong>ks. Józefie Falkowskim</strong>, #467).</p>
        </article>
        <article id="rozdzial-76" class="chapter-card">
          <h3>Rozdział LXXVI. Konflikt janowski o 1000 tynfów w karczmie kłodnickiej oraz bójka młynarska u Żyda Sławy (luty 1745, #468–#475)</h3>
          <p>Ostatnie karty partii (<code>pag. 229–232v</code>, #468–#475) przynoszą głośną sprawę mieszczan janowskich (cechmistrz <strong>Mikołaj Pieczek</strong>, <strong>Mateusz Optocik</strong>, <strong>Tomasz Kwiecień</strong>, <strong>Antoni Moskalik</strong>, <strong>Maciej Zysiek</strong>) posądzonych w karczmie kłodnickiej przez <strong>Izraela Leybusiowicza</strong> o kradzież <code>1000 tynfów</code>, zakończoną uroczystą deprekacją Izraela pod wzajemnym wadium <code>50 grzywien</code> (#468–#470) oraz kontrmanifestacją <strong>Eliasza Moskowicza</strong> i <strong>Lei</strong> o pobicie w karczmie (#470). Odnotowano też proces sukcesyjny przybyszów z Urzędowa (<strong>Katarzyna po Wawrzyńcu Kasiu</strong> i <strong>Izydor Stasic</strong> vs <strong>Kazimierz Stolarski</strong>, #471), spory rzeźnika <strong>Jakuba Gorączki</strong> i <strong>Herszka Barana</strong> z kmieciami z Wyżnicy o woły (#471–#472), dekret za dług młynarza bełżyckiego <strong>Stanisława Wilczyńskiego</strong> (#473) oraz wielką inkwizycję o bójce zapustnej w gospodzie Żyda <strong>Sławy</strong> między <strong>Krzysztofem Grzymkiem</strong> a młynarzem podmłyńskim <strong>Janem Szubartowskim</strong> i jego czeladnikiem <strong>Adamem</strong> (#474–#475).</p>
        </article>'''

analytics_p19 = '''
        <div class="card">
            <div class="card-header"><span>Karta 73 • Skany #451–#456 (XI 1744)</span><span class="tag">Uniwersał Ordynata / Libertacja</span></div>
            <p><strong>Zakres:</strong> <code>pag. 221–223</code> (dublet <code>pag. 221v</code>). Uniwersał Tomasza Antoniego Ordynata Zamoyskiego o skórach na dyspozycję Jmci Pana Blumdorga, libertacja M. Piotrowczyka oraz taksa odzienia u Białki Lewkowej.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 74 • Skany #457–#463 (XII 1744)</span><span class="tag">Komplanacja kowala / 200 zł z Wyżnicy</span></div>
            <p><strong>Zakres:</strong> <code>pag. 223v–226v</code>. Spór o świderek we młynie Szubartowskiego, komplanacja W. Żakowskiego z Leybusiową Boruchowiczową (<code>16 zł + 6 zł</code>) oraz kwitacja szewców janowskich z <code>200 zł</code> za napaść Lazarzów.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 75 • Skany #464–#467 (XII 1744 – I 1745)</span><span class="tag">Jurament / Rok 1745 / Chodel</span></div>
            <p><strong>Zakres:</strong> <code>pag. 227–228v</code>. Przysięga w bożnicy Majera Eliaszowicza, przejście na rok <code>1745</code>, kwitacja P. Kowalusa (<code>210 zł</code>), inkwizycja wójta Chodla S. Zarzyckiego oraz manifestacja J. i Z. Płagutów.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 76 • Skany #468–#475 (II 1745)</span><span class="tag">1000 tynfów w Kłodnicy / Bójka u Sławy</span></div>
            <p><strong>Zakres:</strong> <code>pag. 229–232v</code>. Sprawa mieszczan janowskich z I. Leybusiowiczem pod wadium <code>50 grzywien</code>, sukcesja przybyszów z Urzędowa, spory wołowe z Wyżnicy i bójka zapustna u Żyda Sławy.</p>
        </div>'''

monograph_html = mono_p1 + mono_p2 + mono_p3 + mono_p4 + mono_p5 + mono_p6 + mono_p7 + mono_p8 + mono_p9 + mono_p10 + mono_p11 + mono_p12 + mono_p13 + mono_p14 + mono_p15 + mono_p16 + mono_p17 + mono_p18 + monograph_p19
analytics_html = anal_p1 + anal_p2 + anal_p3 + anal_p4 + anal_p5 + anal_p6 + anal_p7 + anal_p8 + anal_p9 + anal_p10 + anal_p11 + anal_p12 + anal_p13 + anal_p14 + anal_p15 + anal_p16 + anal_p17 + anal_p18 + analytics_p19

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
        "Księga dekretów urzędu wójtowskiego i ławniczego (1738–1745) • Partie 1–19 (skany 1–475 z 497) • Sygn. 35/40/0/1/31"
    )
    .replace(
        "Rozdziały I–XL (Kompletna Monografia)",
        "Rozdziały I–LXXVI (Partie 1–19)"
    )
    .replace(
        "<span>👥</span> Baza Genealogiczna &amp; Słownik Nazwisk",
        "<span>👥</span> Baza Genealogiczna & Słownik Nazwisk"
    )
    .replace(
        "Wersja kompletna (248 / 248 skanów, Partie 1–10)",
        "Partie 1–19 (475 / 497 skanów)"
    )
    .replace(
        "Archiwum Państwowe w Lublinie • Sygn. 35/40/0/1/28z • Akta miasta Kraśnika (1742–1743)",
        "Archiwum Państwowe w Lublinie • Sygn. 35/40/0/1/31 • Akta miasta Kraśnika (1738–1745)"
    )
    .replace(
        "Partie 1–10: 237 / 237 skanów (100% woluminu: metryki, oprawa, fol. 1r–119v) • AP Lublin • AP Lublin",
        "Partie 1–19: 475 / 497 skanów (metryki, okładka, pag. 1–232v) • AP Lublin"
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

print(f"Wygenerowano krasnik_j31_kompendium_calosc.html (Partie 1-19: {len(main_data)} skanów, {len(gen_data)} profili, {total_mentions} wzmianek).")
