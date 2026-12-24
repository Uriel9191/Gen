#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 8 Jednostki 29 (skany #1-#200 z 318) — Generator krasnik_j29_kompendium_calosc.html
w pełnej zgodności z kanonem UI/DOM J40.
"""
import json

with open('/home/ubuntu/workspace/Gen/main_data_j29_part8.json', encoding='utf-8') as f:
    main_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/gen_data_j29_part8.json', encoding='utf-8') as f:
    gen_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/generate_j28_html_part10_authentic.py', encoding='utf-8') as f:
    j28_src = f.read()

ns = {}
exec(j28_src[:j28_src.index("monograph_html = '''")].replace("main_data_j28_part10.json", "main_data_j29_part8.json").replace("gen_data_j28_part10.json", "gen_data_j29_part8.json"), ns)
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

ns_p1, ns_p2, ns_p3, ns_p4, ns_p5, ns_p6, ns_p7 = {}, {}, {}, {}, {}, {}, {}
exec(j29_p1_src[j29_p1_src.index("\nmonograph_html = '''"):j29_p1_src.index("\nmain_data_json = json.dumps")], ns_p1)
exec(j29_p2_src[j29_p2_src.index("\nmonograph_part2 = '''"):j29_p2_src.index("\nmonograph_html = monograph_part1")], ns_p2)
exec(j29_p3_src[j29_p3_src.index("\nmonograph_part3 = '''"):j29_p3_src.index("\nmonograph_html = monograph_prev")], ns_p3)
exec(j29_p4_src[j29_p4_src.index("\nmonograph_part4 = '''"):j29_p4_src.index("\nmonograph_html = monograph_prev")], ns_p4)
exec(j29_p5_src[j29_p5_src.index("\nmonograph_part5 = '''"):j29_p5_src.index("\nmonograph_html = monograph_prev")], ns_p5)
exec(j29_p6_src[j29_p6_src.index("\nmonograph_part6 = '''"):j29_p6_src.index("\nmonograph_html = monograph_prev")], ns_p6)
exec(j29_p7_src[j29_p7_src.index("\nmonograph_part7 = '''"):j29_p7_src.index("\nmonograph_html = monograph_prev")], ns_p7)

monograph_prev = (
    ns_p1['monograph_html']
    + ns_p2['monograph_part2']
    + ns_p3['monograph_part3']
    + ns_p4['monograph_part4']
    + ns_p5['monograph_part5']
    + ns_p6['monograph_part6']
    + ns_p7['monograph_part7']
)
analytics_prev = (
    ns_p1['analytics_html']
    + ns_p2['analytics_part2']
    + ns_p3['analytics_part3']
    + ns_p4['analytics_part4']
    + ns_p5['analytics_part5']
    + ns_p6['analytics_part6']
    + ns_p7['analytics_part7']
)

monograph_part8 = '''
        <article id="rozdzial-29" class="chapter-card">
          <h3>Rozdział XXIX. Spory o ławki w 1732 r., dziesięcina Synagogi i konsens na ogród Gabrysiowski (1732–1733, #176–#183)</h3>
          <p>Na <code>fol. 86r–89v</code> (#176–#183) po dokończeniu zamiany ławek w Bóżnicy Kraśnickiej (#176) wpisano list <strong>Tomasza Zamoyskiego</strong> ze Stróży (16 X 1732) nakazujący Starszym Synagogi Kraśnickiej dołożenie <code>15 zł</code> na dziesięcinę pieniężną do Scholasterii Sandomierskiej, oraz kwitację <strong>Leyby Zeldowicza</strong> z Ulanowa i złotnika <strong>Abrama Jozefowicza</strong> dla <strong>Leybusia Boruchowicza</strong> pod zakładem <code>100</code> bitych talarów (#177). W <strong>1733 r.</strong> odnotowano cesję ćwierci <em>Bakalarzykowskiej</em> na rzecz <strong>Szymona Tokarczyka</strong> (#178–#179) oraz kwitację sukcesorów <strong>Kendera Eliaszowicza</strong> dla <strong>Nosyna Słomowicza</strong> (#183).</p>
          <p>Szczególnie wymownym dokumentem polityki osadniczej Ordynacji jest konsens <strong>Michała Zdzisława Zamoyskiego Wojewody Smoleńskiego</strong> z <strong>9 marca 1733 r.</strong> (#180–#181), który wskazując, że „w Mieście moim Kraśniku mało co znajduje się w Rynku Katolików”, nadał burmistrzowi <strong>Szymonowi Frankiewiczowi</strong> ogród <em>Gabrysiowski</em> za Bramą Sandomierską pod wybudowanie folwarku. Ponadto <strong>Andrzej Boguta</strong> sprzedał chałupę na Podlesiu <strong>Wojciechowi Żakowskiemu</strong> za <code>106 zł</code> (#182).</p>
        </article>
        <article id="rozdzial-30" class="chapter-card">
          <h3>Rozdział XXX. Wielka kondescencja sądów grodzkich z 14 IX 1729 r. i przywileje od 1468 r. (#184–#186)</h3>
          <p>Począwszy od <code>fol. 90r</code> (#184–#186) księga zawiera obszerny łaciński wpis aktu kondescencyjnego sądów grodzkich krasnostawskiego i lubelskiego z <strong>14 września 1729 r.</strong>, zwołanych do Kraśnika na mocy dekretu Trybunału Koronnego Lubelskiego w wielkim sporze między <strong>Ordynacją Zamoyską</strong> a <strong>Konwentem Kraśnickim Kanoników Regularnych Lateraneńskich</strong>.</p>
          <p>Przed plenipotentem Ordynata <strong>Kazimierzem Borkowskim</strong> [? Żółkowskim] i prepozytem konwentu ks. <strong>Szymonem Zawackim</strong> zbadano granice gruntów klasztornych, propinację i ciężary podatkowe Synagogi. Konwent przedstawił (#186) swe najstarsze przywileje od dokumentu erekcyjnego z <strong>1468 r.</strong> (nadającego m.in. dziesięcinę pieniężną po <code>6 gr</code> z <code>60</code> łanów na Piasku i <code>3</code> łanów w Suchyni), poprzez fundację Ordynacji Zamoyskiej (<strong>1588/1589</strong>), aż po ciąg dalszy zapisów z <strong>1611 r.</strong></p>
        </article>
        <article id="rozdzial-31" class="chapter-card">
          <h3>Rozdział XXXI. Sumariusz zapisów Konwentu i Bractwa Różańcowego z lat 1611–1635 (#187–#195)</h3>
          <p>Karty <code>fol. 91v–95v</code> (#187–#195) zawierają bezcenny dla genealogii XVII-wiecznego Kraśnika sumariusz zapisów czynszowych, legatów i sprzedaży gruntów na rzecz Konwentu, Bractwa Różańca Świętego i Szpitala Ubogich z lat <strong>1611–1635</strong>. Wśród najstarszych wpisów (#187–#189) występują m.in. <strong>Maciej Łagana</strong> z Modliborzyc (1611), konsul <strong>Jan Barber</strong> (<code>100 fl.</code>, 1615), <strong>Stanisław Płaszkiewicz</strong> (<code>70 fl.</code> i <code>250 fl.</code>), <strong>Albert Łapata</strong> i <strong>Marcin Mały</strong> (1617–1620).</p>
          <p>W okresie przeoratu ks. <strong>Jana Baptysty Malonowskiego</strong> i ks. <strong>Vitusa Wnuczkowskiego</strong> (1624–1635, #190–#195) odnotowano liczne fundacje z legatów szlachetnych <strong>Anny Rylskiej</strong> i <strong>Mogilnickiej</strong> oraz mieszczki <strong>Doroty Moskwiny</strong> (m.in. na dobrach wójta <strong>Andrzeja Szymkowskiego</strong>, <strong>Adama Stogniewa</strong> i <strong>Alberta Giżyka</strong>), jak również sprzedaż roli <em>Danielowskiej</em> w <strong>1635 r.</strong> za <code>1200 fl.</code> dla <strong>Szymona Kwiechowicza</strong> (#195).</p>
        </article>
        <article id="rozdzial-32" class="chapter-card">
          <h3>Rozdział XXXII. Sumariusz zapisów z lat 1636–1641: rzemieślnicy, cyrulik i dublet fol. 97v (#196–#200)</h3>
          <p>Ostatnie karty Partii 8 (<code>fol. 96r–97v</code>, #196–#200) dokumentują zapisy konwentu, szpitala i bractwa z lat <strong>1636–1641</strong>, wymieniając licznych przedstawicieli kraśnickiego rzemiosła i inteligencji: organistę <strong>Alberta Giżyka</strong> (nabywcę roli <em>Wieczorkowskiej</em> za <code>50 fl.</code>, 1636, #196), malarza <strong>Kaspra Bronowskiego</strong> (zapis <code>130 fl.</code> i darowizna placu w Rynku za <code>170 fl.</code>, 1638, #197), cyrulika <strong>Marcina Starzyńskiego</strong> (<code>100 fl.</code>, 1640, #198) oraz krawca <strong>Jakuba Łazika</strong> (zakup placu w Rynku za <code>60 fl.</code>, 1641, #199).</p>
          <p>Ponadto odnotowano sprzedaż gruntów <em>Komorowskiego</em> i <em>Korwowskiego</em> <strong>Stanisławowi Betzyckiemu</strong> (#197–#198), legaty z testamentu <strong>Doroty Skroczkowej</strong> (dla <strong>Jana Młoczka</strong>, <strong>Wawrzyńca Nogaja</strong>, <strong>Marcina Konedorowicza</strong> i <strong>Szymona Kulepy</strong>) oraz sprzedaż placu <strong>Pawłowi Niedbałce</strong> za <code>100 fl.</code> (#199). Skan #200 stanowi powtórną klatkę mikrofilmową (dublet) karty <code>fol. 97v</code> ze skanu #199.</p>
        </article>'''

analytics_part8 = '''
        <div class="card">
            <div class="card-header"><span>Karta 29 • Skany #176–#183 (1732–1733)</span><span class="tag">Konsens Zamoyskiego 1733</span></div>
            <p><strong>Zakres:</strong> <code>fol. 86r–89v</code>. Rozkaz T. Zamoyskiego o dziesięcinie Synagogi (<code>15 zł</code>, #176), kwitacja L. Zeldowicza pod zakładem <code>100</code> talarów (#177), cesja ćwierci <em>Bakalarzykowskiej</em> (#178–#179) oraz konsens M. Z. Zamoyskiego dla burmistrza S. Frankiewicza na ogród <em>Gabrysiowski</em> (9 III 1733, #180–#181).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 30 • Skany #184–#186 (1729 / 1468–1611)</span><span class="tag">Kondescencja 1729 / 1468</span></div>
            <p><strong>Zakres:</strong> <code>fol. 90r–91r</code>. Łaciński akt zjazdu sądów grodzkich z 14 IX 1729 r. w sporze Ordynacji Zamoyskiej z Konwentem Kraśnickim (#184–#185) oraz reprodukcja przywilejów klasztornych od erekcji w 1468 r. (<code>6 gr</code> z 60 łanów Piasku i 3 łanów Suchyni) i Ordynacji z 1588/1589 r. (#186).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 31 • Skany #187–#195 (1611–1635)</span><span class="tag">Sumariusz XVII w. (cz. 1)</span></div>
            <p><strong>Zakres:</strong> <code>fol. 91v–95v</code>. Sumariusz zapisów Konwentu, Bractwa Różańcowego i Szpitala z lat 1611–1635: legaty A. Rylskiej, Mogilnickiej i D. Moskwiny, rektor M. Rybatkowicz (#193) oraz sprzedaż roli <em>Danielowskiej</em> S. Kwiechowiczowi za <code>1200 fl.</code> (1635, #195).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 32 • Skany #196–#200 (1636–1641)</span><span class="tag">Sumariusz XVII w. (cz. 2)</span></div>
            <p><strong>Zakres:</strong> <code>fol. 96r–97v</code>. Zapisy z lat 1636–1641 z udziałem organisty A. Giżyka (#196), malarza K. Bronowskiego (#197), cyrulika M. Starzyńskiego (#198), krawca J. Łazika i P. Niedbałki (#199); skan #200 jest dubletem mikrofilmowym <code>fol. 97v</code>.</p>
        </div>'''

monograph_html = monograph_prev + monograph_part8
analytics_html = analytics_prev + analytics_part8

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
        "[Księga wieczysta wójtowsko-ławnicza] / Protokół Donacji i Rezygnacji (1709–1749) • Partie 1–8 (skany 1–200 z 318) • Sygn. 35/40/0/1/29"
    )
    .replace(
        "Rozdziały I–XL (Kompletna Monografia)",
        "Rozdziały I–XXXII (Partie 1–8)"
    )
    .replace(
        "Karty 1–40 (Pełna Synteza)",
        "Karty 1–32 (Partie 1–8)"
    )
    .replace(
        "Postęp Indeksacji Jednostki 27",
        "Postęp Indeksacji Jednostki 29"
    )
    .replace(
        "Partie 1–10: 237 / 237 skanów (100% woluminu: metryki, oprawa, fol. 1r–119v) • AP Lublin • AP Lublin",
        "Partie 1–8: 200 / 318 skanów (metryki, oprawa, fol. 1r–97v) • AP Lublin"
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
