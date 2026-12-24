#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 15 Jednostki 31 (skany #1-#375 z 497) — Generator krasnik_j31_kompendium_calosc.html
Generuje pełne kompendium J31 dla Partii 1-15 (375 skanów, 1036 profili genealogicznych, 0 duplikatów).
"""
import json

with open('/home/ubuntu/workspace/Gen/main_data_j31_part15.json', encoding='utf-8') as f:
    main_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/gen_data_j31_part15.json', encoding='utf-8') as f:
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

def extract_var(src, var_name):
    marker = f"{var_name} = '''"
    s = src.index(marker) + len(marker)
    e = src.index("'''", s)
    return src[s:e]

ns = {}
exec(
    j28_src[:j28_src.index("monograph_html = '''")]
    .replace("main_data_j28_part10.json", "main_data_j31_part15.json")
    .replace("gen_data_j28_part10.json", "gen_data_j31_part15.json"),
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

monograph_p15 = '''
        <article id="rozdzial-57" class="chapter-card">
          <h3>Rozdział LVII. Masa upadłościowa Jakuba Gorayskiego, długi Adama Pefsoniaka i bójka na Piasku (kwiecień–czerwiec 1743, wzm. 1732, 1742, #351–#360)</h3>
          <p>Na <code>pag. 171–175v</code> (#351–#360) <strong>Marcin i Zofia Ćwiekowie</strong> potwierdzili obligację z <code>1732 r.</code> na rzecz <strong>Bartłomieja i Maryanny Rzadkowskich</strong> (<code>60 zł</code> na niwce <em>Ćwiekowskiej</em>, #351), a <strong>Bartłomiej i Marcin Zdybowie</strong> pokwitowali <strong>Antoniego i Zofię Tokarczyków</strong> z ćwierci <em>Zdybiowskiej</em> na Górach (#353). W obecności marszałka Zamku Zamoyskiego <strong>JM Pana Blumberga</strong> i administratora <strong>Kamińskiego</strong> otaksowano chałupkę zadłużonego rzeźnika <strong>Jakuba Gorayskiego</strong> na <code>150 zł</code> (przez magistra ciesielskiego <strong>Michała Szyszkę</strong>), rozdzielając sumę między wierzycieli (m.in. poddany Woronicza, chłopi z Popkowic i Polichny, ks. Proboszcz) i wprowadzając nabywców <strong>Leybę Markowicza</strong> z <strong>Brandlą Nachymowiczówną</strong> (#352–#353, #356).</p>
          <p>Seria wyroków przeciw <strong>Adamowi Pefsoniakowi</strong> objęła długi wobec <strong>Szachny Bakałarza</strong> (<code>79 zł 23 gr</code>), <strong>Mośka Chaimowicza</strong> (<code>32 zł 9 gr</code>), <strong>Wulfa Ickowicza</strong> (<code>20 zł 23,5 gr</code>), <strong>Berka Markowicza</strong> i <strong>Nawtolego Leyzorowicza</strong> (#354–#357). W sprawach obyczajowych i rodzinnych obroniono testament <strong>Pawła Wiatrka</strong> dla wdowy z trojgiem dziatek przeciw pasierbowi <strong>Janowi Wiatrkowi</strong> (#357–#358) oraz osądzono bójkę <strong>Klary Łapiny</strong> z <strong>Maciejem Łapką</strong> na Piasku (#358–#359).</p>
        </article>
        <article id="rozdzial-58" class="chapter-card">
          <h3>Rozdział LVIII. Wielka inkwizycja dwunastu świadków w sprawie obłąkania Herszka Oszyiowicza (czerwiec 1743, #361–#366)</h3>
          <p>Karty <code>pag. 176–178v</code> (#361–#366) stanowią jeden z najcenniejszych dokumentów historii medycyny i mentalności w kraśnickich księgach sądowych. Na 6 szczegółowych punktów przesłuchano kolejno <strong>sześciu świadków katolickich</strong> (<strong>Jan Fissier</strong>, <strong>Kazimierz Pilaszkiewicz</strong>, <strong>Andrzej Strzelecki</strong>, <strong>Magdalena Pilaszkiewiczowa</strong>, <strong>Wawrzyniec Zawadzki</strong>, <strong>Grzegorz Pilaszkiewicz</strong>) oraz <strong>sześciu świadków żydowskich</strong> (<em>Testes ex Judeis</em>: <strong>Szachna Moskowicz</strong>, <strong>Nawtole Leyzorowicz</strong>, <strong>Abus Mojżeszowicz</strong>, <strong>Gierszon Calowicz</strong>, <strong>Morska Abramowicz</strong>, <strong>Berek Maierowicz</strong>).</p>
          <p>Wszyscy zeznali zgodnie o głębokiej chorobie psychicznej i melancholii <strong>Herszka Oszyiowicza</strong> po Wielkiej Nocy 1743 r.: skoku do piwnicy (skąd wyciągano go przy dziewięciu świecach), próbach utopienia się w studni u łaźni, wyrywaniu włosów i pejsaków, łamaniu ławki Mortkowej w bożnicy i gryzieniu rzemiennych pacierzy zębami, a także o radzie przybysza z <strong>Rawicza</strong>, by wysłać chorego do doktorów rawickich (#361–#366).</p>
        </article>
        <article id="rozdzial-59" class="chapter-card">
          <h3>Rozdział LIX. Novus Annus 1744: taksy zastawów, karta ks. Kowalskiego i spór o sól pańską (styczeń–luty 1744, wzm. 1743, #367–#371)</h3>
          <p>Pod nagłówkiem <strong>NOVUS ANNUS 1744</strong> (<code>pag. 179–181</code>, #367–#371) skazano <strong>Macieja Frugę</strong> i <strong>Antoniego Tokarczyka</strong> za zabicie wieprzaka <strong>Pawła Świetlińskiego</strong> (#367), a wójt Gór i Podlesia <strong>Tomasz Tokarczyk</strong> oskarżył <strong>Wojciecha Zakowskiego</strong> o niepłacenie za dwie miarki soli pańskiej (#368). Sąd rozstrzygnął również sprawę pożyczki u Żydówki <strong>Boruchowej</strong> między <strong>Augustynem Piotrowczykiem</strong> a <strong>Stanisławem Kiliankiem</strong> (#369) i zapisał wzajemne manifestacje <strong>Macieja Latoszowicza</strong> i <strong>Franciszka Potokowicza</strong> (#370).</p>
          <p>Zapisano także dwie szczegółowe taksy zastawów: rzeczy <strong>Michała Pefsoniaka</strong>, <strong>Jakuba Latoszowicza</strong> i wdowy <strong>Truskawińskiej</strong> u <strong>Lewkowej wdowy</strong> (#367–#368) oraz kontusza karmazynowego i żupana gradetorowego <strong>ks. M. Kowalskiego</strong> prepozyta modliborzyckiego (z karty z <code>9 grudnia 1743 r.</code> dla <strong>Szmula Wigdorowicza</strong>, otaksowanych w domu wójta <strong>Szymona Szankiewicza</strong>, #370–#371).</p>
        </article>
        <article id="rozdzial-60" class="chapter-card">
          <h3>Rozdział LX. Ćwierć Szadzikowska na Zarzeczu, niwka Żmindińska (wzm. 1717) i komplanacja Bartoszkowska (luty–marzec 1744, #371–#375)</h3>
          <p>Ostatnie karty partii (<code>pag. 181–183</code>, #371–#375) dokumentują obrót ziemią na przedmieściach Kraśnika. <strong>Franciszek i Agnieszka Jazdzykowie</strong> sprzedali niwkę <em>Jazdzykowską</em> z chałupą <strong>Józefowi Gąsce</strong> za <code>95 zł</code> (#371–#372), a <strong>Stanisław Kilianek</strong> i <strong>Augustyn Piotrowczyk</strong> porozumieli się w sprawie ćwierci <em>Szadzikowskiej</em> na Zarzeczu (po zmarłym <strong>Kazimierzu Kilianku</strong> i zaginionej córce <strong>Marynie</strong>), sprzedając ją <strong>Kazimierzowi Ćwiece</strong> za <code>42 zł</code> (#372–#373).</p>
          <p>Na <code>pag. 182v–183</code> (#374–#375) <strong>Marcin i Zofia Ćwiekowie</strong> sprzedali wójtowi <strong>Szymonowi Szankiewiczowi</strong> połowę niwki <em>Żmindińskiej</em> za <code>32 zł 15 gr</code> (z odwołaniem do spłaty <code>65 zł</code> długu <strong>Michała Zmindy</strong> przez <strong>Jana Kępę</strong> dzierżawcy <strong>Andrzejowi Boryszowskiemu</strong> w <code>1717 r.</code>), a <strong>Augustyn Piasecki</strong> z <strong>Maryanną Bartoszkówną</strong> oraz <strong>Jan Garczyński</strong> z <strong>Gertrudą</strong> (1 voto za zmarłym bezpotomnie <strong>Sebastianem Bartoszkiem</strong>) przystąpili do komplanacji o pustą ćwierć <em>Bartoszkowską</em> na Rzeczycy (#375).</p>
        </article>'''

analytics_p15 = '''
        <div class="card">
            <div class="card-header"><span>Karta 57 • Skany #351–#360 (IV–VI 1743, wzm. 1732)</span><span class="tag">Masa Gorayskiego / Długi Pefsoniaka</span></div>
            <p><strong>Zakres:</strong> <code>pag. 171–175v</code>. Taksa chałupki Jakuba Gorayskiego (<code>150 zł</code>) przy marszałku Blumbergu, seria wyroków na Adama Pefsoniaka, obrona testamentu Pawła Wiatrka oraz bójka Klary Łapiny na Piasku.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 58 • Skany #361–#366 (VI 1743)</span><span class="tag">12 świadków o obłąkaniu H. Oszyiowicza</span></div>
            <p><strong>Zakres:</strong> <code>pag. 176–178v</code>. Niezwykła inkwizycja 6 świadków katolickich i 6 żydowskich o chorobie psychicznej Herszka Oszyiowicza (skok do piwnicy, szukanie przy 9 świecach, ławka w bożnicy, doktorzy w Rawiczu).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 59 • Skany #367–#371 (I–II 1744, wzm. 1743)</span><span class="tag">Novus Annus 1744 / Taksy sukien</span></div>
            <p><strong>Zakres:</strong> <code>pag. 179–181</code>. Otwarcie roku 1744, spór wójta Gór o sól pańską, taksy zastawów u Lewkowej wdowy oraz wycena żupana i kontusza ks. M. Kowalskiego z Modliborzyc w domu wójta Szankiewicza.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 60 • Skany #372–#375 (III 1744, wzm. 1717, 1741)</span><span class="tag">Niwka Żmindińska / Ćwierć Bartoszkowska</span></div>
            <p><strong>Zakres:</strong> <code>pag. 181v–183</code>. Sprzedaż ćwierci Szadzikowskiej na Zarzeczu (<code>42 zł</code>), sprzedaż połowy niwki Żmindińskiej wójtowi Szankiewiczowi (wzm. z <code>1717 r.</code>) oraz komplanacja o ćwierć Bartoszkowską na Rzeczycy.</p>
        </div>'''

monograph_html = mono_p1 + mono_p2 + mono_p3 + mono_p4 + mono_p5 + mono_p6 + mono_p7 + mono_p8 + mono_p9 + mono_p10 + mono_p11 + mono_p12 + mono_p13 + mono_p14 + monograph_p15
analytics_html = anal_p1 + anal_p2 + anal_p3 + anal_p4 + anal_p5 + anal_p6 + anal_p7 + anal_p8 + anal_p9 + anal_p10 + anal_p11 + anal_p12 + anal_p13 + anal_p14 + analytics_p15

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
        "Księga dekretów urzędu wójtowskiego i ławniczego (1738–1745) • Partie 1–15 (skany 1–375 z 497) • Sygn. 35/40/0/1/31"
    )
    .replace(
        "Rozdziały I–XL (Kompletna Monografia)",
        "Rozdziały I–LX (Partie 1–15)"
    )
    .replace(
        "<span>👥</span> Baza Genealogiczna &amp; Słownik Nazwisk",
        "<span>👥</span> Baza Genealogiczna & Słownik Nazwisk"
    )
    .replace(
        "Wersja kompletna (248 / 248 skanów, Partie 1–10)",
        "Partie 1–15 (375 / 497 skanów)"
    )
    .replace(
        "Archiwum Państwowe w Lublinie • Sygn. 35/40/0/1/28z • Akta miasta Kraśnika (1742–1743)",
        "Archiwum Państwowe w Lublinie • Sygn. 35/40/0/1/31 • Akta miasta Kraśnika (1738–1745)"
    )
    .replace(
        "Partie 1–10: 237 / 237 skanów (100% woluminu: metryki, oprawa, fol. 1r–119v) • AP Lublin • AP Lublin",
        "Partie 1–15: 375 / 497 skanów (metryki, okładka, pag. 1–183) • AP Lublin"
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

print(f"Wygenerowano krasnik_j31_kompendium_calosc.html (Partie 1-15: {len(main_data)} skanów, {len(gen_data)} profili, {total_mentions} wzmianek).")
