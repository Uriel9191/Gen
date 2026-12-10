#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 4 Jednostki 29 (skany #1-#100 z 318) — Generator krasnik_j29_kompendium_calosc.html
w pełnej zgodności z kanonem UI/DOM J40.
"""
import json

with open('/home/ubuntu/workspace/Gen/main_data_j29_part4.json', encoding='utf-8') as f:
    main_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/gen_data_j29_part4.json', encoding='utf-8') as f:
    gen_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/generate_j28_html_part10_authentic.py', encoding='utf-8') as f:
    j28_src = f.read()

ns = {}
exec(j28_src[:j28_src.index("monograph_html = '''")].replace("main_data_j28_part10.json", "main_data_j29_part4.json").replace("gen_data_j28_part10.json", "gen_data_j29_part4.json"), ns)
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

ns_p1, ns_p2, ns_p3 = {}, {}, {}
exec(j29_p1_src[j29_p1_src.index("\nmonograph_html = '''"):j29_p1_src.index("\nmain_data_json = json.dumps")], ns_p1)
exec(j29_p2_src[j29_p2_src.index("\nmonograph_part2 = '''"):j29_p2_src.index("\nmonograph_html = monograph_part1")], ns_p2)
exec(j29_p3_src[j29_p3_src.index("\nmonograph_part3 = '''"):j29_p3_src.index("\nmonograph_html = monograph_prev")], ns_p3)

monograph_prev = ns_p1['monograph_html'] + ns_p2['monograph_part2'] + ns_p3['monograph_part3']
analytics_prev = ns_p1['analytics_html'] + ns_p2['analytics_part2'] + ns_p3['analytics_part3']

monograph_part4 = '''
        <article id="rozdzial-13" class="chapter-card">
          <h3>Rozdział XIII. Rezygnacje z 1719 r.: Piaseccy, Żmiendzowie i wielka sprzedaż domu w Rynku (#76–#84)</h3>
          <p>Na <code>fol. 36r–40r</code> (#76–#84) zapisano komplanację <strong>Kazimierza Barankowicza</strong> z <strong>Janem Piechą</strong> o krowę zjedzoną przez wilki (<code>26 zł</code>, #76), oblatę sprzedaży działki <strong>Matyjasza Piaseckiego</strong> na Podlesiu z 1713 r. (#76–#77), spłatę <strong>Stanisława Zielianka</strong> przez <strong>Kazimierza Zyskę</strong> (<code>23 zł</code>, #77–#78) oraz kolejne dwa cenniki zbóż z <strong>1719 r.</strong> (żyto po <code>6 zł 15 gr</code> i <code>5 zł 10 gr</code>, #78, #81).</p>
          <p>Wśród licznych transakcji wyróżniają się: sprzedaż działki po Wojciechu Piaseckim przez burmistrza <strong>Szymona Frankiewicza</strong> i <strong>Mariannę Piasecką</strong> dla <strong>Michała Żmiendzy</strong> za <code>124 zł</code> (#78–#79), sprzedaż murowanego domu w Rynku z piwnicą i sklepami przez Żyda <strong>Szymona Lewkowica</strong> dla <strong>Moszka Jakubowicza</strong> i <strong>Raizy</strong> za wysoką kwotę <code>700 zł</code> (#82) oraz sprzedaż ogrodu ze stodołką przez burmistrza <strong>Michała Żmiendzę</strong> młynarzowi <strong>Józefowi Wilkowi</strong> za <code>165 zł</code> (z <code>30 zł</code> wyderkafu dla Bractwa Różańcowego, #83–#84).</p>
        </article>
        <article id="rozdzial-14" class="chapter-card">
          <h3>Rozdział XIV. Rok 1720: testament Anny Potocznej, dyspartyment i waga kotłów z 1722 r. (#85–#90)</h3>
          <p>Na <code>fol. 40v–43r</code> (#85–#90) odnotowano testament <strong>Anny z Opatowskich Potocznej</strong> z 1720 r. (#85–#86), sprzedaż opuszczonej chałupki przy murze klasztornym po zmarłym kowalu <strong>Janie Piecerzu</strong> dla <strong>Łukasza Piwowara</strong> za <code>22 zł</code> przekazane Bractwu Różańcowemu (#86) oraz sprzedaż chałupy przy Bramie Krakowskiej przez opiekuna <strong>Pawła Zarzeckiego</strong> dla <strong>Benedykta Strzałkowskiego</strong> za <code>70 zł</code> (#87).</p>
          <p>Na <code>fol. 42r</code> (#88) wpisano dwa ważne dokumenty skarbowo-inwentarzowe: dyspartyment z <strong>28 października 1720 r.</strong> na ordynans do Zamościa (łącznie <code>420</code> przęseł = <code>840 zł</code> z klucza kraśnickiego oraz <code>320 zł</code> z Wilkołaza) i urzędowe ważenie kotłów gorzałczanych i kotła piwnego z <strong>13 sierpnia 1722 r.</strong> w Ratuszu Kraśnickim. Zestawienie zamykają sprzedaże chałup za Bramą Lubelską <strong>Józefa Latoskowica</strong> (<code>40 zł</code>) i wdowy <strong>Marianny Petrykowskiej</strong> (<code>20 zł</code>, #89–#90).</p>
        </article>
        <article id="rozdzial-15" class="chapter-card">
          <h3>Rozdział XV. Wielki rejestr gruntów wykupionych przez Panią Ludwikę Zamoyską (4 VI 1721, #91–#95)</h3>
          <p>Po sprzedaży dwóch placów w Rynku Żydom <strong>Samuelowi Kopłowicowi</strong> (<code>260 zł</code>, #90–#91) i <strong>Lejbusiowi Jakobowicowi</strong> (<code>85 zł</code>, #91–#92) na <code>fol. 44r–44v</code> (#92–#93) wpisano <strong>4 czerwca 1721 r.</strong> przed pisarzem prowentowym <strong>Bogusławem Płazowskim</strong> i dzierżawcą <strong>Andrzejem Borysowskim</strong> niezwykle ważny rejestr 15 nieruchomości i zadłużonych gruntów miejskich skupionych przez <strong>Jaśnie Wielmożną Panią Ludwikę Zamoyską</strong>.</p>
          <p>Rejestr ten obejmuje m.in. folwarek <strong>Tomasza Kopca</strong> na Zarzeczu (<code>1200 zł</code>), kamienicę <em>Gołową</em> po <strong>Janie Onofrowiczu</strong> (<code>500 zł</code>), <em>Sulanek Wilkowski</em> (<code>400 zł</code>) oraz zadłużone grunty <strong>Wojciecha Grzymałowskiego</strong>, <strong>Adama Potokowicza</strong>, <strong>Jana Maronczyka</strong> i <strong>Jana Barankowicza</strong> (po <code>250 zł</code>). Następnie (#94–#95) odnotowano konsensy ordynata <strong>Tomasza Józefa Zamoyskiego</strong> dla <strong>Eliasza Moszkowica</strong> i <strong>Borusza Gerszkowica</strong> na puste place przy Bramie Lubelskiej i w Rynku.</p>
        </article>
        <article id="rozdzial-16" class="chapter-card">
          <h3>Rozdział XVI. Transakcje wójta Adama Wilczyńskiego i sprzedaż domu Jana Barankowicza z 1722 r. (#96–#100)</h3>
          <p>Karty <code>fol. 46r–48r</code> (#96–#100) dokumentują serię rezygnacji z <strong>1722 r.</strong> Po sprzedaży ćwierci roli na Zarzeczu przez <strong>Pawła Kudrela</strong> dla <strong>Józefa Pazdzika</strong> za <code>60 zł</code> (#96) wójt kraśnicki <strong>Adam Wilczyński</strong> wraz z żoną <strong>Marianną Bęczkowską</strong> nabył w trzech kolejnych aktach chałupę z rolą na Podlesiu od <strong>Pawła Mazurka</strong> (<code>60 zł</code>, #97), ćwierć roli od sióstr <strong>Katarzyny</strong> i <strong>Ewy Tokarzówien</strong> (<code>60 zł</code>, #97–#98) oraz chałupę po zmarłym <strong>Marcinie Grzymale</strong> (<code>40 zł</code>, #99).</p>
          <p>W lipcu <strong>1722 r.</strong> (#99) stary podwójci <strong>Jan Barankowicz</strong> wraz z synami Janem i Kazimierzem sprzedał swój opustoszały dom z placem w Rynku arendarzowi <strong>Pinkusowi Dawidowicowi</strong> za sumę <code>460 zł</code> polskich. Ostatni skan Partii 4 (#100, <code>fol. 48r</code>) zawiera sprzedaż sadku przez <strong>Antoniego Mrozowskiego</strong> dla <strong>Jana Chudzika</strong> (<code>36 zł</code>) oraz początek wpisu <strong>Matyjasza Nagórnego</strong> i <strong>Marianny Gancarówny</strong>.</p>
        </article>'''

analytics_part4 = '''
        <div class="card">
            <div class="card-header"><span>Karta 13 • Skany #76–#84 (1719)</span><span class="tag">Dom w Rynku 700 zł</span></div>
            <p><strong>Zakres:</strong> <code>fol. 36r–40r</code>. Komplanacja o krowę zjedzoną przez wilki (<code>26 zł</code>), cenniki zbóż 1719 r. (żyto <code>6 zł 15 gr</code> i <code>5 zł 10 gr</code>), sprzedaż działki S. Frankiewicza dla M. Żmiendzy (<code>124 zł</code>), wielka sprzedaż murowanego domu w Rynku Sz. Lewkowica za <code>700 zł</code> (#82) oraz ogrodu J. Wilka za <code>165 zł</code> (#83).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 14 • Skany #85–#90 (1720–1722)</span><span class="tag">Dyspartyment / Kotły</span></div>
            <p><strong>Zakres:</strong> <code>fol. 40v–43r</code>. Testament Anny z Opatowskich Potocznej (#85–#86), dyspartyment z 28 X 1720 r. (<code>840 zł</code> z klucza + <code>320 zł</code> Wilkołaz, #88), waga kotłów gorzałczanych z 13 VIII 1722 r. (#88) oraz sprzedaże placów i chałup za Bramą Lubelską (#89–#90).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 15 • Skany #91–#95 (1721)</span><span class="tag">Skup Ludwiki Zamoyskiej</span></div>
            <p><strong>Zakres:</strong> <code>fol. 43v–45v</code>. Rejestr 15 nieruchomości wykupionych przez Panią Ludwikę Zamoyską z 4 VI 1721 r. (folwarek T. Kopca <code>1200 zł</code>, kamienica Gołowa <code>500 zł</code>, Sulanek <code>400 zł</code>, #92–#93) oraz konsensy ordynata T. J. Zamoyskiego na place miejskie dla Żydów (#94–#95).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 16 • Skany #96–#100 (1722)</span><span class="tag">Wójt Wilczyński / Barankowicz</span></div>
            <p><strong>Zakres:</strong> <code>fol. 46r–48r</code>. Trzy nabytki nieruchomości na Podlesiu przez wójta Adama Wilczyńskiego i Mariannę Bęczkowską (#97–#99), sprzedaż opustoszałego domu w Rynku przez Jana Barankowicza dla Pinkusa Dawidowica za <code>460 zł</code> (#99) i sprzedaż sadku Mrozowskich (<code>36 zł</code>, #100).</p>
        </div>'''

monograph_html = monograph_prev + monograph_part4
analytics_html = analytics_prev + analytics_part4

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
        "[Księga wieczysta wójtowsko-ławnicza] / Protokół Donacji i Rezygnacji (1709–1749) • Partie 1–4 (skany 1–100 z 318) • Sygn. 35/40/0/1/29"
    )
    .replace(
        "Rozdziały I–XL (Kompletna Monografia)",
        "Rozdziały I–XVI (Partie 1–4)"
    )
    .replace(
        "Karty 1–40 (Pełna Synteza)",
        "Karty 1–16 (Partie 1–4)"
    )
    .replace(
        "Postęp Indeksacji Jednostki 27",
        "Postęp Indeksacji Jednostki 29"
    )
    .replace(
        "Partie 1–10: 237 / 237 skanów (100% woluminu: metryki, oprawa, fol. 1r–119v) • AP Lublin • AP Lublin",
        "Partie 1–4: 100 / 318 skanów (metryki, oprawa, fol. 1r–48r) • AP Lublin"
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
