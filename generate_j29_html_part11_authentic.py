#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 11 Jednostki 29 (skany #1-#275 z 318) — Generator krasnik_j29_kompendium_calosc.html
w pełnej zgodności z kanonem UI/DOM J40.
"""
import json

with open('/home/ubuntu/workspace/Gen/main_data_j29_part11.json', encoding='utf-8') as f:
    main_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/gen_data_j29_part11.json', encoding='utf-8') as f:
    gen_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/generate_j28_html_part10_authentic.py', encoding='utf-8') as f:
    j28_src = f.read()

ns = {}
exec(j28_src[:j28_src.index("monograph_html = '''")].replace("main_data_j28_part10.json", "main_data_j29_part11.json").replace("gen_data_j28_part10.json", "gen_data_j29_part11.json"), ns)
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
with open('/home/ubuntu/workspace/Gen/generate_j29_html_part10_authentic.py', encoding='utf-8') as f:
    j29_p10_src = f.read()

ns_p1, ns_p2, ns_p3, ns_p4, ns_p5, ns_p6, ns_p7, ns_p8, ns_p9, ns_p10 = {}, {}, {}, {}, {}, {}, {}, {}, {}, {}
exec(j29_p1_src[j29_p1_src.index("\nmonograph_html = '''"):j29_p1_src.index("\nmain_data_json = json.dumps")], ns_p1)
exec(j29_p2_src[j29_p2_src.index("\nmonograph_part2 = '''"):j29_p2_src.index("\nmonograph_html = monograph_part1")], ns_p2)
exec(j29_p3_src[j29_p3_src.index("\nmonograph_part3 = '''"):j29_p3_src.index("\nmonograph_html = monograph_prev")], ns_p3)
exec(j29_p4_src[j29_p4_src.index("\nmonograph_part4 = '''"):j29_p4_src.index("\nmonograph_html = monograph_prev")], ns_p4)
exec(j29_p5_src[j29_p5_src.index("\nmonograph_part5 = '''"):j29_p5_src.index("\nmonograph_html = monograph_prev")], ns_p5)
exec(j29_p6_src[j29_p6_src.index("\nmonograph_part6 = '''"):j29_p6_src.index("\nmonograph_html = monograph_prev")], ns_p6)
exec(j29_p7_src[j29_p7_src.index("\nmonograph_part7 = '''"):j29_p7_src.index("\nmonograph_html = monograph_prev")], ns_p7)
exec(j29_p8_src[j29_p8_src.index("\nmonograph_part8 = '''"):j29_p8_src.index("\nmonograph_html = monograph_prev")], ns_p8)
exec(j29_p9_src[j29_p9_src.index("\nmonograph_part9 = '''"):j29_p9_src.index("\nmonograph_html = monograph_prev")], ns_p9)
exec(j29_p10_src[j29_p10_src.index("\nmonograph_part10 = '''"):j29_p10_src.index("\nmonograph_html = monograph_prev")], ns_p10)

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
    + ns_p10['monograph_part10']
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
    + ns_p10['analytics_part10']
)

monograph_part11 = '''
        <article id="rozdzial-41" class="chapter-card">
          <h3>Rozdział XLI. Pożar w 1740 r., zapis hebrajski oraz oblata donacji po Pinkwasie Dawidowiczu (#251–#258)</h3>
          <p>Na <code>fol. 121v–125r</code> (#251–#258) zakończono rozdział majątku <strong>Nosyna Moskowicza</strong> (plac pusty <code>12 zł</code>, dom <code>40 zł</code>, winiarnia <code>315 zł</code>) z unikatowym sześciowierszowym zapisem w języku hebrajskim u dołu karty (#251). Następnie pisarz miejski <strong>Andrzej Sadowski</strong> z żoną <strong>Heleną Sadowską</strong> — dotknięci kolejnym pożarem z <strong>1740 r.</strong>, w którym spłonął im cały dobytek i „ledwo dzieci z ognia wyniesiono” — sprzedali ogródek przy Mogiłkach Żydowskich za <code>50 złp</code> <strong>Starszym Bractwa Mogiłek Żydowskich</strong> (#252–#253).</p>
          <p>W tym samym roku <strong>Jakub Markowicz</strong> i <strong>Czarna z Pinkwasów</strong> oblatowali przetłumaczoną z hebrajskiego kopię donacji z <strong>17 XII 1730 r.</strong> po nieboszczyku <strong>Pinkwasie Dawidowiczu</strong> (powołującą się na dekret <strong>Rabina Szczebrzeskiego [? / Przedborskiego]</strong>), przekazującą zięciowi spalony plac, browar z dwoma kotłami oraz <code>2</code> ławki w bóżnicy męskiej i żeńskiej (#254–#256), a nadto dokupili od <strong>Kazimierza</strong> i <strong>Ewy Stachowiczów</strong> połowę ogrodu <em>Grymuzińskiego</em> za <code>75 złp</code> (#257–#258).</p>
        </article>
        <article id="rozdzial-42" class="chapter-card">
          <h3>Rozdział XLII. Obrót nieruchomościami w 1741 r. i testament Ewy Szulcińskiej (#258–#262)</h3>
          <p>W początkach <strong>1741 r.</strong> (<code>fol. 125r–127r</code>, #258–#262) <strong>Ezera Libermanowicz [?]</strong> i <strong>Sara Moskowiczówna</strong> sprzedali dom z półplacem w Rynku za <code>50</code> czerwonych złotych (#258–#259, z udziałem deputata Trybunału Zamoyskiego <strong>Szymona Marszałka</strong>), <strong>Kazimierz Stachowicz</strong> odstąpił swą ostatnią chałupkę <strong>Jakubowi Markowiczowi</strong> za <code>15 złp</code> (#259–#260), a <strong>Andrzej Boguta</strong> sprzedał chałupę z ogrodem <strong>Grzegorzowi Prystańskiemu [?]</strong> i <strong>Petronelli z Frankiewiczów</strong> za <code>215 złp</code> (#260–#261).</p>
          <p>Niezwykle bogaty obraz kultury materialnej przynosi oblatowany testament <strong>Ewy z Giżyńskich Szulcińskiej</strong> z <strong>20 marca 1735 r.</strong> (#261–#262), w którym rozporządziła ona niwką <em>Mazurkowską</em>, dwiema chałupami, parą wołów i krową, kontuszem z <code>9</code> srebrnymi guzikami dla syna <strong>Antoniego</strong>, niebieską jupką dla <strong>Agnieszki</strong>, zieloną spódnicą kromrasową dla <strong>Katarzyny</strong> oraz pościelą dla młodszych córek.</p>
        </article>
        <article id="rozdzial-43" class="chapter-card">
          <h3>Rozdział XLIII. Akta z 1742 r.: dział braci Troyczaków, obligacje Marszałka i transakcja za 1600 złp (#263–#271)</h3>
          <p>Karty <code>fol. 127v–131v</code> (#263–#271) dokumentują rok <strong>1742</strong>: sprzedaż niwki <em>Barankiewiczowskiej</em> przez chorego <strong>Benedykta Strzałkowskiego</strong> <strong>Maciejowi Laszkowiczowi</strong> za <code>80 złp</code> (#263–#264), wzorcowy dział spadkowy braci <strong>Wojciecha</strong> i <strong>Józefa Troyczaków</strong> po <strong>Jakubie Zysku</strong> (ćwierć siedziana i pusta, <code>30 zł</code> dla Bractwa Różańcowego, podział bydła, pługa, radła, bron i wozu, #264–#265) oraz sprzedaż ogrodu <em>Kwasowiczowskiego</em> <strong>Kazimierzowi Rachoniowi</strong> za <code>40 zł</code> (#265–#266).</p>
          <p>Ponadto oblatowano skrypty długów burmistrza <strong>Szymona Marszałka</strong> wobec <strong>Ożyi Moskowicza</strong> i <strong>Sary Ickowej Ożyjowiczowej</strong> na łączną sumę <code>110 zł</code> (spłacone przez wdowę <strong>Wojciechową Rawczynę</strong>, czyli <strong>Tomaszową Kępinę</strong>, #267–#268), wielką transakcję <strong>Leyzora Dawidowicza</strong> dla <strong>Pinkwasa Szmulowicza</strong> (dom w Rynku z dwoma sklepami, łąka <em>Rymarzowska</em> i <code>4.</code> miejsce w bóżnicy męskiej za <code>1600 złp</code>, #269–#270) oraz sprzedaż ćwierci na Zarzeczu przez <strong>Tomasza Tyrawskiego</strong> za <code>32 złp</code> (#270–#271).</p>
        </article>
        <article id="rozdzial-44" class="chapter-card">
          <h3>Rozdział XLIV. Rozliczenia 1742–1743 i śledztwo z opinią lekarza wiedeńskiego J. B. Engiela z 1744 r. (#272–#275)</h3>
          <p>Na <code>fol. 132r–132v</code> (#272–#273) <strong>Józef Troyczak</strong> spłacił <code>30 zł</code> legatu dla Bractwa Różańcowego (#272), a wdowa <strong>Zofia Deykowa</strong> rozliczyła kompromis z <strong>Pawłem Wiatrkiem</strong> i odstąpiła kwaterę <em>Biernatowską</em> wdowie <strong>Katarzynie Wiatrkowej</strong> (1743, #272–#273).</p>
          <p>Prawdziwą perłą procesową jest wpisany od <code>fol. 133r</code> (#274–#275) dekret komisarski z <strong>3 lutego 1744 r.</strong> zwołany z woli ordynata <strong>Tomasza Zamoyskiego</strong> na instancję <strong>ks. Józefa Pałkowskiego</strong> i proboszcza <strong>ks. Tomasza Banaszowskiego</strong> w sprawie oderwania Figury Krucyfiksa ze ściany szpitalnej przy kościółku św. Ducha (22 XII 1743) przez Żyda <strong>Herszka Ożyjowicza</strong>. Na podstawie zeznań <code>6</code> świadków katolickich oraz ekspertyzy medycznej peregrynującego lekarza z Wiednia <strong>Jana Bernarda Engiela</strong> (leczącego w Kraśniku proboszcza), który rozpoznał u oskarżonego zaburzenia krwi i okresowe pomieszanie zmysłów, komisja uznała brak złego zamiaru i złośliwej profanacji (#275).</p>
        </article>'''

analytics_part11 = '''
        <div class="card">
            <div class="card-header"><span>Karta 41 • Skany #251–#258 (1730 / 1740)</span><span class="tag">Tekst hebrajski &amp; pożar 1740</span></div>
            <p><strong>Zakres:</strong> <code>fol. 121v–125r</code>. Zapis hebrajski u dołu rozdziału N. Moskowicza (#251), sprzedaż ogrodu pogorzelca A. Sadowskiego dla Starszych Bractwa Mogiłek Żydowskich (<code>50 złp</code>, #252–#253) oraz oblata donacji z 1730 r. po P. Dawidowiczu z dekretem Rabina Szczebrzeskiego (#254–#256).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 42 • Skany #258–#262 (1735 / 1741)</span><span class="tag">Testament Szulcińskiej</span></div>
            <p><strong>Zakres:</strong> <code>fol. 125r–127r</code>. Sprzedaż domu E. Libermanowicza w Rynku za <code>50</code> czerwonych złotych (#259), chałupa A. Boguty dla G. Prystańskiego (<code>215 złp</code>, #260–#261) oraz testament Ewy Szulcińskiej (1735/1741) z kontuszem o <code>9</code> srebrnych guzikach (#261–#262).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 43 • Skany #263–#271 (1742)</span><span class="tag">Dział Troyczaków &amp; 1600 złp</span></div>
            <p><strong>Zakres:</strong> <code>fol. 127v–131v</code>. Dział spadkowy braci Troyczaków (#264–#265), skrypty długów S. Marszałka na <code>110 zł</code> (#267–#268) oraz wielka sprzedaż domu w Rynku, łąki <em>Rymarzowskiej</em> i <code>4.</code> miejsca w bóżnicy P. Szmulowiczowi za <code>1600 złp</code> (#269–#270).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 44 • Skany #272–#275 (1742–1744)</span><span class="tag">Lekarz z Wiednia 1744</span></div>
            <p><strong>Zakres:</strong> <code>fol. 132r–133v</code>. Kompromis Z. Deykowej (#272–#273) oraz dekret komisarski z 3 II 1744 r. w sprawie oderwania Krucyfiksa przez H. Ożyjowicza z przełomową ekspertyzą medyczną wiedeńskiego lekarza Jana Bernarda Engiela stwierdzającą niepoczytalność (#274–#275).</p>
        </div>'''

monograph_html = monograph_prev + monograph_part11
analytics_html = analytics_prev + analytics_part11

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
        "[Księga wieczysta wójtowsko-ławnicza] / Protokół Donacji i Rezygnacji (1709–1749) • Partie 1–11 (skany 1–275 z 318) • Sygn. 35/40/0/1/29"
    )
    .replace(
        "Rozdziały I–XL (Kompletna Monografia)",
        "Rozdziały I–XLIV (Partie 1–11)"
    )
    .replace(
        "Karty 1–40 (Pełna Synteza)",
        "Karty 1–44 (Partie 1–11)"
    )
    .replace(
        "Postęp Indeksacji Jednostki 27",
        "Postęp Indeksacji Jednostki 29"
    )
    .replace(
        "Partie 1–10: 237 / 237 skanów (100% woluminu: metryki, oprawa, fol. 1r–119v) • AP Lublin • AP Lublin",
        "Partie 1–11: 275 / 318 skanów (metryki, oprawa, fol. 1r–133v) • AP Lublin"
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
