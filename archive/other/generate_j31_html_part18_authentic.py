#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 18 Jednostki 31 (skany #1-#450 z 497) — Generator krasnik_j31_kompendium_calosc.html
Generuje pełne kompendium J31 dla Partii 1-18 (450 skanów, 1228 profili genealogicznych, 0 duplikatów).
"""
import json

with open('/home/ubuntu/workspace/Gen/main_data_j31_part18.json', encoding='utf-8') as f:
    main_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/gen_data_j31_part18.json', encoding='utf-8') as f:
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

def extract_var(src, var_name):
    marker = f"{var_name} = '''"
    s = src.index(marker) + len(marker)
    e = src.index("'''", s)
    return src[s:e]

ns = {}
exec(
    j28_src[:j28_src.index("monograph_html = '''")]
    .replace("main_data_j28_part10.json", "main_data_j31_part18.json")
    .replace("gen_data_j28_part10.json", "gen_data_j31_part18.json"),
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

monograph_p18 = '''
        <article id="rozdzial-69" class="chapter-card">
          <h3>Rozdział LXIX. Włamanie do sklepu zięcia (1300 zł), proces Jędrzeja Leśniowskiego z Józefowa i kontusz w Ożarowie (sierpień 1744, #426–#431)</h3>
          <p>Na <code>pag. 208v–211</code> (#426–#431) odroczono proces <strong>Marcina Morela</strong> z <strong>Adamem Pefsoniakiem</strong> do powrotu ze żniw <strong>Wilgoczanki</strong> w sprawie jej depozytu (<code>60 czerwonych zł</code> i <code>4 tynfy</code>, #426), wprowadzono <strong>Antoniego i Elżbietę Szulcińskich</strong> na ogród <em>Partyczyński</em> za <code>24 zł</code> (#427) oraz spisano dramatyczną manifestację i wizję urzędową po włamaniu <strong>Abcia Moskowicza</strong> z żoną <strong>Leją Abciową</strong> do sklepu zięcia <strong>Eliasza Herszkowicza</strong> w biały dzień podczas kongresu (skradziono skrzynię z <code>20 czerwonymi zł</code>, pierścień za <code>6 czerwonych zł</code> i membrany na <code>1300 zł</code>; wizytowali administrator <strong>Kamiński</strong>, wójt <strong>Szymon Marszałek</strong>, rezydent <strong>Antoni Petrykowski</strong> i ławnicy <strong>Mikołaj Grzymek</strong> oraz <strong>Maciej Latoszowicz</strong>, #427–#428).</p>
          <p>Równocześnie mieszczanin z Józefowa <strong>Jędrzej Leśniowski</strong> oczyścił się urzędowym testimonium z <strong>Wielkiego Opatowa</strong> (z <code>24 lipca 1744 r.</code>) z zarzutu kradzieży kontusza w <strong>Ożarowie</strong>, wygrywając proces przeciw kramarzowi <strong>Józefowi Ziółkowskiemu</strong> i <strong>Michałowi Nowickiemu</strong> (#429–#430).</p>
        </article>
        <article id="rozdzial-70" class="chapter-card">
          <h3>Rozdział LXX. Bójka pod domem Pefsoniaka, proces Macieja Fruga ze ślusarzem i droga do winiarni (wrzesień 1744, #432–#436)</h3>
          <p>Karty <code>pag. 211v–213v</code> (#432–#436) dokumentują wizję szkód w ogrodzie <strong>Maryanny Strzałkowskiej</strong> (#432), bójkę <strong>Jędrzeja Kępy</strong> z braćmi <strong>Janem i Antonim Okoniami</strong> (zeznania <strong>Józefa Godowskiego</strong>, <strong>Michała Pefsoniaka</strong> i <strong>Antoniego Szulcińskiego</strong>, #432–#433), skargę <strong>Jakuba Bieleckiego</strong> na dziewczynę <strong>Sebastiana Kozaka</strong> za okaleczenie cielęcia sierpem w życie (#433) oraz głośny proces <strong>Macieja Fruga</strong> przeciw ślusarzowi <strong>Jakubowi Wojciechowskiemu</strong> i jego żonie o zniewagi („ty pieczkosiu pokaż mi metrykę”; zeznania <strong>Walentego Rogulskiego</strong> i <strong>Leybusia Eliaszowicza</strong>; zakończony wyrokiem <code>7 grzywien</code> i zapisem vadium <code>12 grzywien</code>, #433–#436).</p>
          <p>Na tej samej karcie (<code>pag. 213</code>, #435) deputowani urzędowi nakazali <strong>Jakubowi Wojciechowskiemu</strong> rozrzucenie zagrodzenia drogi prowadzącej do winiarni <strong>Berka Markowicza</strong> i <strong>Eliasza Moskowicza</strong>, a także oszacowano pokaleczoną świnię <strong>Antoniego Tokarczyka</strong> zbitą luśnią przez <strong>Jakuba Bieleckiego</strong> (#435–#436).</p>
        </article>
        <article id="rozdzial-71" class="chapter-card">
          <h3>Rozdział LXXI. Zapis sznura młynarzowi Szubartowskiemu, niwka Kanaszkowska i budowa Stanisława Relgi (październik 1744, wzm. 1745, #437–#443)</h3>
          <p>Na <code>pag. 214–217</code> (#437–#443) <strong>Błażej Jedeniarz</strong> odstąpił sznur roli za <code>7 zł</code> młynarzowi podmłyńskiemu <strong>Janowi Szubartowskiemu</strong> (#437–#438), zaprzysiężono obdukcję magistra stolarskiego <strong>Walentego Rozmarynowskiego</strong> pobitego przez <strong>Macieja Latoszowicza</strong> i <strong>Antoniego Okonia</strong> (#438–#439), a rezydent i cechmistrz kowalski <strong>Antoni Petrykowski</strong> złożył manifestację przeciw deputatowi <strong>Szymonowi Szankiewiczowi</strong> o zniewagę u Żydówki Łaskowej (#439).</p>
          <p>W sprawach majątkowych <strong>Szymon Dudek</strong> procesował się z <strong>Maciejem Kidaczem</strong> o niwkę <em>Kanaszkowską</em> (z powołaniem się na spłatę <code>75 zł</code> długu za <strong>Stanisława Koczana</strong> panu <strong>Boryszowskiemu</strong>, #439–#440), wdowa <strong>Maryanna Rodzonkowa</strong> z Zarzecza wydzierżawiła niwkę <em>Pysikowską</em> na Górach Janowi Czubartowskiemu (#441), Żydzi <strong>Jankiel Słomowicz</strong> i <strong>Jeyza Matyaszek</strong> rozliczyli się ze <strong>Stanisławem Relgą</strong> z Urzędowa z kontraktu budowlanego na <code>48 zł</code> (#442), a sąd podzielił niwkę <em>Ślusarzowską</em> między <strong>Augustyna Piaseckiego</strong> a <strong>Jana Bogutę</strong> (#443).</p>
        </article>
        <article id="rozdzial-72" class="chapter-card">
          <h3>Rozdział LXXII. Libertacja pogorzelca, ucieczka terminatora i napad z Wyżnicy na szewców janowskich (listopad 1744, #444–#450)</h3>
          <p>Ostatnie karty partii (<code>pag. 217v–220v</code>, #444–#450) otwierają sprawy o kurę szpitalnika synagogi <strong>Szymona</strong> (#444), libertacja podatkowa na 60 niedziel dla nowobudującego się pogorzelca <strong>Wojciecha Troyczaka</strong> (#445) oraz spór <strong>Wawrzyńca Jazdzyka</strong> z macochą o zasługi żniwne i równy dział spadkowy (#445–#446). Rozstrzygnięto też sprawę terminatora <strong>Augustyna Jazdzyka</strong> z <strong>Wawrzyńcem Pefsoniakiem</strong> o żupan i pas zatrzymane w depozycie u cechmistrza (#447) oraz przyjęto rękojmię <strong>Adama Pefsoniaka</strong> i <strong>Józefa Godowskiego</strong> za <strong>Michała Pefsoniaka</strong> osadzonego za skóry <strong>WJM Pana Wybranowskiego</strong> (#448).</p>
          <p>Kulminacją partii jest dramatyczna relacja z <code>12 listopada 1744 r.</code> (#449–#450): pracowici <strong>Jakub i Stanisław Lazarzowie ze wsi Wyżnicy</strong> z grupą chłopów napadli z pałkami na powracających z jarmarku szewców z <strong>Janowa</strong> (cechmistrza <strong>Jędrzeja Piaseckiego</strong>, <strong>Jakuba Życia</strong>, <strong>Sebastiana Grabosia</strong>, <strong>Wojciecha Brożka</strong> i <strong>Kazimierza Wszelakiego</strong>) oraz mieszczanina z <strong>Modliborzyc</strong> <strong>Pawła Kowalusa</strong> z córką <strong>Agnieszką</strong>, bijąc ich do krwi i rabując buty, żupan, płachty i pieniądze.</p>
        </article>'''

analytics_p18 = '''
        <div class="card">
            <div class="card-header"><span>Karta 69 • Skany #426–#431 (VIII 1744)</span><span class="tag">Włamanie na 1300 zł / Opatów i Józefów</span></div>
            <p><strong>Zakres:</strong> <code>pag. 208v–211</code>. Sprawa depozytu Wilgoczanki (<code>60 czerwonych zł</code>), wizja po włamaniu Abcia Moskowicza do sklepu zięcia Eliasza (membrany na <code>1300 zł</code>) oraz oczyszczenie Jędrzeja Leśniowskiego z Józefowa testimonium z Wielkiego Opatowa.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 70 • Skany #432–#436 (IX 1744)</span><span class="tag">Ślusarz Wojciechowski / Droga do winiarni</span></div>
            <p><strong>Zakres:</strong> <code>pag. 211v–213v</code>. Bójka J. Kępy z Okoniami, proces M. Fruga ze ślusarzem J. Wojciechowskim o „metrykę” i partactwo (zapis vadium <code>12 grzywien</code>), otwarcie drogi do winiarni żydowskiej oraz taksa świni zbitej luśnią.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 71 • Skany #437–#443 (X 1744, wzm. 1745)</span><span class="tag">Młynarz Szubartowski / Budowa Relgi</span></div>
            <p><strong>Zakres:</strong> <code>pag. 214–217</code>. Zapis sznura młynarzowi J. Szubartowskiemu (<code>7 zł</code>), manifestacja cechmistrza A. Petrykowskiego przeciw Sz. Szankiewiczowi, spór o niwkę Kanaszkowską oraz rozliczenie budowlane Żydów ze S. Relgą z Urzędowa (<code>48 zł</code>).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 72 • Skany #444–#450 (XI 1744)</span><span class="tag">Libertacja / Napad z Wyżnicy</span></div>
            <p><strong>Zakres:</strong> <code>pag. 217v–220v</code>. 60-niedzielna libertacja pogorzelca W. Troyczaka, sprawa terminatora A. Jazdzyka oraz wielki napad braci Lazarzów ze wsi Wyżnicy na szewców janowskich i P. Kowalusa z Modliborzyc.</p>
        </div>'''

monograph_html = mono_p1 + mono_p2 + mono_p3 + mono_p4 + mono_p5 + mono_p6 + mono_p7 + mono_p8 + mono_p9 + mono_p10 + mono_p11 + mono_p12 + mono_p13 + mono_p14 + mono_p15 + mono_p16 + mono_p17 + monograph_p18
analytics_html = anal_p1 + anal_p2 + anal_p3 + anal_p4 + anal_p5 + anal_p6 + anal_p7 + anal_p8 + anal_p9 + anal_p10 + anal_p11 + anal_p12 + anal_p13 + anal_p14 + anal_p15 + anal_p16 + anal_p17 + analytics_p18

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
        "Księga dekretów urzędu wójtowskiego i ławniczego (1738–1745) • Partie 1–18 (skany 1–450 z 497) • Sygn. 35/40/0/1/31"
    )
    .replace(
        "Rozdziały I–XL (Kompletna Monografia)",
        "Rozdziały I–LXXII (Partie 1–18)"
    )
    .replace(
        "<span>👥</span> Baza Genealogiczna &amp; Słownik Nazwisk",
        "<span>👥</span> Baza Genealogiczna & Słownik Nazwisk"
    )
    .replace(
        "Wersja kompletna (248 / 248 skanów, Partie 1–10)",
        "Partie 1–18 (450 / 497 skanów)"
    )
    .replace(
        "Archiwum Państwowe w Lublinie • Sygn. 35/40/0/1/28z • Akta miasta Kraśnika (1742–1743)",
        "Archiwum Państwowe w Lublinie • Sygn. 35/40/0/1/31 • Akta miasta Kraśnika (1738–1745)"
    )
    .replace(
        "Partie 1–10: 237 / 237 skanów (100% woluminu: metryki, oprawa, fol. 1r–119v) • AP Lublin • AP Lublin",
        "Partie 1–18: 450 / 497 skanów (metryki, okładka, pag. 1–220v) • AP Lublin"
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

print(f"Wygenerowano krasnik_j31_kompendium_calosc.html (Partie 1-18: {len(main_data)} skanów, {len(gen_data)} profili, {total_mentions} wzmianek).")
