#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 10 Jednostki 31 (skany #1-#250 z 497) — Generator krasnik_j31_kompendium_calosc.html
Generuje pełne kompendium J31 dla Partii 1-10 (250 skanów, 706 profili genealogicznych, 0 duplikatów).
"""
import json

with open('/home/ubuntu/workspace/Gen/main_data_j31_part10.json', encoding='utf-8') as f:
    main_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/gen_data_j31_part10.json', encoding='utf-8') as f:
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

def extract_var(src, var_name):
    marker = f"{var_name} = '''"
    s = src.index(marker) + len(marker)
    e = src.index("'''", s)
    return src[s:e]

ns = {}
exec(
    j28_src[:j28_src.index("monograph_html = '''")]
    .replace("main_data_j28_part10.json", "main_data_j31_part10.json")
    .replace("gen_data_j28_part10.json", "gen_data_j31_part10.json"),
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

anal_p1 = extract_var(j31_p1, 'analytics_html')
anal_p2 = extract_var(j31_p2, 'analytics_p2')
anal_p3 = extract_var(j31_p3, 'analytics_p3')
anal_p4 = extract_var(j31_p4, 'analytics_p4')
anal_p5 = extract_var(j31_p5, 'analytics_p5')
anal_p6 = extract_var(j31_p6, 'analytics_p6')
anal_p7 = extract_var(j31_p7, 'analytics_p7')
anal_p8 = extract_var(j31_p8, 'analytics_p8')
anal_p9 = extract_var(j31_p9, 'analytics_p9')

monograph_p10 = '''
        <article id="rozdzial-37" class="chapter-card">
          <h3>Rozdział XXXVII. Wielki Post 1742: oblata pozwu ordynackiego, przysięgi na rodale i intromisja na Podlesiu (luty–marzec 1742, wzm. 1735, #226–#232)</h3>
          <p>Na <code>pag. 111–114</code> (#226–#232) zapisano serię spraw z początku Wielkiego Postu 1742 r., otwartą obdukcją <strong>Wawrzyńca Sołoniaka</strong> pobitego przez braci <strong>Wojciecha i Łukasza Potokowiczów</strong> oraz dekretami na rzecz rzeźnika <strong>Jakuba Gorayskiego</strong> przeciw <strong>Piotrowi Potokowiczowi</strong> (<code>26 zł</code>) i <strong>Janowi Bogucie</strong> (<code>5 zł</code>, #226). Na <code>pag. 112</code> (#228) woźny <strong>Andrzej Surowiak</strong> oblatował pozew <strong>Tomasza Antoniego Zamoyskiego</strong> ordynata na Zamościu do Sądów Kommissarskich Zamku Zamoyskiego przeciw kupcowi kraśnickiemu <strong>Oszai Moskowiczowi</strong> na instancję braci <strong>Tomasza i Ludwika Kochowskich</strong> o argenterię zastawioną przez ich ojca Antoniego Kochowskiego łowczego podolskiego.</p>
          <p>Ważny wątek stanowią dwie przysięgi w bożnicy na rodale: w sprawie <strong>Marki Jozefowicza</strong> przeciw <strong>Marcinowi Ćwiece</strong> (<code>14 zł 9 gr</code>, #227) oraz spór winiarski <strong>Leybusia Boruchowicza</strong> z <strong>Grzegorzem Kępką</strong> rozstrzygnięty po opinii dwóch biegłych winiarzy (katolika i Żyda, #231–#232). Rozstrzygnięto też sprawę kwatery pola <em>Pilachowskiej</em> po <strong>Maryannie Raganowej</strong> na rzecz <strong>Wawrzyńca Jeża</strong> (spłata <code>10 zł</code> dla <strong>Reginy Gajowczykowej</strong> z Budzynia i <strong>Zofii Jazdzykowej</strong>, #227, #229), zaś <strong>Andrzej Jankowicz</strong>, <strong>Stanisław Janczyk</strong> i ich krewni sprzedali ogródek i sadek <em>Iwasowiczowski</em> na Podlesiu za <code>40 zł</code> (#230–#231).</p>
        </article>
        <article id="rozdzial-38" class="chapter-card">
          <h3>Rozdział XXXVIII. Finał sporu braci Troyczaków, podrzucenie dziecka w Urzędowie i genealogia Kostków-Starobratów (marzec 1742, #233–#241)</h3>
          <p>Karty <code>pag. 114v–118v</code> (#233–#241) otwiera kwitacja <strong>Antoniego Janickiego</strong> z <strong>Szymonem Eliaszowiczem</strong> z zastawu korali skradzionych podczas pożaru miasta i odkupionych z dekretu Starszych Synagogi (#233). Następuje dramatyczna kulminacja sporu spadkowego braci <strong>Wojciecha i Józefa Troyczaków</strong> po <strong>Jakubie Zyśku</strong>: wybrani komplanatorowie (<strong>Stanisław Kilianek</strong>, <strong>Augustyn Piotrowczyk</strong>, <strong>Bartłomiej Rzadkowski</strong>, <strong>Antoni Tokarczyk</strong>) oraz <strong>Maciej Fruga</strong> zostali znieważeni przez Wojciecha stojącego na stole przy krucyfiksie (#234). Sąd dokonał szczegółowego działu inwentarza (<code>172 zł</code> sprzedaży bydła i koni, kwatery przy miedzy Bartoszkowskiej, dług <code>30 zł</code> dla Bractwa Różańcowego) i skazał Wojciecha na <code>6 grzywien</code> dla Kaplicy Różańca Św., <code>4 grzywny</code> sądowi i <code>4 niedziele</code> za kłodą (#234–#236).</p>
          <p>Na <code>pag. 116–116v</code> (#236–#237) sąd rozpatrzył sprawę <strong>Zofii Rymarzówny</strong>, która podrzuciła dziecko w Urzędowie (<code>3 zł</code> dla mieszczanina urzędowskiego, którego żona karmiła dziecko przez trzy niedziele), zaś na <code>pag. 117v–118</code> (#239–#240) zapisano niezwykle cenne zeznanie genealogiczne o braciach <strong>Wojciechu i Szymonie Kostkach</strong> przezwanych <strong>Starobratami</strong> i ich potomstwie na Zarzeczu i w Skokowie (spór <strong>Mikołaja Nowaczka</strong> i <strong>Anny</strong> z <strong>Janem Czołejem</strong>). Partię zamyka dekret obyczajowy przeciw <strong>Annie Banczonce</strong> pasierbicy Wawrzyńca Jazdzyka (#241).</p>
        </article>
        <article id="rozdzial-39" class="chapter-card">
          <h3>Rozdział XXXIX. Wiosna 1742: kompromis Zdybiów na Górach, kwitacje pospólstwa i wyrok na Katarzynę Jajczykową (kwiecień–maj 1742, wzm. 1743, #242–#246)</h3>
          <p>Na <code>pag. 119–120v</code> (#242–#246) odnotowano manifestację ławnika <strong>Jana Morela</strong> przeciw braciom <strong>Janowi i Antoniemu Okoniom</strong> o najście na dom i duszenie (#242) oraz wieczysty kompromis między braćmi <strong>Bartłomiejem i Marcinem Zdybiami</strong> a <strong>Antonim i Zofią Tokarczykami</strong> o ćwierć pola <em>Zdybiowską</em> na Przedmieściu Górach z chałupą, stodołą i olejarnią (spłata po <code>11–12 zł</code> i dodatkowo <code>20 zł</code> na Trzech Króli <code>1743 r.</code>, #242–#243).</p>
          <p>Na <code>pag. 120</code> (#244) wpisano trzy zbiorcze kwitacje długów pospólstwa kraśnickiego z <code>6 kwietnia 1742 r.</code> wystawione przez <strong>Abcę Arendarza</strong> (<code>75 zł</code> i <code>40 zł</code>, kwitując też Pinkwasa Dawidowicza), <strong>Eliasza Moskowicza</strong> (<code>24 zł</code> i <code>5 zł</code>) oraz <strong>Szachnę Moskowicza</strong>. Surowy dekret obyczajowy z <code>pag. 120v</code> (#245, dublet mikrofilmu #246) skazał <strong>Katarzynę Jajczykową</strong> na chłostę po sto rózg na rynku i leżenie krzyżem podczas prymarii w różańcu, a jej męża <strong>Jana Jajczyka</strong> na grzywny i trzy dni za kłodą; poniżej zapisano zastaw niwki <em>Kępińskiej</em> przez <strong>Marcina i Zofię Ćwieków</strong> dla <strong>Bartłomieja i Maryanny Rzadkowskich</strong> za <code>40 zł</code>.</p>
        </article>
        <article id="rozdzial-40" class="chapter-card">
          <h3>Rozdział XL. Lato 1742: intromisje na Podlesiu i podwału oraz napaść na drodze do Blinowa (maj–czerwiec 1742, #247–#250)</h3>
          <p>Ostatnie karty partii (<code>pag. 121–122v</code>, #247–#250) przynoszą dwie intromisje miejskie: ćwierci <em>Smorzyńskiej</em> na Przedmieściu Podlesiu sprzedanej przez wdowę <strong>Ewę Potokowiczową</strong> małżonkom <strong>Mikołajowi i Maryannie Kawkom</strong> za <code>32 zł</code> (#247) oraz chałupy <em>Żołybiowskiej</em> z ogrodem za Bramą Lubelską na podwalu sprzedanej przez <strong>Mikołaja Okonia</strong> i <strong>Agnieszkę z Adamów</strong> na rzecz <strong>Jakuba i Maryanny Wojciechowskich</strong> za <code>100 zł</code> (z potwierdzeniem odbioru drugiej raty <code>40 zł</code> na św. Michała, #248–#249).</p>
          <p>Ponadto <strong>Saul Wigdorowicz</strong> prowadził spór z <strong>Tomaszem Młynarczykiem</strong> i <strong>Bartłomiejem Rzadkowskim</strong> zakończony przysięgą w bożnicy na rodale (#247), <strong>Andrzej Przybylski</strong> spłacał zastaw roli <em>Jasiewiczowskiej</em> u <strong>Augustyna Piotrowczyka</strong> (#248), zaś w sobotę po Bożym Ciele obdukowano ciężko pobitego kijmi pod Blinowem (na niwie <em>Karpiecze</em>) chłopa <strong>Mateusza Proszka</strong> przez trzech mieszkańców Blinowa i <strong>Sebastiana Piwkę</strong> z Sulowa (#250). Wpis zamyka protestacja <strong>Franciszkowej Potokowiczowej</strong> przeciw <strong>Grzegorzowej Pilaszkiewiczowej</strong> o pomówienie o podpalenie miasta oraz początek sprawy <strong>Samsona Majerowicza</strong> przeciw <strong>Franciszkowi Barankowiczowi</strong> (#250).</p>
        </article>'''

analytics_p10 = '''
        <div class="card">
            <div class="card-header"><span>Karta 37 • Skany #226–#232 (1742)</span><span class="tag">Zamek Zamoyski / Rodał</span></div>
            <p><strong>Zakres:</strong> <code>pag. 111–114</code>. Oblata pozwu ordynata T. A. Zamoyskiego przeciw O. Moskowiczowi o argenterię A. Kochowskiego, przysięgi w bożnicy na rodale (M. Jozefowicz, L. Boruchowicz) oraz ekspertyza dwóch biegłych winiarzy.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 38 • Skany #233–#241 (1742)</span><span class="tag">Kostkowie-Starobratowie / Troyczakowie</span></div>
            <p><strong>Zakres:</strong> <code>pag. 114v–118v</code>. Szczegółowy dział spadkowy braci Troyczaków (<code>172 zł</code> inwentarza), sprawa dziecka podrzuconego w Urzędowie oraz pełna genealogia rodu <strong>Kostków-Starobratów</strong> z Zarzecza i Skokowa.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 39 • Skany #242–#246 (1742)</span><span class="tag">Zdybiowie / Pospólstwo / Dublet 120v</span></div>
            <p><strong>Zakres:</strong> <code>pag. 119–120v</code> (z dubletem #246). Wieczysty kompromis Zdybiów i Tokarczyków na Górach, trzy kwitacje pospólstwa dla Abcy Arendarza, Eliasza i Szachny Moskowiczów oraz dekret obyczajowy na K. Jajczykową.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 40 • Skany #247–#250 (1742)</span><span class="tag">Brama Lubelska / Blinów</span></div>
            <p><strong>Zakres:</strong> <code>pag. 121–122v</code>. Intromisje ćwierci Smorzyńskiej (<code>32 zł</code>) i chałupy Żołybiowskiej za Bramą Lubelską (<code>100 zł</code>), sprawa S. Wigdorowicza na rodale oraz obdukcja M. Proszka pobitego na niwie Karpiecze.</p>
        </div>'''

monograph_html = mono_p1 + mono_p2 + mono_p3 + mono_p4 + mono_p5 + mono_p6 + mono_p7 + mono_p8 + mono_p9 + monograph_p10
analytics_html = anal_p1 + anal_p2 + anal_p3 + anal_p4 + anal_p5 + anal_p6 + anal_p7 + anal_p8 + anal_p9 + analytics_p10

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
        "Księga dekretów urzędu wójtowskiego i ławniczego (1738–1745) • Partie 1–10 (skany 1–250 z 497) • Sygn. 35/40/0/1/31"
    )
    .replace(
        "Rozdziały I–XL (Kompletna Monografia)",
        "Rozdziały I–XL (Partie 1–10)"
    )
    .replace(
        "<span>👥</span> Baza Genealogiczna &amp; Słownik Nazwisk",
        "<span>👥</span> Baza Genealogiczna & Słownik Nazwisk"
    )
    .replace(
        "Wersja kompletna (248 / 248 skanów, Partie 1–10)",
        "Partie 1–10 (250 / 497 skanów)"
    )
    .replace(
        "Archiwum Państwowe w Lublinie • Sygn. 35/40/0/1/28z • Akta miasta Kraśnika (1742–1743)",
        "Archiwum Państwowe w Lublinie • Sygn. 35/40/0/1/31 • Akta miasta Kraśnika (1738–1745)"
    )
    .replace(
        "Partie 1–10: 237 / 237 skanów (100% woluminu: metryki, oprawa, fol. 1r–119v) • AP Lublin • AP Lublin",
        "Partie 1–10: 250 / 497 skanów (metryki, okładka, pag. 1–122v) • AP Lublin"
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

print(f"Wygenerowano krasnik_j31_kompendium_calosc.html (Partie 1-10: {len(main_data)} skanów, {len(gen_data)} profili, {total_mentions} wzmianek).")
