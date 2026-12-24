#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 6 Jednostki 29 (skany #1-#150 z 318) — Generator krasnik_j29_kompendium_calosc.html
w pełnej zgodności z kanonem UI/DOM J40.
"""
import json

with open('/home/ubuntu/workspace/Gen/main_data_j29_part6.json', encoding='utf-8') as f:
    main_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/gen_data_j29_part6.json', encoding='utf-8') as f:
    gen_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/generate_j28_html_part10_authentic.py', encoding='utf-8') as f:
    j28_src = f.read()

ns = {}
exec(j28_src[:j28_src.index("monograph_html = '''")].replace("main_data_j28_part10.json", "main_data_j29_part6.json").replace("gen_data_j28_part10.json", "gen_data_j29_part6.json"), ns)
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

ns_p1, ns_p2, ns_p3, ns_p4, ns_p5 = {}, {}, {}, {}, {}
exec(j29_p1_src[j29_p1_src.index("\nmonograph_html = '''"):j29_p1_src.index("\nmain_data_json = json.dumps")], ns_p1)
exec(j29_p2_src[j29_p2_src.index("\nmonograph_part2 = '''"):j29_p2_src.index("\nmonograph_html = monograph_part1")], ns_p2)
exec(j29_p3_src[j29_p3_src.index("\nmonograph_part3 = '''"):j29_p3_src.index("\nmonograph_html = monograph_prev")], ns_p3)
exec(j29_p4_src[j29_p4_src.index("\nmonograph_part4 = '''"):j29_p4_src.index("\nmonograph_html = monograph_prev")], ns_p4)
exec(j29_p5_src[j29_p5_src.index("\nmonograph_part5 = '''"):j29_p5_src.index("\nmonograph_html = monograph_prev")], ns_p5)

monograph_prev = ns_p1['monograph_html'] + ns_p2['monograph_part2'] + ns_p3['monograph_part3'] + ns_p4['monograph_part4'] + ns_p5['monograph_part5']
analytics_prev = ns_p1['analytics_html'] + ns_p2['analytics_part2'] + ns_p3['analytics_part3'] + ns_p4['analytics_part4'] + ns_p5['analytics_part5']

monograph_part6 = '''
        <article id="rozdzial-21" class="chapter-card">
          <h3>Rozdział XXI. Testament Zofii Koziny, sprzedaże 1728–1729 i taxminata łanów (#126–#134)</h3>
          <p>Na <code>fol. 61r–65r</code> (#126–#134) po dokończeniu kwitu ks. <strong>Szymona Zawackiego</strong> (<code>3 zł</code> rocznej prowizji od <strong>Augustyna Piotrowczyka</strong>, #126) zapisano rezygnację ogródka <em>Gołębiowskiego</em> za basztą <em>Babą</em> przez <strong>Andrzeja Zynkowicza</strong> (<code>40 zł</code>, #126–#127), domku za Bramą Lubelską przez <strong>Szymona Synkowicza</strong> dla <strong>Piotra Potokowicza</strong> (<code>180 zł</code>, #127) oraz chałupki na Błoniu przez ławnika <strong>Jana Kozłowicza</strong> (<code>80 zł</code>, #128).</p>
          <p>Wyjątkowym źródłem obyczajowym jest dwuetapowe zeznanie i testament <strong>Zofii z Jardzików</strong> (1. voto po <strong>Stanisławie Wiatrku</strong>, 2. voto żony <strong>Wojciecha Kozy</strong>) z 1728 i 8 maja 1729 r. (#129–#132), zapisującej mężowi cały wspólny dorobek, a Bractwu Różańca NMP długi w łącznej kwocie <code>39 zł 12 gr</code>. Na <code>fol. 65r</code> (#134) wpisano ponadto <em>Taxminatę</em> gruntów miejskich dla dziesięciny sandomierskiej (Kraśnik <code>30</code> łanów = <code>11 zł</code>, Piaski <code>50</code> łanów = <code>18 zł 10 gr</code>) oraz ordynację Ekonoma Generalnego <strong>Samuela Wierzbowskiego</strong> (12 XI 1729) zrównującą czynsz <code>12</code> piekarzy katolickich i <code>12</code> żydowskich (po <code>12 zł</code>).</p>
        </article>
        <article id="rozdzial-22" class="chapter-card">
          <h3>Rozdział XXII. Pożar miasta w 1730 r., konsensy na odbudowę i oblaty hebrajskie (#135–#141)</h3>
          <p>Karty <code>fol. 65v–68v</code> (#135–#141) przynoszą wstrząsające świadectwo wielkiego pożaru zabudowy żydowskiej w Kraśniku w <strong>1730 r.</strong> Otwiera je kompromis i kwitacja z inkwizycji żydowskiej między <strong>Zymblem Zymbłowiczem</strong> a <strong>Herszkiem Leybusiowicem</strong> (uniewinnionym od winy za pogorzelstwo, wzmianka o zwoju Dziesięciorga Przykazań, #135) oraz sprzedaż domu przez <strong>Berka Moskowicza</strong> zięciowi <strong>Moszkowi Abrahamowiczowi</strong> (<code>400 zł</code>, #136–#137).</p>
          <p>Następnie (#137–#138) wymierzono po pożarze plac <em>Chyliński</em> (<code>36 × 24</code> łokcie) dla złotnika <strong>Abrahama Ickowica</strong>, odnotowano rezygnację wdów <strong>Freyduśki</strong> i <strong>Chai Judkowiczówny</strong> ze spalonego placu dla <strong>Jankla Berkowicza</strong> (#138), ważenie kotła piwnego i baniek z Wilkołaza przez kotlarza <strong>Franciszka Wiernyckiego</strong> (#139) oraz tłumaczenie zapisu hebrajskiego <strong>Wigdora Markowica</strong>, który przekazał córce <strong>Sarze</strong> spalony plac za sumy wyłożone na utrzymanie domostwa (#140–#141).</p>
        </article>
        <article id="rozdzial-23" class="chapter-card">
          <h3>Rozdział XXIII. Elekcja z 1730 r., cesja Jana Czeleja i dekret o łąkę Jesiowską (1730–1731, #142–#148)</h3>
          <p>Na <code>fol. 69r–72r</code> (#142–#148) zapisano uroczystą elekcję z <strong>1730 r.</strong> (wójt <strong>Wawrzyniec Pilaszkiewicz</strong>, konsulowie <strong>Szymon Frankiewicz</strong>, <strong>Adam Wilczyński</strong>, <strong>Benedykt Strzałkowski</strong>, <strong>Szymon Marszałek</strong>, cechmistrzowie <strong>Andrzej Zdyb</strong>, <strong>Michał Grymuza</strong>, <strong>Grzegorz Rycerz</strong>, <strong>Jan Morel</strong> oraz wójt na Piasku <strong>Jan Czelej</strong>, #142). Dalej odnotowano zobowiązanie długu <strong>Tomchowej Jaskiówny</strong> na <code>290 zł</code> wobec <strong>Oszyi Moszkowica</strong> (#143–#144).</p>
          <p>W <strong>1731 r.</strong> burmistrz <strong>Benedykt Strzałkowski</strong> scedował kartę zastawną na niwce <em>Szafrankowskiej</em> wójtowi <strong>Janowi Czelejowi</strong> na łączną sumę <code>73 zł 15 gr</code> (#144–#145), a <strong>Marcin Panek</strong> z <strong>Agnieszką Kłopotówną</strong> sprzedali chałupę za winiarnią <strong>Leybusia Ayzykowicza</strong> za <code>34 zł</code> (#145–#146). Na <code>fol. 71r–72r</code> (#146–#148) sąd miejski rozstrzygnął spór <strong>Wawrzyńca Jesia</strong> o łąkę do ćwierci <em>Jesiowskiej</em> (nakaz spłaty <code>16 zł</code> wnukowi <strong>Marcina Rymarczyka</strong>, z potępieniem <strong>Matyasza Tkaczyka</strong> zbiegłego do Urzędowa za dziada kościelnego).</p>
        </article>
        <article id="rozdzial-24" class="chapter-card">
          <h3>Rozdział XXIV. Miejsca w Bóżnicy Kraśnickiej i dział spalonego domostwa przy Bramie Lubelskiej (#148–#150)</h3>
          <p>Zwieńczenie Partii 6 (<code>fol. 72r–73r</code>, #148–#150) dokumentuje wewnętrzne stosunki majątkowe gminy żydowskiej w <strong>1731 r.</strong> Po pozwie do Sądów Komisarskich w Zamościu <strong>Ruchoma Zelmanowiczowa</strong> z synem <strong>Maierem Judowiczem</strong> skwitowali <strong>Lewka Michlowicza</strong> ze wszelkich pretensji do dwóch miejsc w Bóżnicy Kraśnickiej (jednego w szkole męskiej przy ścianie północnej, drugiego w bóżnicy białogłowskiej przy murze wschodnim), nabytych po <strong>Judzie Leyzorowiczu</strong> (#148–#149).</p>
          <p>Ostatni skan partii (#150, <code>fol. 73r</code>) otwiera rozmiarkowanie spalonego domostwa na rogu ku Bramie Lubelskiej (z dwoma sklepami dolnymi i browarem), nabytego niegdyś od <strong>Wojciecha Grzymałowskiego</strong> i <strong>Teresy Ubaldzionki</strong> przez <strong>Ayzyka Herszkowica</strong>, pomiędzy jego dziećmi: <strong>Leybusem Ayzykowiczem</strong> oraz <strong>Rochlą</strong> i <strong>Oszyją Moszkowicami</strong> po śmierci brata <strong>Kielmana</strong>.</p>
        </article>'''

analytics_part6 = '''
        <div class="card">
            <div class="card-header"><span>Karta 21 • Skany #126–#134 (1728–1729)</span><span class="tag">Testament Koziny / Taxminata</span></div>
            <p><strong>Zakres:</strong> <code>fol. 61r–65r</code>. Testament Zofii z Jardzików Koziny z 8 V 1729 r. (#129–#132), sprzedaże za Bramą Lubelską i na Błoniu (#126–#128), taxminata łanów Kraśnika (<code>30</code>) i Piasków (<code>50</code>) do dziesięciny oraz zrównanie czynszu piekarzy katolików i Żydów po <code>12 zł</code> (#134).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 22 • Skany #135–#141 (1730)</span><span class="tag">Pożar miasta 1730</span></div>
            <p><strong>Zakres:</strong> <code>fol. 65v–68v</code>. Skutki pożaru zabudowy żydowskiej w 1730 r.: kompromis Z. Zymbłowicza z H. Leybusiowicem (#135), pomiar placu <em>Chylińskiego</em> dla złotnika A. Ickowica (<code>36 × 24</code> łokci, #137–#138), waga kotłów z Wilkołaza (#139) i oblata zapisu hebrajskiego Wigdora Markowica dla córki Sary (#140–#141).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 23 • Skany #142–#148 (1730–1731)</span><span class="tag">Elekcja 1730 / Dekret o łąkę</span></div>
            <p><strong>Zakres:</strong> <code>fol. 69r–72r</code>. Elekcja magistratu i cechmistrzów z 1730 r. (#142), dług T. Jaskiówny (<code>290 zł</code>, #143), cesja karty zastawnej na <code>73 zł 15 gr</code> dla J. Czeleja (#144–#145) oraz dekret przysądzający W. Jesiowi łąkę za spłatą <code>16 zł</code> S. Rymarczykowi (#146–#148).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 24 • Skany #148–#150 (1731)</span><span class="tag">Bóżnica / Brama Lubelska</span></div>
            <p><strong>Zakres:</strong> <code>fol. 72r–73r</code>. Kwitacja R. Zelmanowiczowej dla L. Michlowicza z dwóch miejsc w Bóżnicy Kraśnickiej (męskiej i białogłowskiej, #148–#149) oraz dział spalonego domostwa przy Bramie Lubelskiej po A. Herszkowicu między Leybusem, Rochlą i Oszyją Moszkowicami (#150).</p>
        </div>'''

monograph_html = monograph_prev + monograph_part6
analytics_html = analytics_prev + analytics_part6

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
        "[Księga wieczysta wójtowsko-ławnicza] / Protokół Donacji i Rezygnacji (1709–1749) • Partie 1–6 (skany 1–150 z 318) • Sygn. 35/40/0/1/29"
    )
    .replace(
        "Rozdziały I–XL (Kompletna Monografia)",
        "Rozdziały I–XXIV (Partie 1–6)"
    )
    .replace(
        "Karty 1–40 (Pełna Synteza)",
        "Karty 1–24 (Partie 1–6)"
    )
    .replace(
        "Postęp Indeksacji Jednostki 27",
        "Postęp Indeksacji Jednostki 29"
    )
    .replace(
        "Partie 1–10: 237 / 237 skanów (100% woluminu: metryki, oprawa, fol. 1r–119v) • AP Lublin • AP Lublin",
        "Partie 1–6: 150 / 318 skanów (metryki, oprawa, fol. 1r–73r) • AP Lublin"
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
