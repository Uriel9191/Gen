#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 5 Jednostki 29 (skany #1-#125 z 318) — Generator krasnik_j29_kompendium_calosc.html
w pełnej zgodności z kanonem UI/DOM J40.
"""
import json

with open('/home/ubuntu/workspace/Gen/main_data_j29_part5.json', encoding='utf-8') as f:
    main_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/gen_data_j29_part5.json', encoding='utf-8') as f:
    gen_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/generate_j28_html_part10_authentic.py', encoding='utf-8') as f:
    j28_src = f.read()

ns = {}
exec(j28_src[:j28_src.index("monograph_html = '''")].replace("main_data_j28_part10.json", "main_data_j29_part5.json").replace("gen_data_j28_part10.json", "gen_data_j29_part5.json"), ns)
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

ns_p1, ns_p2, ns_p3, ns_p4 = {}, {}, {}, {}
exec(j29_p1_src[j29_p1_src.index("\nmonograph_html = '''"):j29_p1_src.index("\nmain_data_json = json.dumps")], ns_p1)
exec(j29_p2_src[j29_p2_src.index("\nmonograph_part2 = '''"):j29_p2_src.index("\nmonograph_html = monograph_part1")], ns_p2)
exec(j29_p3_src[j29_p3_src.index("\nmonograph_part3 = '''"):j29_p3_src.index("\nmonograph_html = monograph_prev")], ns_p3)
exec(j29_p4_src[j29_p4_src.index("\nmonograph_part4 = '''"):j29_p4_src.index("\nmonograph_html = monograph_prev")], ns_p4)

monograph_prev = ns_p1['monograph_html'] + ns_p2['monograph_part2'] + ns_p3['monograph_part3'] + ns_p4['monograph_part4']
analytics_prev = ns_p1['analytics_html'] + ns_p2['analytics_part2'] + ns_p3['analytics_part3'] + ns_p4['analytics_part4']

monograph_part5 = '''
        <article id="rozdzial-17" class="chapter-card">
          <h3>Rozdział XVII. Elekcja magistratu z 1722 r., dekret o arendę i transakcje z 1723 r. (#101–#108)</h3>
          <p>Na <code>fol. 48v–52r</code> (#101–#108) po dokończeniu sprzedaży chałupy na Podwalu przez <strong>Matyjasza Nagórnego</strong> burmistrzowi <strong>Kazimierzowi Soleckiemu</strong> za <code>150 zł</code> (#101) wpisano uroczystą elekcję magistratu, cechmistrzów i wójtów przedmiejskich z <strong>1722 r.</strong> (wójt <strong>Kacper Frankiewicz</strong>, prokonsul <strong>Szymon Frankiewicz</strong>, cechmistrzowie kuśnierzy, szewców, krawców, kowali i tkaczy, #102).</p>
          <p>Rok <strong>1723</strong> przynosi dekret komisarski z 27 lutego w sprawie kotlarza <strong>Sebastiana Duraczyńskiego</strong> przeciwko <strong>Antoniemu Mrozowskiemu</strong> o arendę domu (#103), intromisję w Rynku (#104), serię sprzedaży ogrodów (<em>Gołębiowski</em> za <code>15 zł</code>, <em>Rubiszowski</em> za <code>26 zł</code>, <em>Kuczyński</em> na Podlesiu za <code>20 zł</code>, <em>Wołoszyński</em> dla <strong>Andrzeja Boguty</strong> za <code>70 zł</code>, #104–#108) oraz urzędową wagę kotłów z Wilkołaza z <strong>28 sierpnia 1723 r.</strong> (<code>238,5</code> funta miedzi dla arendarza <strong>Zymbla Kapłowicza</strong>, #108).</p>
        </article>
        <article id="rozdzial-18" class="chapter-card">
          <h3>Rozdział XVIII. Rezygnacje na Zarzeczu, spłata Nowaczków i ogród wójta Frankiewicza (1724–1726, #109–#116)</h3>
          <p>Karty <code>fol. 52v–56r</code> (#109–#116) dokumentują rezygnację ćwierci roli <em>Młynarczykowskiej</em> przez <strong>Annę Młynarczykównę</strong> dla <strong>Wojciecha Kawki</strong> (<code>60 zł</code>, #109), sprzedaż ogródka <em>Foxowskiego</em> przez pisarza <strong>Andrzeja Sadowskiego</strong> dla <strong>Benedykta Strzałkowskiego</strong> (<code>36 zł</code>, #110) oraz liczne transakcje na Zarzeczu z <strong>1725 r.</strong>: sprzedaż kwatery półanka przez <strong>Szymona Wiatrka</strong> dla <strong>Grzegorza Rycia</strong> (<code>120 zł</code>, #111–#112), ćwierci <em>Troyczakowskiej</em> dla <strong>Stanisława Broga</strong> (<code>100 zł</code>, #113–#114) i trzeciej części półanka <em>Słownikowskiej</em> dla <strong>Wojciecha Wolaka</strong> (<code>50 zł</code>, #114–#115).</p>
          <p>Ważnym świadectwem relacji rodzinnych jest ugoda i kwit z <strong>1725 r.</strong> (#112), w której bracia <strong>Mikołaj</strong> i <strong>Tomasz Nowaczkowie</strong> spłacają siostrę <strong>Teresę</strong> i szwagra <strong>Wojciecha Wolaczka</strong> kwotą <code>40 zł</code>, „ponieważ mieszkając wedle pogodzić się nie mogli”. W <strong>1726 r.</strong> wójt <strong>Kasper Frankiewicz</strong> z żoną <strong>Ewą Nowacką</strong> sprzedał ogród <em>Piotrowczykowski</em> wedle łąki klasztornej <strong>Andrzejowi Zdybiowi</strong> za <code>80 zł</code> (#115), a <strong>Mateusz Kielacz</strong> niwkę na Górach <strong>Błażejowi Mielcarzowi</strong> za <code>120 zł</code> (#116).</p>
        </article>
        <article id="rozdzial-19" class="chapter-card">
          <h3>Rozdział XIX. Transakcje z 1727 r.: baszta Babia, niwka Stawka i ćwierć na Piasku (#117–#120)</h3>
          <p>Na <code>fol. 56v–58r</code> (#117–#120) zapisano cztery rezygnacje z <strong>1727 r.</strong>: odkupną sprzedaż niwki po nieboszczyku <strong>Sebastianie Studziszku</strong> dla <strong>Marcina Stachowicza</strong> (<code>70 zł</code>, #117), sprzedaż chałupy leżącej przy baszcie nazwanej <em>Babia</em> przez <strong>Wawrzyńca Burzyńskiego</strong> dla <strong>Szymona Dudka</strong> i <strong>Zofii Laskoszówny</strong> (<code>78 zł</code>, #118).</p>
          <p>Następnie bracia rodzeni <strong>Jan</strong> i <strong>Kazimierz Barankowiczowie</strong> z żonami sprzedali niwkę roli <em>Stawka</em> przy gościńcu sandomierskim <strong>Benedyktowi Strzałkowskiemu</strong> za <code>70 zł</code> (#119), a <strong>Jakub Wrótkowski</strong> z <strong>Katarzyną 1. voto Boroniową</strong> zbyli ćwierć roli <em>Boroniowską</em> na Piasku młynarzowi grobelnemu <strong>Andrzejowi Petce</strong> i <strong>Łucji Tokarzównie</strong> za <code>70 zł</code> (#120).</p>
        </article>
        <article id="rozdzial-20" class="chapter-card">
          <h3>Rozdział XX. Rok 1728: elekcja, skup niwki Foxowskiej oraz oblaty kart i kwitów (#121–#125)</h3>
          <p>Ostatnie skany Partii 5 (<code>fol. 58v–60v</code>, #121–#125) otwiera sprzedaż połowy niwki <em>Foxowskiej</em> (dawniej <em>Kowalskiej</em>) na Podlesiu przez <strong>Tomasza Iżewskiego</strong> dla <strong>Jana Potokowicza</strong> (<code>100 zł</code>, #121), po której następuje uroczysta elekcja z <strong>1728 r.</strong> (wójt <strong>Kacper Antoni Frankiewicz</strong>, pięciu cechmistrzów i wójtowie przedmiejscy: <strong>Jan Czelej</strong>, <strong>Stanisław Decyk</strong>, <strong>Szymon Trzaskawka</strong>, #122). Tenże <strong>Jan Potokowicz</strong> dokupił jeszcze od pisarza <strong>Andrzeja Sadowskiego</strong> 1/8 tejże niwki (<code>20 zł</code>, #123) oraz kawałek roli na Górach od <strong>Macieja Łysyka</strong> (<code>42 zł</code>, #124).</p>
          <p>W drugiej części <code>fol. 60r–60v</code> (#124–#125) wpisano trzy cenne oblaty dokumentów prywatnych: skrypt pożyczkowy Żydów <strong>Nofthyna Chemicicza</strong>, <strong>Chai Lachmanówny</strong> i <strong>Estery Lachmanowej Cyruliczki</strong> na <code>500 zł</code> od <strong>Moszka Eliaszowica</strong> (7 VI 1728, prowizja <code>20 zł</code> od sta), kwit <strong>Maryanny Tuderkówny</strong> z 19 XII 1727 r. na <code>22 zł</code> od <strong>Wojciecha Kozy</strong> oraz kwit proboszcza <strong>ks. Szymona Zawackiego</strong> na <code>90 zł</code> wpłacone przez <strong>Augustyna Piotrowczyka</strong> (#125).</p>
        </article>'''

analytics_part5 = '''
        <div class="card">
            <div class="card-header"><span>Karta 17 • Skany #101–#108 (1722–1723)</span><span class="tag">Elekcja 1722 / Kotły</span></div>
            <p><strong>Zakres:</strong> <code>fol. 48v–52r</code>. Elekcja magistratu i cechmistrzów 1722 r. (#102), dekret S. Duraczyńskiego z A. Mrozowskim (#103), sprzedaże ogrodów za Bramą Lubelską i na Podlesiu (#104–#108) oraz ważenie kotłów z Wilkołaza z 28 VIII 1723 r. (<code>238,5</code> funta miedzi, #108).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 18 • Skany #109–#116 (1724–1726)</span><span class="tag">Zarzecze / Nowaczkowie</span></div>
            <p><strong>Zakres:</strong> <code>fol. 52v–56r</code>. Sprzedaże ról na Zarzeczu (<em>Wiatrka</em> <code>120 zł</code>, <em>Troyczakowska</em> <code>100 zł</code>, <em>Słownikowska</em> <code>50 zł</code>), ugoda rodzinna Nowaczków z Wolaczkiem (<code>40 zł</code>, #112) oraz sprzedaż ogrodu <em>Piotrowczykowskiego</em> przez wójta K. Frankiewicza (<code>80 zł</code>, #115).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 19 • Skany #117–#120 (1727)</span><span class="tag">Baszta Babia / Piasek</span></div>
            <p><strong>Zakres:</strong> <code>fol. 56v–58r</code>. Odkupna sprzedaż niwki M. Stachowiczowi (<code>70 zł</code>, #117), sprzedaż chałupy przy baszcie <em>Babia</em> Sz. Dudkowi (<code>78 zł</code>, #118), niwki <em>Stawka</em> B. Strzałkowskiemu (<code>70 zł</code>, #119) oraz ćwierci <em>Boroniowskiej</em> na Piasku A. Petce (<code>70 zł</code>, #120).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 20 • Skany #121–#125 (1728)</span><span class="tag">Elekcja 1728 / Oblaty</span></div>
            <p><strong>Zakres:</strong> <code>fol. 58v–60v</code>. Elekcja magistratu 1728 r. (#122), skup gruntów przez J. Potokowicza (#121, #123–#124), oblata karty żydowskiej N. Chemicicza na <code>500 zł</code> (#124–#125), kwit M. Tuderkówny (<code>22 zł</code>) i kwit proboszcza Sz. Zawackiego (<code>90 zł</code>, #125).</p>
        </div>'''

monograph_html = monograph_prev + monograph_part5
analytics_html = analytics_prev + analytics_part5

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
        "[Księga wieczysta wójtowsko-ławnicza] / Protokół Donacji i Rezygnacji (1709–1749) • Partie 1–5 (skany 1–125 z 318) • Sygn. 35/40/0/1/29"
    )
    .replace(
        "Rozdziały I–XL (Kompletna Monografia)",
        "Rozdziały I–XX (Partie 1–5)"
    )
    .replace(
        "Karty 1–40 (Pełna Synteza)",
        "Karty 1–20 (Partie 1–5)"
    )
    .replace(
        "Postęp Indeksacji Jednostki 27",
        "Postęp Indeksacji Jednostki 29"
    )
    .replace(
        "Partie 1–10: 237 / 237 skanów (100% woluminu: metryki, oprawa, fol. 1r–119v) • AP Lublin • AP Lublin",
        "Partie 1–5: 125 / 318 skanów (metryki, oprawa, fol. 1r–60v) • AP Lublin"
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
