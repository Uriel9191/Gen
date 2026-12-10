#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 7 Jednostki 29 (skany #1-#175 z 318) — Generator krasnik_j29_kompendium_calosc.html
w pełnej zgodności z kanonem UI/DOM J40.
"""
import json

with open('/home/ubuntu/workspace/Gen/main_data_j29_part7.json', encoding='utf-8') as f:
    main_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/gen_data_j29_part7.json', encoding='utf-8') as f:
    gen_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/generate_j28_html_part10_authentic.py', encoding='utf-8') as f:
    j28_src = f.read()

ns = {}
exec(j28_src[:j28_src.index("monograph_html = '''")].replace("main_data_j28_part10.json", "main_data_j29_part7.json").replace("gen_data_j28_part10.json", "gen_data_j29_part7.json"), ns)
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

ns_p1, ns_p2, ns_p3, ns_p4, ns_p5, ns_p6 = {}, {}, {}, {}, {}, {}
exec(j29_p1_src[j29_p1_src.index("\nmonograph_html = '''"):j29_p1_src.index("\nmain_data_json = json.dumps")], ns_p1)
exec(j29_p2_src[j29_p2_src.index("\nmonograph_part2 = '''"):j29_p2_src.index("\nmonograph_html = monograph_part1")], ns_p2)
exec(j29_p3_src[j29_p3_src.index("\nmonograph_part3 = '''"):j29_p3_src.index("\nmonograph_html = monograph_prev")], ns_p3)
exec(j29_p4_src[j29_p4_src.index("\nmonograph_part4 = '''"):j29_p4_src.index("\nmonograph_html = monograph_prev")], ns_p4)
exec(j29_p5_src[j29_p5_src.index("\nmonograph_part5 = '''"):j29_p5_src.index("\nmonograph_html = monograph_prev")], ns_p5)
exec(j29_p6_src[j29_p6_src.index("\nmonograph_part6 = '''"):j29_p6_src.index("\nmonograph_html = monograph_prev")], ns_p6)

monograph_prev = (
    ns_p1['monograph_html']
    + ns_p2['monograph_part2']
    + ns_p3['monograph_part3']
    + ns_p4['monograph_part4']
    + ns_p5['monograph_part5']
    + ns_p6['monograph_part6']
)
analytics_prev = (
    ns_p1['analytics_html']
    + ns_p2['analytics_part2']
    + ns_p3['analytics_part3']
    + ns_p4['analytics_part4']
    + ns_p5['analytics_part5']
    + ns_p6['analytics_part6']
)

monograph_part7 = '''
        <article id="rozdzial-25" class="chapter-card">
          <h3>Rozdział XXV. Dział przy Bramie Lubelskiej, komplanacja Grzymałowskiego i wpisy z 1734–1741 r. (#151–#157)</h3>
          <p>Na <code>fol. 73v–76v</code> (#151–#157) dokończono podział spalonego domostwa przy Bramie Lubelskiej między <strong>Leybusem Ayzykowiczem</strong> a szwagrem <strong>Oszyją Moszkowicem</strong> (izba wielka, kuchnia murowana, sklepy podziemne i plac na browar vs trzy nisze, dwa sklepy górne z kramniczką i izba przy wrotach) oraz odnotowano komplanację przed Trybunałem Zamoyskim z <strong>Andrzejem Grzymałowskim</strong> mieszczaninem janowskim (#151–#153).</p>
          <p>W tej części księgi wpisano także akty późniejsze z <strong>1734 r.</strong>: sprzedaż dwóch ławek w Bóżnicy Kraśnickiej przez wdowę <strong>Letę Tobiaszównę</strong> dla <strong>Leybusia Wulwowicza</strong> i <strong>Diny Peysakówny</strong> (#153–#154) oraz sprzedaż domku pod murem przez <strong>Chaję Juszkównę</strong> wdowie <strong>Rozi Chaimowej</strong> za <code>130 zł</code> (#155–#156), uzupełnioną aprobatą kompromisu między <strong>Haimem</strong> a <strong>Nosonem</strong> przez komisarza <strong>I. A. Blumberga</strong> z <strong>21 kwietnia 1741 r.</strong> (#156). Na <code>fol. 76v</code> (#157) rajca <strong>Maciej Ruczyński</strong> sprzedał domek za Bramą Lubelską <strong>Matyjaszowi Latoszewiczowi</strong> za <code>94 zł</code>.</p>
        </article>
        <article id="rozdzial-26" class="chapter-card">
          <h3>Rozdział XXVI. Spis demograficzny 1731 r., pogłówne i przekazanie domu Maiewskiego na Ratusz (#158–#160)</h3>
          <p>Karty <code>fol. 77r–78r</code> (#158–#160) zawierają bezcenny dla historii społecznej Kraśnika dekret komisarza <strong>Samuela Wierzbowskiego</strong> z <strong>listopada 1731 r.</strong> Po rozstrzygnięciu sporu <strong>Chai Toruchowej</strong> z <strong>Oszyją Moszkowicem</strong> (dopłata <code>97 zł 20 gr</code>, #158–#159) komisarz rozliczył podatek pogłówniany na taryfę 1676 r. (<code>511 zł 4 gr 12 den.</code> na ratę).</p>
          <p>Z regestrów wynika, że w mieście i na przedmieściach mieszkało wówczas <strong>201 gospodarzy katolickich</strong> oraz <strong>126 Żydów</strong>; mimo przewagi liczebnej katolików Synagoga Kraśnicka została zobowiązana do opłaty pogłównego <em>per medium</em> (po połowie) oraz wystawiania <code>30</code> ludzi do szarwarków młynarskich. Ponadto rozporządzeniem z <strong>23 listopada 1731 r.</strong> (#160) Ordynat <strong>Michał Zdzisław Zamoyski</strong> przekazał dom <strong>Gabryela Maiewskiego</strong> w Rynku na nowy <strong>Ratusz Kraśnicki</strong> (z dopłatą <code>50 zł</code> od Synagogi), nadając w zamian <strong>Herszkowi Eliaszowicowi</strong> dawne domostwo ratuszne.</p>
        </article>
        <article id="rozdzial-27" class="chapter-card">
          <h3>Rozdział XXVII. Testament Jakuba Zyski (1731) i spory o miejsca w Bóżnicy Kraśnickiej (#161–#167)</h3>
          <p>Na <code>fol. 78v–81v</code> (#161–#167) zapisano obszerny testament sławetnego <strong>Jakuba Zyski</strong> z <strong>20 lutego 1731 r.</strong> (#161–#163), w którym testator zabezpieczył dożywocie żony <strong>Agnieszki z Troyczaków</strong> na ćwierci roli, domostwie i stodole, a sukcesję po swojej i żony śmierci przekazał dwojgu dzieciom wychowanym po jej bracie <strong>Wojciechu Troyczaku</strong>. Na <code>fol. 79v–80r</code> (#163–#164) dokonano uroczystej intromisji <strong>Hercka Eliaszowica</strong> i <strong>Basi Lewkowiczówny</strong> do domostwa za Ratuszem przy ulicy do fary.</p>
          <p>Dalsze karty (#164–#167) dotyczą własności ławek synagogalnych i sporów rodzinnych: <strong>Leybus Ayzykowicz</strong> skwitował <strong>Sarę Wigdorowiczównę</strong> z pretensji do dwóch miejsc sprzedanych w 1709 r. <strong>Lewkowi Białemu</strong> (#164–#166), a w <strong>1732 r.</strong> oblatowano przetłumaczony z hebrajskiego kompromis między szwagrami <strong>Wulfem Mendlowiczem</strong> a wdową <strong>Maryanką Szymonową</strong> i jej synem <strong>Moszkiem</strong> (pogodzonych przez mediatora <strong>Pinkwasa Szmulowicza</strong>, #166–#168).</p>
        </article>
        <article id="rozdzial-28" class="chapter-card">
          <h3>Rozdział XXVIII. Donacje bóżnicze, konsensy 1732 r. i zamiana ławek przy ołtarzu (#168–#175)</h3>
          <p>Zwieńczenie Partii 7 (<code>fol. 82r–85v</code>, #168–#175) obejmuje serię aktów z <strong>1732 r.</strong>: <strong>Berek Moskowicz</strong> i <strong>Rochla Faywłowiczówna</strong> potwierdzili zięciowi <strong>Moyżeszowi Abramowiczowi</strong> i córce <strong>Sarze</strong> donację miejsc w Bóżnicy za <code>500 zł</code> nakładów (#168–#169), a <strong>Mosiek Ickowicz</strong>, <strong>Zelman Leybowicz</strong> i <strong>Marek Iłotowicz</strong> aprobowali sprzedaż dwóch ławek po <strong>Szmulu Moszkowiczu</strong> arendarzowi stróskiemu <strong>Moszkowi Eliaszowicowi</strong> i <strong>Hodyśce Wulwównej</strong> (#170–#171).</p>
          <p>Odnotowano również rezygnację ogródka przy murze przez wdowę <strong>Reginę Kaczorkowiczównę</strong> dla <strong>Hercka Eliaszowica</strong> (<code>15 zł</code>, #171–#172), sprzedaż domku <strong>Izraela Noszyna</strong> dla <strong>Eliasza Moszkowica</strong> (<code>260 zł</code>, #172–#173), sprzedaż ogrodu wdowy <strong>Jaroszewej Chudzikowej</strong> za dług żyta dla <strong>Oszyi Moszkowica</strong> (<code>30 zł</code>, #174–#175) oraz zamianę ławek w szkole męskiej i białogłowskiej między braćmi <strong>Perecem</strong> i <strong>Leybusiem Boruchowiczami</strong> a <strong>Oszyją Moszkowicem</strong> (#175).</p>
        </article>'''

analytics_part7 = '''
        <div class="card">
            <div class="card-header"><span>Karta 25 • Skany #151–#157 (1731–1741)</span><span class="tag">Dział / Bóżnica</span></div>
            <p><strong>Zakres:</strong> <code>fol. 73v–76v</code>. Podział domostwa przy Bramie Lubelskiej (Leybus Ayzykowicz i Oszyja Moszkowic) i komplanacja A. Grzymałowskiego (#151–#153), sprzedaż ławek Lety Tobiaszówny (#153–#154) oraz domek Rozi Chaimowej pod murem z aprobatą z 1741 r. (#155–#156).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 26 • Skany #158–#160 (1731)</span><span class="tag">201 Katolików / Ratusz</span></div>
            <p><strong>Zakres:</strong> <code>fol. 77r–78r</code>. Dekret Samuela Wierzbowskiego o pogłówne (<code>511 zł 4 gr 12 den.</code>, wykaz <code>201</code> gospodarzy katolickich i <code>126</code> Żydów, podział <em>per medium</em>, #159–#160) oraz przekazanie domu G. Maiewskiego w Rynku na nowy Ratusz (23 XI 1731, #160).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 27 • Skany #161–#167 (1731–1732)</span><span class="tag">Testament Zyski / Kompromis</span></div>
            <p><strong>Zakres:</strong> <code>fol. 78v–81v</code>. Testament Jakuba Zyski z 20 II 1731 r. (#161–#163), intromisja Hercka Eliaszowica za Ratuszem (#163–#164), kwitacja Sary Wigdorowiczówny z ławek bóżniczych (#164–#166) i kompromis Wulfa Mendlowicza z Maryanką Szymonową (#166–#168).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 28 • Skany #168–#175 (1732)</span><span class="tag">Donacje / Konsensy</span></div>
            <p><strong>Zakres:</strong> <code>fol. 82r–85v</code>. Donacja bóżnicza dla Moyżesza Abramowicza (<code>500 zł</code>, #168–#169), sprzedaż ławek po Szmulu Moszkowiczu (#170–#171), domek Eliasza Moszkowica (<code>260 zł</code>, #172–#173), ogród za żyto J. Chudzikowej (<code>30 zł</code>, #174) i zamiana ławek Boruchowiczów (#175).</p>
        </div>'''

monograph_html = monograph_prev + monograph_part7
analytics_html = analytics_prev + analytics_part7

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
        "[Księga wieczysta wójtowsko-ławnicza] / Protokół Donacji i Rezygnacji (1709–1749) • Partie 1–7 (skany 1–175 z 318) • Sygn. 35/40/0/1/29"
    )
    .replace(
        "Rozdziały I–XL (Kompletna Monografia)",
        "Rozdziały I–XXVIII (Partie 1–7)"
    )
    .replace(
        "Karty 1–40 (Pełna Synteza)",
        "Karty 1–28 (Partie 1–7)"
    )
    .replace(
        "Postęp Indeksacji Jednostki 27",
        "Postęp Indeksacji Jednostki 29"
    )
    .replace(
        "Partie 1–10: 237 / 237 skanów (100% woluminu: metryki, oprawa, fol. 1r–119v) • AP Lublin • AP Lublin",
        "Partie 1–7: 175 / 318 skanów (metryki, oprawa, fol. 1r–85v) • AP Lublin"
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
