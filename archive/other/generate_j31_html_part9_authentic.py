#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 9 Jednostki 31 (skany #1-#225 z 497) — Generator krasnik_j31_kompendium_calosc.html
Generuje pełne kompendium J31 dla Partii 1-9 (225 skanów, 627 profili genealogicznych, 0 duplikatów).
"""
import json

with open('/home/ubuntu/workspace/Gen/main_data_j31_part9.json', encoding='utf-8') as f:
    main_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/gen_data_j31_part9.json', encoding='utf-8') as f:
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

def extract_var(src, var_name):
    marker = f"{var_name} = '''"
    s = src.index(marker) + len(marker)
    e = src.index("'''", s)
    return src[s:e]

ns = {}
exec(
    j28_src[:j28_src.index("monograph_html = '''")]
    .replace("main_data_j28_part10.json", "main_data_j31_part9.json")
    .replace("gen_data_j28_part10.json", "gen_data_j31_part9.json"),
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

anal_p1 = extract_var(j31_p1, 'analytics_html')
anal_p2 = extract_var(j31_p2, 'analytics_p2')
anal_p3 = extract_var(j31_p3, 'analytics_p3')
anal_p4 = extract_var(j31_p4, 'analytics_p4')
anal_p5 = extract_var(j31_p5, 'analytics_p5')
anal_p6 = extract_var(j31_p6, 'analytics_p6')
anal_p7 = extract_var(j31_p7, 'analytics_p7')
anal_p8 = extract_var(j31_p8, 'analytics_p8')

monograph_p9 = '''
        <article id="rozdzial-33" class="chapter-card">
          <h3>Rozdział XXXIII. Lato 1741: skrypt komisarza Kochowskiego, spór młynarski i wizje na gruntach (maj–lipiec 1741, #201–#209)</h3>
          <p>Na <code>pag. 98v–102v</code> (#201–#209) zapisano m.in. nadanie chałupy z ogrodem po zmarłych <strong>Janie Chrzanowskim</strong> i <strong>Reginie Sołeckiej</strong> na rzecz <strong>Franciszka i Jadwigi Potokowiczów</strong> z synami (<code>45 zł</code> taksy na wypadek powrotu syna Wojciecha lub przekazanie do Bractwa Różańca Św., przy obecności burmistrza urzędowskiego <strong>Piotra Korucha</strong> i jego żony <strong>Ewy z Dymowiczów</strong>, #201–#202). W czerwcu 1741 r. <strong>Paweł Nosek</strong> ławnik modliborski oraz <strong>Maciej Pilachowicz</strong> zeznawali w sprawie kontaktów z <strong>Pefsoniakami</strong> i rozmów z Żydami (#204).</p>
          <p>Ważny blok spraw gospodarczych stanowią protestacje młynarzy <strong>Tomasza Szymańskiego</strong> (podmiejskiego) i <strong>Jakuba Bieleckiego</strong> (grzebiennego) przeciw <strong>Marcinowej Ćwiekowej</strong> oraz jej zeznanie w inkwizycji dla <strong>Abci Arendarza</strong> o potajemnym podbieraniu pszenicy z fasy wymiarowej (#204–#205). Lipcowe sesje przyniosły ponadto serię spraw o pobicie (<strong>Wojciech Żakowski</strong> vs <strong>Jan Jazdzyk</strong> i <strong>Bartłomiej Rzadkowski</strong>, #202–#206; <strong>Wojciechowa Wardężyna</strong> vs <strong>Maciej Wilczyński</strong>, #207–#208) oraz spór spadkowy o kwaterę pola po <strong>Grzegorzu Wójciku</strong> między <strong>Janem Czołejem</strong>, <strong>Pawłową Rymarzową</strong> i wdową <strong>Antonikową</strong> (<code>30 zł</code> taksy, #208–#209).</p>
        </article>
        <article id="rozdzial-34" class="chapter-card">
          <h3>Rozdział XXXIV. Jesień 1741: pobór pogłównego, szkody w owsie i skradziona klacz z Pasieki (wrzesień–październik 1741, #210–#215)</h3>
          <p>Jesienne karty <code>pag. 103–105v</code> (#210–#215) otwiera relacja o napaści <strong>Adama Pefsoniaka</strong> na <strong>Stanisława Kidacza</strong>, <strong>Amosa Petrykowskiego</strong> i <strong>Mikołaja Okonia</strong> podczas zbierania pogłównego (#210–#211). Liczne są też spory agrarne i sąsiedzkie: zabicie świni i szkody w owsie (<strong>Wojciech Koza</strong> vs <strong>Paweł Biegaj</strong>, #211), szkody w owsie na ćwierciach <em>kitarowskiej</em> i <em>sadzikowskiej</em> (#211) oraz pokąsanie <strong>Szymona Kotłonka</strong> przez psa <strong>Bartłomieja Rzadkowskiego</strong> (#211–#213).</p>
          <p>Szczegółowy obraz obrotu końmi i zastawów dają: dekret w sprawie skradzionej klaczy między poddanym konwentu ze wsi Pasieki <strong>Franciszkiem Sałabugą</strong> a <strong>Jakubem Latoszowiczem</strong> (łańcuch transakcji przez Bychawę, Boby i Żyda z Józefowa za <code>25–26 zł</code>, #214), taksa zastawionej przez <strong>Jana Malickiego</strong> czarnej żupki u <strong>Marka Abramowicza</strong> (<code>5 zł</code>, #213), spór o zastawioną żupkę <strong>Chaimowej wdowy</strong> przeciw <strong>Stanisławowi Kilijańskiemu</strong> (<code>11 zł</code> z prowizją, #215) oraz potwierdzenie wyroku <strong>Cechu Kunsztu Szewskiego</strong> przeciw <strong>Maciejowi Bryczkowi</strong> (#215).</p>
        </article>
        <article id="rozdzial-35" class="chapter-card">
          <h3>Rozdział XXXV. Listopad–grudzień 1741: bójki we młynie i winiarni oraz spór o półplaczki (listopad–grudzień 1741, #216–#221)</h3>
          <p>Na <code>pag. 106–108v</code> (#216–#221) odnotowano gwałtowny konflikt we Młynie Podmiejskim między <strong>Pawłem Biegajem</strong> a miernikiem <strong>Michelem</strong> przy mieleniu tatarki i słodu piwnego (świadek <strong>Antoni Tokarczyk</strong>, #216–#217) oraz manifestację ławnika <strong>Jana Morela</strong> przeciw cechmistrzowi płócienniczemu <strong>Józefowi Latoszowiczowi</strong> o bezprawne uwięzienie syna w sprawie należącej do Sądu Wójtowskiego (#217).</p>
          <p>W sprawie majątkowej <strong>Adamowej Gładachy</strong> przeciw <strong>Wawrzyńcowi Jeżowi</strong>, <strong>Pawłowi Bieńkowi</strong> i <strong>Janowi Łaganie</strong> rozliczono spadkowe sprzęty i czynsze (#218–#219), a urząd przeprowadził wizję półplaczków żydowskich <strong>Saula Wigdorowicza</strong> i <strong>Wulwowej Herszkowiczowej</strong> przy browarze <strong>Jakuba Tysmienickiego</strong> (różnica trzech łokci), odsyłając spór do Komisarza (#219). Z końca 1741 r. pochodzą też dekrety o bójkę <strong>Macieja Frugi</strong> z braćmi <strong>Tomaszem i Grzegorzem Kępami</strong> w winiarni (#219–#221) oraz <strong>Bartosza Laskowskiego</strong> z wójtem <strong>Andrzejem Rymarcikiem</strong> (#220–#221).</p>
        </article>
        <article id="rozdzial-36" class="chapter-card">
          <h3>Rozdział XXXVI. Początek roku 1742: intromisja chałupy Raniątki, kompromis Troyczaków i apelacja do Trybunału Zamoyskiego (styczeń–luty 1742, #221–#225)</h3>
          <p>Pierwsze wpisy z 1742 r. (<code>pag. 108v–110v</code>, #221–#225) otwiera skrypt dłużny z <code>5 stycznia 1742 r.</code> na <code>25 zł</code> na rzecz <strong>Bejli córki Zachmana</strong> z zabezpieczeniem na pszczołach (#221) oraz intromisja <strong>Macieja Latoszowicza</strong> na chałupę <em>Raniątkę</em> kupioną od burmistrza/ławnika <strong>Benedykta Serszatkowskiego</strong> za <code>100 zł</code> (przez rózgę przy słudze miejskim <strong>Andrzeju Turczale</strong>, #222). Wpisano też taksy kożuchów zastawionych u Żyda <strong>Berka Chaika</strong> oraz <strong>Michała Latoszowicza</strong> (#222).</p>
          <p>Kulminacją partii jest obszerny spór opiekuńczo-spadkowy po zmarłych <strong>Jakubie Zyśku</strong> i <strong>Agnieszce z Troyczaków</strong>, gdzie opiekunowie <strong>Szymon Marszałek</strong> i <strong>Mikołaj Biegaj</strong> bronili młodszego brata <strong>Józefa Troyczaka</strong> przed starszym <strong>Wojciechem Troyczakiem</strong> (pobicie cepami, odrzucenie kompromisu obejmującego krowę za <code>37 zł</code>, klacz za <code>31 zł</code>, woły za <code>45 zł</code> i wieprze za <code>36 zł</code>) — sprawę odesłano z apelacji do <strong>Najwyższych Sądów Miast Państwa Trybunału Zamoyskiego</strong> (#223–#225). Na <code>pag. 110v</code> (#225) widnieje też manifestacja <strong>Lejbusia Boruchowicza</strong> z żoną przeciw winiarzowi <strong>Grzegorzowi Kępce</strong> o uderzenie łopatą w głowę przy mierzeniu słodu i zagrożenie pożarem w winiarni.</p>
        </article>'''

analytics_p9 = '''
        <div class="card">
            <div class="card-header"><span>Karta 33 • Skany #201–#209 (1741)</span><span class="tag">Chrzanowscy / Młyn Grzebienny</span></div>
            <p><strong>Zakres:</strong> <code>pag. 98v–102v</code>. Skrypt komisarza Kochowskiego na chałupę po Chrzanowskich (<code>45 zł</code>), zeznanie ławnika modliborskiego P. Noska, inkwizycja A. Arendarza i M. Ćwiekowej w sprawie pszenicy ze Młyna Grzebiennego oraz taksa kwatery po G. Wójciku (<code>30 zł</code>).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 34 • Skany #210–#215 (1741)</span><span class="tag">Pogłówne / Klacz z Pasieki</span></div>
            <p><strong>Zakres:</strong> <code>pag. 103–105v</code>. Napaść A. Pefsoniaka na poborców pogłównego (S. Kidacza i A. Petrykowskiego), sprawa kradzionej klaczy z Pasieki (Bychawa–Boby–Józefów, <code>25–26 zł</code>), zastaw żupki u Chaimowej (<code>11 zł</code>) i zatwierdzenie wyroku Cechu Szewskiego.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 35 • Skany #216–#221 (1741–1742)</span><span class="tag">Młyn Podmiejski / Półplaczki</span></div>
            <p><strong>Zakres:</strong> <code>pag. 106–108v</code>. Bójka P. Biegaja z miernikiem Michelem, spór J. Morela z cechem płóciennickim o jurysdykcję, wizja półplaczków żydowskich S. Wigdorowicza i W. Herszkowiczowej oraz skrypt dłużny na pszczołach dla <strong>Bejli córki Zachmana</strong> (<code>25 zł</code>).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 36 • Skany #222–#225 (1742)</span><span class="tag">Chałupa Raniątka / Trybunał Zamoyski</span></div>
            <p><strong>Zakres:</strong> <code>pag. 109–110v</code>. Intromisja M. Latoszowicza na chałupę <em>Raniątkę</em> (<code>100 zł</code>), kompromis braci Troyczaków po J. Zyśku i apelacja do <strong>Trybunału Zamoyskiego</strong> oraz manifestacja L. Boruchowicza z żoną przeciw winiarzowi G. Kępce.</p>
        </div>'''

monograph_html = mono_p1 + mono_p2 + mono_p3 + mono_p4 + mono_p5 + mono_p6 + mono_p7 + mono_p8 + monograph_p9
analytics_html = anal_p1 + anal_p2 + anal_p3 + anal_p4 + anal_p5 + anal_p6 + anal_p7 + anal_p8 + analytics_p9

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
        "Księga dekretów urzędu wójtowskiego i ławniczego (1738–1745) • Partie 1–9 (skany 1–225 z 497) • Sygn. 35/40/0/1/31"
    )
    .replace(
        "Rozdziały I–XL (Kompletna Monografia)",
        "Rozdziały I–XXXVI (Partie 1–9)"
    )
    .replace(
        "<span>👥</span> Baza Genealogiczna &amp; Słownik Nazwisk",
        "<span>👥</span> Baza Genealogiczna & Słownik Nazwisk"
    )
    .replace(
        "Wersja kompletna (248 / 248 skanów, Partie 1–10)",
        "Partie 1–9 (225 / 497 skanów)"
    )
    .replace(
        "Archiwum Państwowe w Lublinie • Sygn. 35/40/0/1/28z • Akta miasta Kraśnika (1742–1743)",
        "Archiwum Państwowe w Lublinie • Sygn. 35/40/0/1/31 • Akta miasta Kraśnika (1738–1745)"
    )
    .replace(
        "Partie 1–10: 237 / 237 skanów (100% woluminu: metryki, oprawa, fol. 1r–119v) • AP Lublin • AP Lublin",
        "Partie 1–9: 225 / 497 skanów (metryki, okładka, pag. 1–110v) • AP Lublin"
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

print(f"Wygenerowano krasnik_j31_kompendium_calosc.html (Partie 1-9: {len(main_data)} skanów, {len(gen_data)} profili, {total_mentions} wzmianek).")
