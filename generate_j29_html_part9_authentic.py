#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 9 Jednostki 29 (skany #1-#225 z 318) — Generator krasnik_j29_kompendium_calosc.html
w pełnej zgodności z kanonem UI/DOM J40.
"""
import json

with open('/home/ubuntu/workspace/Gen/main_data_j29_part9.json', encoding='utf-8') as f:
    main_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/gen_data_j29_part9.json', encoding='utf-8') as f:
    gen_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/generate_j28_html_part10_authentic.py', encoding='utf-8') as f:
    j28_src = f.read()

ns = {}
exec(j28_src[:j28_src.index("monograph_html = '''")].replace("main_data_j28_part10.json", "main_data_j29_part9.json").replace("gen_data_j28_part10.json", "gen_data_j29_part9.json"), ns)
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

ns_p1, ns_p2, ns_p3, ns_p4, ns_p5, ns_p6, ns_p7, ns_p8 = {}, {}, {}, {}, {}, {}, {}, {}
exec(j29_p1_src[j29_p1_src.index("\nmonograph_html = '''"):j29_p1_src.index("\nmain_data_json = json.dumps")], ns_p1)
exec(j29_p2_src[j29_p2_src.index("\nmonograph_part2 = '''"):j29_p2_src.index("\nmonograph_html = monograph_part1")], ns_p2)
exec(j29_p3_src[j29_p3_src.index("\nmonograph_part3 = '''"):j29_p3_src.index("\nmonograph_html = monograph_prev")], ns_p3)
exec(j29_p4_src[j29_p4_src.index("\nmonograph_part4 = '''"):j29_p4_src.index("\nmonograph_html = monograph_prev")], ns_p4)
exec(j29_p5_src[j29_p5_src.index("\nmonograph_part5 = '''"):j29_p5_src.index("\nmonograph_html = monograph_prev")], ns_p5)
exec(j29_p6_src[j29_p6_src.index("\nmonograph_part6 = '''"):j29_p6_src.index("\nmonograph_html = monograph_prev")], ns_p6)
exec(j29_p7_src[j29_p7_src.index("\nmonograph_part7 = '''"):j29_p7_src.index("\nmonograph_html = monograph_prev")], ns_p7)
exec(j29_p8_src[j29_p8_src.index("\nmonograph_part8 = '''"):j29_p8_src.index("\nmonograph_html = monograph_prev")], ns_p8)

monograph_prev = (
    ns_p1['monograph_html']
    + ns_p2['monograph_part2']
    + ns_p3['monograph_part3']
    + ns_p4['monograph_part4']
    + ns_p5['monograph_part5']
    + ns_p6['monograph_part6']
    + ns_p7['monograph_part7']
    + ns_p8['monograph_part8']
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
)

monograph_part9 = '''
        <article id="rozdzial-33" class="chapter-card">
          <h3>Rozdział XXXIII. Sumariusz zapisów Konwentu, Bractwa i Szpitala z lat 1641–1695 (#201–#208)</h3>
          <p>Na <code>fol. 98r–101v</code> (#201–#208) kontynuowano wielki sumariusz XVII-wiecznych zapisów wyderkafowych, testamentów i nadań gruntowych na rzecz Konwentu Kraśnickiego, Bractwa Różańca Świętego oraz Szpitala Ubogich z lat <strong>1641–1695</strong>. Po wpisach <strong>Andrzeja Kuczowicza</strong>, <strong>Jana Foxa</strong>, <strong>Marcina Suśca</strong> i <strong>Alberta Giżyka</strong> (#201–#202) odnotowano m.in. legaty <strong>Jana Błaszczaka</strong> i <strong>Andrzeja Królikowskiego</strong> (1648, #202), <strong>Alberta Młotnickiego</strong> (<code>400 fl.</code>, 1654, #203) oraz liczne rezygnacje i zapisy z okresu po wojnach połowy XVII wieku, w tym wójta <strong>Ubalda Janaszkiewicza</strong> (1667, #205), <strong>Alberta Kuczowicza</strong> (<code>50 fl.</code> na Podlesiu), <strong>Macieja Zielińskiego</strong> (<code>200 fl.</code>, #205), <strong>Ewy Starzyńskiej</strong> (#207) i <strong>Aleksandra Michała Galińskiego</strong> (1685–1695, #207–#208).</p>
          <p>Wśród najcenniejszych wpisów ekonomicznych figuruje również zapis starszych <strong>Synagogi Kraśnickiej</strong> z <strong>1695 r.</strong> (#208) na sumę <code>400 fl.</code> (<code>28 fl.</code> rocznego czynszu wyderkafowego) oraz obligacje <strong>Stanisława Kaczorowskiego</strong>, <strong>Baltazara Szafrankowicza</strong> i <strong>Macieja Zyski</strong>.</p>
        </article>
        <article id="rozdzial-34" class="chapter-card">
          <h3>Rozdział XXXIV. Zapisy z lat 1696–1723, suma za zabitego ks. Nieborskiego i obligacje Synagogi (#209–#213)</h3>
          <p>Karty <code>fol. 102r–104r</code> (#209–#213) zamykają sumariusz archiwalny wpisami z lat <strong>1696–1723</strong> oraz przechodzą do właściwej relacji komisarskiej z <strong>1729 r.</strong> Wśród rejestrów czynszowych i obligacji zwraca uwagę zapis <code>200 fl.</code> na kamienicy i majątku z tytułu zadośćuczynienia za zabójstwo <strong>Marcina Nieborskiego</strong> (1709, #210), jak również wykaz zapisów grodzkich <strong>Synagogi Kraśnickiej</strong> na rzecz Konwentu: <code>1000 fl.</code> z <strong>1702 r.</strong>, <code>3000 fl.</code> w grodzie lubelskim z <strong>1704 r.</strong> oraz <code>300 fl.</code> z <strong>1714 r.</strong> (#212).</p>
          <p>W dokumentach przeoratu i prepozytury wymieniono ponadto <strong>ks. Stanisława Józefa Niemowskiego</strong>, <strong>ks. Jana Sienickiego</strong> oraz <strong>Stanisława Rzepeckiego</strong> (#209–#211).</p>
        </article>
        <article id="rozdzial-35" class="chapter-card">
          <h3>Rozdział XXXV. Inkwizycja zbiegłych poddanych, rozdział włościan i wyrok sądu kondescencyjnego z 1729 r. (#214–#223)</h3>
          <p>Kluczową część Partii 9 (<code>fol. 104v–109r</code>, #214–#223) stanowi szczegółowy przebieg rozprawy sądu kondescencyjnego z <strong>1729 r.</strong> w obecności woźnego generalnego <strong>Jakuba Napieraka</strong>, prepozyta ks. <strong>Szymona Zawackiego</strong>, prokonsula <strong>Adama Wilczyńskiego</strong>, wójta <strong>Alberta Frankiewicza</strong> i administratora <strong>N. Jeziorowskiego [? / Jeziorańskiego]</strong>. Przesłuchano poddanych z <strong>Rzeczycy</strong>, <strong>Stróży</strong>, <strong>Budzyna</strong>, <strong>Janowa</strong>, <strong>Wilkołaza</strong>, <strong>Lwowa</strong> i przedmieść kraśnickich (#214–#215), m.in. <strong>Bartłomieja Moskalika</strong>, <strong>Mikołaja Maika</strong>, <strong>Jakuba Kozaka</strong>, <strong>Jakuba Trelę</strong> i <strong>Jakuba Maziarzczyka</strong>, po czym komisja podzieliła spornych chłopów między <strong>Ordynację Zamoyską</strong> a <strong>Konwent Kraśnicki</strong>.</p>
          <p>W dalszej części wyroku (#216–#223) rozstrzygnięto spory o łąki <em>Brykowską</em> i <em>Zadrzykowską</em>, <code>4</code> domy przy ul. Sandomierskiej (w tym dawne stajnie rotmistrza tatarskiego i grunty <strong>Wawrzyńca Michorka</strong> oraz <strong>Braci Wardęgów</strong>), skontrolowano <code>3806 fl.</code> wyderkafów od <strong>1611 r.</strong> i uznano <code>1025 fl.</code> legatów na <code>7%</code>, zasądzono <code>52</code> korce mąki ze Stróży (lub <code>200 fl.</code> ekwiwalentu), a także uregulowano cło (<em>Theloneum</em>) i opłaty jarmarczne (<em>Foralia</em>) z udziałem Żydów oraz podpisami komisarzy <strong>Andrzeja Michała Cichowskiego</strong>, <strong>Michała Trzcińskiego</strong> i <strong>Andrzeja Korzmana</strong> (#223).</p>
        </article>
        <article id="rozdzial-36" class="chapter-card">
          <h3>Rozdział XXXVI. Powrót do wpisów miejskich z 1734 r.: rezygnacja chałupy Soleckiej i sprawa Tyrawskiej (#224–#225)</h3>
          <p>Na <code>fol. 109v–110r</code> (#224–#225) księga powraca do bieżących akt wójtowsko-ławniczych z <strong>1734 r.</strong> Przed sądem stanęła <strong>Kazimierzowa Solecka</strong>, sprzedając i rezygnując swoją chałupę z gruntem <strong>Mikołajowi Przepadzie</strong> i jego żonie <strong>Agnieszce</strong> za sumę <code>80 zł</code>, przy czym intromisji dokonano w obecności burmistrza <strong>Adama Wilczyńskiego</strong> (#224–#225).</p>
          <p>Na skanie #225 wpisano również protestację i oświadczenie <strong>Agnieszki Woytowiczki Tyrawskiej</strong>, która ze względu na wyjazd męża i ciężar zaległego podatku podymnego złożyła formalną deklarację majątkową przed urzędem miejskim (dokończenie w Partii 10).</p>
        </article>'''

analytics_part9 = '''
        <div class="card">
            <div class="card-header"><span>Karta 33 • Skany #201–#208 (1641–1695)</span><span class="tag">Sumariusz XVII w. (cz. 3)</span></div>
            <p><strong>Zakres:</strong> <code>fol. 98r–101v</code>. Zapisy wyderkafowe z lat 1641–1695: m.in. A. Kuczowicz (#201), A. Młotnicki (#203), wójt U. Janaszkiewicz i A. Kuczowicz (#205), A. M. Galiński (#207) oraz zapis Synagogi Kraśnickiej na <code>400 fl.</code> (1695, #208).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 34 • Skany #209–#213 (1696–1723)</span><span class="tag">Sumariusz XVII/XVIII w. (cz. 4)</span></div>
            <p><strong>Zakres:</strong> <code>fol. 102r–104r</code>. Kontynuacja rejestru z lat 1696–1723: zapis <code>200 fl.</code> za zabójstwo M. Nieborskiego (1709, #210) oraz grodzkie obligacje Synagogi Kraśnickiej na <code>1000 fl.</code> (1702), <code>3000 fl.</code> (1704) i <code>300 fl.</code> (1714, #212).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 35 • Skany #214–#223 (1729)</span><span class="tag">Wyrok Kondescencyjny 1729</span></div>
            <p><strong>Zakres:</strong> <code>fol. 104v–109r</code>. Przesłuchania i rozdział poddanych (#214–#215), spór o łąki <em>Brykowską</em> i <em>Zadrzykowską</em>, 4 domy przy ul. Sandomierskiej, rewizja <code>3806 fl.</code> wyderkafów (<code>1025 fl.</code> uznane na <code>7%</code>), <code>52</code> korce mąki ze Stróży oraz <em>Theloneum</em> i <em>Foralia</em> z podpisami komisarzy (#223).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 36 • Skany #224–#225 (1734)</span><span class="tag">Akta miejskie 1734</span></div>
            <p><strong>Zakres:</strong> <code>fol. 109v–110r</code>. Sprzedaż chałupy Kazimierzowej Soleckiej dla Mikołaja i Agnieszki Przepadów za <code>80 zł</code> z intromisją burmistrza A. Wilczyńskiego oraz oświadczenie Agnieszki Woytowiczki Tyrawskiej w sprawie wyjazdu męża i podymnego.</p>
        </div>'''

monograph_html = monograph_prev + monograph_part9
analytics_html = analytics_prev + analytics_part9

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
        "[Księga wieczysta wójtowsko-ławnicza] / Protokół Donacji i Rezygnacji (1709–1749) • Partie 1–9 (skany 1–225 z 318) • Sygn. 35/40/0/1/29"
    )
    .replace(
        "Rozdziały I–XL (Kompletna Monografia)",
        "Rozdziały I–XXXVI (Partie 1–9)"
    )
    .replace(
        "Karty 1–40 (Pełna Synteza)",
        "Karty 1–36 (Partie 1–9)"
    )
    .replace(
        "Postęp Indeksacji Jednostki 27",
        "Postęp Indeksacji Jednostki 29"
    )
    .replace(
        "Partie 1–10: 237 / 237 skanów (100% woluminu: metryki, oprawa, fol. 1r–119v) • AP Lublin • AP Lublin",
        "Partie 1–9: 225 / 318 skanów (metryki, oprawa, fol. 1r–110r) • AP Lublin"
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
