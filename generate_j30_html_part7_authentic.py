#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 7 (finalna) Jednostki 30 (skany #1-#176 z 176) — Generator krasnik_j30_kompendium_calosc.html
Generuje kompletne kompendium J30 (176/176 skanów, 589 profili genealogicznych, 0 duplikatów).
"""
import json

with open('/home/ubuntu/workspace/Gen/main_data_j30_part7.json', encoding='utf-8') as f:
    main_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/gen_data_j30_part7.json', encoding='utf-8') as f:
    gen_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/generate_j28_html_part10_authentic.py', encoding='utf-8') as f:
    j28_src = f.read()

with open('/home/ubuntu/workspace/Gen/generate_j30_html_part1_authentic.py', encoding='utf-8') as f:
    j30_p1 = f.read()
with open('/home/ubuntu/workspace/Gen/generate_j30_html_part2_authentic.py', encoding='utf-8') as f:
    j30_p2 = f.read()
with open('/home/ubuntu/workspace/Gen/generate_j30_html_part3_authentic.py', encoding='utf-8') as f:
    j30_p3 = f.read()
with open('/home/ubuntu/workspace/Gen/generate_j30_html_part4_authentic.py', encoding='utf-8') as f:
    j30_p4 = f.read()
with open('/home/ubuntu/workspace/Gen/generate_j30_html_part5_authentic.py', encoding='utf-8') as f:
    j30_p5 = f.read()
with open('/home/ubuntu/workspace/Gen/generate_j30_html_part6_authentic.py', encoding='utf-8') as f:
    j30_p6 = f.read()

def extract_var(src, var_name):
    marker = f"{var_name} = '''"
    s = src.index(marker) + len(marker)
    e = src.index("'''", s)
    return src[s:e]

ns = {}
exec(
    j28_src[:j28_src.index("monograph_html = '''")]
    .replace("main_data_j28_part10.json", "main_data_j30_part7.json")
    .replace("gen_data_j28_part10.json", "gen_data_j30_part7.json"),
    ns
)
head_part = ns['head_part'].replace(
    "Jednostka 28 – Liber Electionum Miasta Kraśnika (1708–1768)",
    "Jednostka 30 – Dekreta, Manifesta, Wizje i Regestra Miasta Kraśnika (1733–1752)"
)

mono_p1 = extract_var(j30_p1, 'monograph_html')
mono_p2 = extract_var(j30_p2, 'monograph_p2')
mono_p3 = extract_var(j30_p3, 'monograph_p3')
mono_p4 = extract_var(j30_p4, 'monograph_p4')
mono_p5 = extract_var(j30_p5, 'monograph_p5')
mono_p6 = extract_var(j30_p6, 'monograph_p6')

anal_p1 = extract_var(j30_p1, 'analytics_html')
anal_p2 = extract_var(j30_p2, 'analytics_p2')
anal_p3 = extract_var(j30_p3, 'analytics_p3')
anal_p4 = extract_var(j30_p4, 'analytics_p4')
anal_p5 = extract_var(j30_p5, 'analytics_p5')
anal_p6 = extract_var(j30_p6, 'analytics_p6')

monograph_p7 = '''
        <article id="rozdzial-25" class="chapter-card">
          <h3>Rozdział XXV. Spory graniczne 1738 r., rezydencje 1747–1748 i rezygnacje na Piasku (#151–#157)</h3>
          <p>Na <code>pag. 76–79</code> (#151–#157) zapisano wyroki z 1746 i 1738 r. (spór <strong>Wojciecha Michotka</strong> i <strong>Andrzeja Pionka</strong> z wdową <strong>Wojciechową Kaweyną</strong> o podcięty płot i łąkę bez czynszu dworskiego, #151–#152; proces <strong>Jana Chodejowskiego</strong> z <strong>Maciejem Frugą</strong> o komorne, #152–#153), a następnie ciąg rotacji rezydencji burmistrzowskich z lat <strong>1747–1748</strong> (<strong>Antoni Petrykowski</strong>, <strong>Grzegorz Pilaszkiewicz</strong>, <strong>Szymon Szankiewicz [Frankiewicz]</strong>, <strong>Wojciech Potokowicz</strong>) oraz cenniki zbóż z 1747 i 1748 r. (#153–#155).</p>
          <p>Ważny blok majątkowy stanowią dwie rezygnacje gruntowe na Przedmieściu Piasku z lipca <strong>1748 r.</strong>: sprzedaż ćwierci roli przez <strong>Jana i Giertrudę Garczynskich</strong> <strong>Jędrzejowi i Ewie Josiom</strong> za <code>50 złp</code> (#155–#156) oraz nabycie przez tychże Garczynskich ćwierci roli <em>Bartoszkowskiej</em> (po zmarłym <strong>Sebastyanie Bartoszku</strong>) z chałupą i stodołą od <strong>Augustyna i Maryanny Piaseckich</strong> za <code>70 złp</code> (#156–#157), potwierdzone intromisją urzędową pod zieloną rózgą przez sługę miejskiego <strong>Jędrzeja Surowiaka</strong>.</p>
        </article>
        <article id="rozdzial-26" class="chapter-card">
          <h3>Rozdział XXVI. Zajazd wyżnicki, kradzież u Ofcykowicza i elekcja 1749 r. (#158–#164)</h3>
          <p>Karty <code>pag. 79v–82v</code> (#158–#164) przynoszą głośną manifestację szlachecką <strong>Macieja Pożyńskiego</strong> przeciw <strong>Jakubowi Krzywińskiemu</strong> o najazd na folwark wyżnicki w obecności towarzysza frejkompanii J.K.M. <strong>Politanskiego</strong> (#158), kontrakt młynarza <strong>Stanisława Krolla</strong> na robotę za <code>4 bite talary</code> (#158–#159) oraz rozbudowaną inkwizycję i surowy dekret w sprawie nocnej kradzieży <code>8 korcy</code> owsa, obrusów i talerza cynowego u <strong>Joksa Ofcykowicza</strong> (sprawcy: <strong>Szymon Cieśla</strong>, <strong>Szymon Kostka</strong>, <strong>Marcin Kędziora</strong> ze Stróży i <strong>Sobek Chmiel</strong> skazani na po <code>50 plag</code>, paser <strong>Izrael Czapnik</strong> na grzywny, #159–#161).</p>
          <p>Na <code>pag. 81–82v</code> odnotowano ponadto <strong>elekcję 11 lutego 1749 r.</strong> (pierwszy burmistrz <strong>Grzegorz Pilaszkiewicz</strong>), sprawę <strong>ks. Jana Kostowskiego</strong> kustosza C.R.L. o sukmanę parobka <strong>Stanisława Wędrowicza</strong> (#162–#163) oraz kondescencję burmistrzów na szkody żołnierskie w życie <strong>Łukasza Młynarczykowskiego</strong> i <strong>Wojciecha Grządki</strong> we wsi Budzyń (#164).</p>
        </article>
        <article id="rozdzial-27" class="chapter-card">
          <h3>Rozdział XXVII. Konflikty cechowe i familijne 1749 r. oraz spadek cen zbóż 1750–1752 (#165–#174)</h3>
          <p>Na <code>pag. 83–87v</code> (#165–#174) utrwalono sprawy karne i majątkowe schyłku <strong>1749 r.</strong>: proces <strong>Marcina Morela</strong> z <strong>Janem Zdybem</strong> o zabicie wieprza (#165), burdę czeladzi szewskiej <strong>Michała Matuszkiewicza</strong> i <strong>Szymona Szaiowskiego</strong> z <strong>Antonim Okoniem</strong> (#165–#166), procesy kredytowe <strong>Szauła Wigdorowicza</strong> (<code>60 zł</code>), <strong>Semy Lapszychy</strong> (<code>31 zł 12 gr</code>) i <strong>Wulwa Leybusiowicza</strong> (<code>16 zł 15 gr</code> + taksa zastawnej sukmany, #167–#168), a także ostry zatarg burmistrza <strong>Grzegorza Pilaszkiewicza</strong> z <strong>Antonim Pilaszkiewiczem</strong> (#168, #170–#171).</p>
          <p>Końcowe karty księgi zamyka gęsta seria notowań rynkowych z okresu adwentu <strong>1749 r.</strong>, zimy <strong>1750 r.</strong> oraz lat <strong>1751–1752</strong> (#169–#174), dokumentująca gwałtowną deflację cen zboża w 1751–1752 r. (spadek żyta z <code>7 zł</code> w 1750 r. do <code>3 zł 15 gr</code> w 1751 r. i owsa do <code>1 zł 21 gr</code> w 1752 r.), uzupełniona o kwit bracki <strong>ks. Szymkowskiego</strong> z 1745 r. oraz ostatnie rotacje rezydencji z <strong>1750 r.</strong> (#173).</p>
        </article>
        <article id="rozdzial-28" class="chapter-card">
          <h3>Rozdział XXVIII. Atestacja Sądu Pokoju z 1827 r. i bilans całej Jednostki 30 (#175–#176)</h3>
          <p>Wolumin zamykają dwie klatki kodykologiczne: <strong>atestacja urzędowa</strong> na <code>pag. 88</code> (#175) podpisana <strong>14 lipca 1827 r.</strong> przez sędziego pokoju powiatu kraśnickiego <strong>J. Dolinowskiego</strong> (nr <code>3076</code> z polecenia Trybunału Cywilnego Województwa Lubelskiego), potwierdzająca oprawę w półskórek, liczbę <code>88</code> kart oraz stan zachowania (nadbutwienie i rozdarcie kart 48, 49, 52), a także końcowa metryka mikrofilmowa WAP Lublin nr <code>110363</code> z <strong>12 września 1959 r.</strong> (#176).</p>
          <p>Pełne opracowanie wszystkich <strong>176 skanów</strong> Jednostki 30 dostarczyło <strong>589 unikalnych profili genealogicznych</strong> (<code>1274/1274</code> podmiotów w 100% zsynchronizowanych, <code>0</code> duplikatów) z lat 1733–1752, ukazujących zarówno funkcjonowanie magistratu, sądów miejskich i cechów, jak i pełne taryfy skarbowe przedmieść (Piasek, Zarzecze, Góry i Podlesie) oraz dwudziestoletnią krzywą cen zbóż na rynku kraśnickim.</p>
        </article>'''

analytics_p7 = '''
        <div class="card">
            <div class="card-header"><span>Karta 25 • Skany #151–#157 (1738, 1746–1748)</span><span class="tag">Piasek / Rezygnacje 1748</span></div>
            <p><strong>Zakres:</strong> <code>pag. 76–79</code>. Wyrok w sprawie płota i łąki (W. Michotek i A. Pionek vs W. Kaweyna), rotacje rezydencji <code>1747–1748</code>, dwie sprzedażne rezygnacje ćwierci roli na Piasku z <strong>1748 r.</strong> (J. Garczynski ↔ J. Joś <code>50 złp</code>; A. Piasecki → J. Garczynski <code>70 złp</code> za rolę Bartoszkowską) oraz rękojmia za W. Chłopczaka.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 26 • Skany #158–#164 (1748–1749)</span><span class="tag">Wyżnica / Kradzież / Budzyń</span></div>
            <p><strong>Zakres:</strong> <code>pag. 79v–82v</code>. Najazd J. Krzywińskiego na folwark wyżnicki, kontrakt młynarza S. Krolla, proces o kradzież <code>8 korcy</code> owsa u J. Ofcykowicza (<code>50 plag</code> i kary na pasera I. Czapnika), <strong>elekcja 11 II 1749 r.</strong> (G. Pilaszkiewicz) oraz wizja szkód żołnierskich w Budzyniu.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 27 • Skany #165–#174 (1745–1752)</span><span class="tag">Deflacja 1751–1752 / Procesy</span></div>
            <p><strong>Zakres:</strong> <code>pag. 83–87v</code>. Spory cechowe (M. Matuszkiewicz vs A. Okoń), długi u S. Wigdorowicza (<code>60 zł</code>), S. Lapszychy i W. Leybusiowicza, zatarg Pilaszkiewiczów oraz <strong>seria 9 targów zbóż (1749–1752)</strong> ukazująca gwałtowny spadek cen w 1751–1752 r. (żyto <code>3 zł 15 gr</code>, owies <code>1 zł 21 gr</code>).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 28 • Skany #175–#176 (1827, 1959)</span><span class="tag">Atestacja 1827 / Komplet 176</span></div>
            <p><strong>Zakres:</strong> <code>pag. 88</code> + metryka końcowa. Atestacja sędziego pokoju <strong>J. Dolinowskiego</strong> z <code>14 VII 1827 r.</code> (nr 3076, 88 kart, półskórek) i metryka mikrofilmu WAP Lublin <code>110363</code> z <code>12 IX 1959 r.</code> — zamknięcie kompletu <strong>176/176 skanów</strong> i <strong>589 profili</strong> J30.</p>
        </div>'''

monograph_html = mono_p1 + mono_p2 + mono_p3 + mono_p4 + mono_p5 + mono_p6 + monograph_p7
analytics_html = anal_p1 + anal_p2 + anal_p3 + anal_p4 + anal_p5 + anal_p6 + analytics_p7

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
        "Kompendium Źródłowe Miasta Kraśnika (1733–1752) • Sygn. 35/40/0/1/30"
    )
    .replace(
        "Archiwum Państwowe w Lublinie • Zespół 35/40/0/1/28z (Akta miasta Kraśnika)",
        "Archiwum Państwowe w Lublinie • Zespół 35/40/0/1/30 (Akta miasta Kraśnika)"
    )
    .replace(
        "Księga wójtowsko-radziecka spraw sądowych (1742–1743) • Partie 1–10 (komplet: skany 1–248 z 248) • Sygn. 35/40/0/1/28z",
        "[Księga ogólna burmistrzowsko-radziecka] / Dekreta, Manifesta, Wizje, Regestra i Symplowe (1733–1752) • Partie 1–7 (komplet: skany 1–176 z 176) • Sygn. 35/40/0/1/30"
    )
    .replace(
        "Rozdziały I–XL (Kompletna Monografia)",
        "Rozdziały I–XXVIII (Kompletna Monografia)"
    )
    .replace(
        "<span>👥</span> Baza Genealogiczna &amp; Słownik Nazwisk",
        "<span>👥</span> Baza Genealogiczna & Słownik Nazwisk"
    )
    .replace(
        "Wersja kompletna (248 / 248 skanów, Partie 1–10)",
        "Wersja kompletna (176 / 176 skanów, Partie 1–7)"
    )
    .replace(
        "Archiwum Państwowe w Lublinie • Sygn. 35/40/0/1/28z • Akta miasta Kraśnika (1742–1743)",
        "Archiwum Państwowe w Lublinie • Sygn. 35/40/0/1/30 • Akta miasta Kraśnika (1733–1752)"
    )
    .replace(
        "Komplet: 248 / 248 skanów (1742–1743) • AP Lublin",
        "Komplet: 176 / 176 skanów (metryki, oprawa, pag. 1–88) • AP Lublin"
    )
    .replace(
        "Baza nazwisk (J28z):",
        "Baza nazwisk (J30):"
    )
    .replace(
        "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990228",
        "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990251"
    )
    .replace(
        "krasnik_j28_kompendium_calosc.html",
        "krasnik_j30_kompendium_calosc.html"
    )
    .replace(
        "krasnik_j28_slownik_genealogiczny.csv",
        "krasnik_j30_slownik_genealogiczny.csv"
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

with open('/home/ubuntu/workspace/Gen/krasnik_j30_kompendium_calosc.html', 'w', encoding='utf-8') as f:
    f.write(html_out)

print(f"Wygenerowano krasnik_j30_kompendium_calosc.html (Komplet 1-7: {len(main_data)} skanów, {len(gen_data)} profili, {total_mentions} wzmianek).")
