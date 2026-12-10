#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 10 Jednostki 29 (skany #1-#250 z 318) — Generator krasnik_j29_kompendium_calosc.html
w pełnej zgodności z kanonem UI/DOM J40.
"""
import json

with open('/home/ubuntu/workspace/Gen/main_data_j29_part10.json', encoding='utf-8') as f:
    main_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/gen_data_j29_part10.json', encoding='utf-8') as f:
    gen_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/generate_j28_html_part10_authentic.py', encoding='utf-8') as f:
    j28_src = f.read()

ns = {}
exec(j28_src[:j28_src.index("monograph_html = '''")].replace("main_data_j28_part10.json", "main_data_j29_part10.json").replace("gen_data_j28_part10.json", "gen_data_j29_part10.json"), ns)
head_part = ns['head_part'].replace(
    "Jednostka 28 – Liber Electionum Miasta Kraśnika (1708–1768)",
    "Jednostka 29 – Protokół Donacji i Rezygnacji Miasta Kraśnika (1709–1749)"
)

with open('/home/ubuntu/workspace/Gen/generate_j29_html_part1_authentic.py', encoding='utf-8') as f:
    j29_p1_src = f.read()
with open('/home/ubuntu/workspace/Gen/generate_j29_html_part2_authentic.py', encoding='utf-8') as f:
    j29_p2_src = f.read()
with open('/home/ubuntu/workspace/Gen/generate_j29_html_part3_authentic.py', encoding='utf-8') as f:
    j29_p3_src = f.read()
with open('/home/ubuntu/workspace/Gen/generate_j29_html_part4_authentic.py', encoding='utf-8') as f:
    j29_p4_src = f.read()
with open('/home/ubuntu/workspace/Gen/generate_j29_html_part5_authentic.py', encoding='utf-8') as f:
    j29_p5_src = f.read()
with open('/home/ubuntu/workspace/Gen/generate_j29_html_part6_authentic.py', encoding='utf-8') as f:
    j29_p6_src = f.read()
with open('/home/ubuntu/workspace/Gen/generate_j29_html_part7_authentic.py', encoding='utf-8') as f:
    j29_p7_src = f.read()
with open('/home/ubuntu/workspace/Gen/generate_j29_html_part8_authentic.py', encoding='utf-8') as f:
    j29_p8_src = f.read()
with open('/home/ubuntu/workspace/Gen/generate_j29_html_part9_authentic.py', encoding='utf-8') as f:
    j29_p9_src = f.read()

ns_p1, ns_p2, ns_p3, ns_p4, ns_p5, ns_p6, ns_p7, ns_p8, ns_p9 = {}, {}, {}, {}, {}, {}, {}, {}, {}
exec(j29_p1_src[j29_p1_src.index("\nmonograph_html = '''"):j29_p1_src.index("\nmain_data_json = json.dumps")], ns_p1)
exec(j29_p2_src[j29_p2_src.index("\nmonograph_part2 = '''"):j29_p2_src.index("\nmonograph_html = monograph_part1")], ns_p2)
exec(j29_p3_src[j29_p3_src.index("\nmonograph_part3 = '''"):j29_p3_src.index("\nmonograph_html = monograph_prev")], ns_p3)
exec(j29_p4_src[j29_p4_src.index("\nmonograph_part4 = '''"):j29_p4_src.index("\nmonograph_html = monograph_prev")], ns_p4)
exec(j29_p5_src[j29_p5_src.index("\nmonograph_part5 = '''"):j29_p5_src.index("\nmonograph_html = monograph_prev")], ns_p5)
exec(j29_p6_src[j29_p6_src.index("\nmonograph_part6 = '''"):j29_p6_src.index("\nmonograph_html = monograph_prev")], ns_p6)
exec(j29_p7_src[j29_p7_src.index("\nmonograph_part7 = '''"):j29_p7_src.index("\nmonograph_html = monograph_prev")], ns_p7)
exec(j29_p8_src[j29_p8_src.index("\nmonograph_part8 = '''"):j29_p8_src.index("\nmonograph_html = monograph_prev")], ns_p8)
exec(j29_p9_src[j29_p9_src.index("\nmonograph_part9 = '''"):j29_p9_src.index("\nmonograph_html = monograph_prev")], ns_p9)

monograph_prev = (
    ns_p1['monograph_html']
    + ns_p2['monograph_part2']
    + ns_p3['monograph_part3']
    + ns_p4['monograph_part4']
    + ns_p5['monograph_part5']
    + ns_p6['monograph_part6']
    + ns_p7['monograph_part7']
    + ns_p8['monograph_part8']
    + ns_p9['monograph_part9']
)
analytics_prev = (
    ns_p1['analytics_html']
    + ns_p2['analytics_part2']
    + ns_p3['analytics_part3']
    + ns_p4['analytics_part4']
    + ns_p5['analytics_part5']
    + ns_p6['analytics_part6']
    + ns_p7['analytics_part7']
    + ns_p8['analytics_part8']
    + ns_p9['analytics_part9']
)

monograph_part10 = '''
        <article id="rozdzial-37" class="chapter-card">
          <h3>Rozdział XXXVII. Wielki pożar Kraśnika z 3 czerwca 1734 r. oraz sprzedaż ogrodu Foxowskiego (#226–#228)</h3>
          <p>Na <code>fol. 110v–111v</code> (#226–#228) po dokończeniu sprzedaży ogrodu <em>Foxowskiego</em> przez <strong>Agnieszkę Tyrawską</strong>, <strong>Andrzeja Sadowskiego</strong> i <strong>Helenę Tyrawiankę</strong> dla <strong>Stanisława</strong> i <strong>Anny Myśliwców</strong> za <code>70 zł</code> i <code>10</code> kóp (na spłatę podymnego i zastawu <strong>Kazimierza Barankowicza</strong>) wpisano bezcenną kronikę katastrofalnego pożaru Kraśnika z <strong>3 czerwca 1734 r.</strong></p>
          <p>Ogień, który wybuchł przed południem od <strong>Żydówki Jaskowej</strong>, zniszczył oba kościoły: farny (gdzie zachodnia facjata zawaliła oba sklepienia, a w klasztorze spłonęły depozyty szlacheckie, miejskie i chłopskie, stopiły się <code>3</code> dzwony i zegar sygnarki) oraz kościół Matki Bożej Loretańskiej na Podzamczu z parkanem. Spłonęło łącznie <code>77</code> domów katolickich i żydowskich, a obecny w mieście <strong>Pułk Moskiewski Nowotroiecki Dragonii Konnej</strong> dopuścił się rabunków i podpaleń sklepów; zginął też jeden zakonnik konwentu św. Augustyna (#227–#228).</p>
        </article>
        <article id="rozdzial-38" class="chapter-card">
          <h3>Rozdział XXXVIII. Odbudowa dzielnicy żydowskiej i transakcje przy Bramie Lubelskiej (1735–1736, #228–#236)</h3>
          <p>Po pożarze z 1734 r. księga rejestruje intensywny obrót placami i domostwami przy ul. i Bramie Lubelskiej (#228–#236). W <strong>1735 r.</strong> sędziwy <strong>Wigdor Markowicz</strong> skasował dawny zapis z 1730 r. dla zmarłej córki <strong>Szarry</strong> i przekazał plac synowi <strong>Szmulowi</strong> (#228–#230). Następnie wdowa <strong>Maryanna Zoruchowa</strong> z synem <strong>Dawidem</strong> sprzedała plac przy Bramie Lubelskiej braciom <strong>Lewkowi</strong> i <strong>Majerowi Eliaszowiczom</strong> za <code>800 złp</code> (#230–#231), na co ekonom generalny <strong>Samuel Wierzbowski</strong> wydał konsens z korektą wymiarów placu na <code>19 × 42</code> łokcie (#232).</p>
          <p>W <strong>1736 r.</strong> <strong>Majer Eliaszowicz</strong> i <strong>Cypra Hendzlowna</strong> wycofali swój wkład od brata Lewka (#234) i nabyli gotowe domostwo po rodzicach <strong>Zelmana Herckowicza</strong> z rodzeństwem w ul. Lubelskiej (obok cyrulika <strong>Eliasza Pinkwasowicza</strong>) za <code>500 zł</code> gotówki i <code>381 zł 15 gr</code> przejętych długów, czyli łącznie <code>881 zł 15 gr</code> (#235–#236). W międzyczasie wdowiec <strong>Józef Guzowski</strong> sprzedał niwkę <em>Solecką</em> na Podlesiu po zmarłej żonie <strong>Agnieszce</strong> ławnikowi <strong>Józefowi Laszkowiczowi</strong> za <code>45 złp</code> (#232–#233).</p>
        </article>
        <article id="rozdzial-39" class="chapter-card">
          <h3>Rozdział XXXIX. Dyspartyment dziesięciny (1732), akta z 1737 r. i dekret rabinacki (#236–#244)</h3>
          <p>Na <code>fol. 115v–116r</code> (#236–#237) wpisano kopię dyspartymentu <strong>Tomasza Zamoyskiego</strong> z <strong>10 grudnia 1732 r.</strong> na <code>600 zł</code> rocznej dziesięciny dla Scholasterii Sandomierskiej (Kraśnik z Podlesiem <code>50 zł</code>, Piasek i Zarzecze <code>120 zł</code>, Stróża i Słodków <code>180 zł</code>, Suchynia <code>30 zł</code>, Wyżnica i Wyżnianka <code>120 zł</code> oraz <code>100 zł</code> ze Skarbu pańskiego). W <strong>1737 r.</strong> burmistrz <strong>Szymon Marszałek</strong> sprzedał burmistrzowi <strong>Szymonowi Frankiewiczowi</strong> część niwki <em>Buczyńskiej</em> za <code>24 złp</code> (#238, dublet mikrofilmowy #239), a <strong>Jan Fijałkowicz</strong> skwitował Frankiewicza z <code>60 zł</code> zastawu (#240–#241).</p>
          <p>Wyjątkowym zabytkiem sądownictwa autonomicznego jest wpisana na <code>fol. 117v–118r</code> (#241–#242, dublet #243) kopia dekretu rabina <strong>Wulwa Herszkowicza</strong> i Starszych Synagogi Kraśnickiej z <strong>27 grudnia 1737 r.</strong>, nakazującego <strong>Leybie Herszkowiczowi Czapnikowi</strong> przysiąc w bóżnicy na Rodał i płacić wyderkaf (<code>6 zł 10 gr</code> za 2 lata zaległe i <code>3 zł 5 gr</code> rocznie z pustego placu) na rzecz <strong>Bractwa Różańcowego</strong> pod kierunkiem przeora <strong>ks. Józefa Pałkowskiego</strong> (od sumy <code>90 zł</code> z 1719 r.).</p>
        </article>
        <article id="rozdzial-40" class="chapter-card">
          <h3>Rozdział XL. Zapisy brackie, dekret kominowy z 1738 r. oraz transakcje z lat 1739–1740 (#244–#250)</h3>
          <p>W końcowej części Partii 10 (<code>fol. 118v–121r</code>, #244–#250) <strong>Mikołaj Biegaj</strong> oraz bracia <strong>Bartłomiej</strong>, <strong>Marcin</strong> i <strong>Józef Zdybiowie</strong> odnowili wyderkaf <code>3 zł 15 gr</code> rocznie od kapitału <code>50 zł</code> dla Bractwa Różańcowego (#244–#245, dublet #246). Wpisano też wagę miedzi gorzałczanej z Wilkołaza z <strong>29 września 1737 r.</strong> (#245) oraz surowy dekret przeciwpożarowy <strong>Stefana Romana Sawicza</strong> z <strong>3 sierpnia 1738 r.</strong> (#245, #247), nakładający na Żydów grzywny (<code>5</code> i <code>10</code> grzywien) oraz karę <code>50</code> plag za niewyprowadzenie kominów nad dachy i brak wody oraz osęków (z ulgą dla budujących się, m.in. <strong>Jankiela Krawca</strong> i <strong>Judy Berkowicza</strong>).</p>
          <p>Zamykające partię akta z lat <strong>1739–1740</strong> ukazują skutki odbudowy po pożarze 1735 r.: <strong>Reyza z Jakubowiczów</strong> i jej syn <strong>Srynia Moskowicz</strong> odstąpili domostwo z kramem w Rynku <strong>Leybusiowi Zymblowiczowi</strong> za <code>640 zł</code> z przejęciem <code>100 zł</code> wyderkafu (#248–#249), a <strong>Nosyn Moskowicz</strong> rozdzielił trzy nieruchomości (plac <em>Grymuziński</em>, domostwo w ul. Lubelskiej i winiarnię przy łące <em>Pilaszkiewiczowskiej</em>) między <strong>Abrama Moskowicza</strong>, <strong>Berka Majerowicza</strong> i <strong>Nochyma Jołowica [?]</strong> (#250).</p>
        </article>'''

analytics_part10 = '''
        <div class="card">
            <div class="card-header"><span>Karta 37 • Skany #226–#228 (1734)</span><span class="tag">Wielki Pożar 1734</span></div>
            <p><strong>Zakres:</strong> <code>fol. 110v–111v</code>. Relacja kronikarska o pożarze z 3 VI 1734 r. (od Żydówki Jaskowej): spłonęło <code>77</code> domów, kościół farny z klasztorem (zawalone sklepienia, stopione 3 dzwony i zegar) oraz kościół Loretański; rabunki Pułku Nowotroieckiego dragonii moskiewskiej.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 38 • Skany #228–#236 (1735–1736)</span><span class="tag">Odbudowa ul. Lubelskiej</span></div>
            <p><strong>Zakres:</strong> <code>fol. 111v–115v</code>. Kasacja zapisu W. Markowicza (#229), sprzedaż placu Zoruchowej dla braci Eliaszowiczów za <code>800 złp</code> (#230–#232), niwka <em>Solecka</em> J. Guzowskiego (<code>45 złp</code>, #233) oraz kupno domu Herckowiczów przez M. Eliaszowicza za <code>881 zł 15 gr</code> (#235).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 39 • Skany #236–#243 (1732 / 1737)</span><span class="tag">Dekret Rabinacki 1737</span></div>
            <p><strong>Zakres:</strong> <code>fol. 115v–118r</code>. Dyspartyment <code>600 zł</code> dziesięciny T. Zamoyskiego (1732, #237), niwka <em>Buczyńska</em> (<code>24 złp</code>, #238, dublet #239), kwitacja J. Fijałkowicza (<code>60 zł</code>, #240) oraz dekret rabina W. Herszkowicza z 27 XII 1737 r. przeciw L. Herszkowiczowi (#241–#242, dublet #243).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 40 • Skany #244–#250 (1737–1740)</span><span class="tag">Dekret Kominowy 1738</span></div>
            <p><strong>Zakres:</strong> <code>fol. 118v–121r</code>. Zapis bracki Biegaja i Zdybiów (<code>3 zł 15 gr</code>, #244–#245, dublet #246), dekret kominowy S. R. Sawicza z 3 VIII 1738 r. (<code>50</code> plag kary, #247), dom w Rynku L. Zymblowicza (<code>640 zł</code>, #248–#249) oraz rozdział 3 dóbr N. Moskowicza (1740, #250).</p>
        </div>'''

monograph_html = monograph_prev + monograph_part10
analytics_html = analytics_prev + analytics_part10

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
        "AP Lublin • Zespół 35/40/0 • Sygn. 35/40/0/1/29 (dawna sygn. 13 / mikr. 110362) [1709–1749]"
    )
    .replace(
        "Akta Miasta Kraśnika – Liber Electionum Miasta Kraśnika (J28)",
        "Akta Miasta Kraśnika – Protokół Donacji i Rezygnacji (J29)"
    )
    .replace(
        "Liber electionum miasta Kraśnika (1708–1768) • Partie 1–10 (100% woluminu • skany 1–237 z 237) • Sygn. 35/40/0/1/28",
        "[Księga wieczysta wójtowsko-ławnicza] / Protokół Donacji i Rezygnacji (1709–1749) • Partie 1–10 (skany 1–250 z 318) • Sygn. 35/40/0/1/29"
    )
    .replace(
        "Rozdziały I–XL (Kompletna Monografia)",
        "Rozdziały I–XL (Partie 1–10)"
    )
    .replace(
        "Karty 1–40 (Pełna Synteza)",
        "Karty 1–40 (Partie 1–10)"
    )
    .replace(
        "Postęp Indeksacji Jednostki 27",
        "Postęp Indeksacji Jednostki 29"
    )
    .replace(
        "Partie 1–10: 237 / 237 skanów (100% woluminu: metryki, oprawa, fol. 1r–119v) • AP Lublin • AP Lublin",
        "Partie 1–10: 250 / 318 skanów (metryki, oprawa, fol. 1r–121r) • AP Lublin"
    )
    .replace(
        "krasnik_j28_slownik_genealogiczny.csv",
        "krasnik_j29_slownik_genealogiczny.csv"
    )
    .replace(
        "Jednostki 28",
        "Jednostki 29"
    )
    .replace(
        "jednostka/6990228",
        "jednostka/6990239"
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

output_path = '/home/ubuntu/workspace/Gen/krasnik_j29_kompendium_calosc.html'
with open(output_path, 'w', encoding='utf-8') as f:
    f.write(html_out)

print(f"Generated {output_path} successfully ({len(html_out)} bytes).")
