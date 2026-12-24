#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 8 Jednostki 31 (skany #1-#200 z 497) — Generator krasnik_j31_kompendium_calosc.html
Generuje pełne kompendium J31 dla Partii 1-8 (200 skanów, 523 profili genealogicznych, 0 duplikatów).
"""
import json

with open('/home/ubuntu/workspace/Gen/main_data_j31_part8.json', encoding='utf-8') as f:
    main_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/gen_data_j31_part8.json', encoding='utf-8') as f:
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

def extract_var(src, var_name):
    marker = f"{var_name} = '''"
    s = src.index(marker) + len(marker)
    e = src.index("'''", s)
    return src[s:e]

ns = {}
exec(
    j28_src[:j28_src.index("monograph_html = '''")]
    .replace("main_data_j28_part10.json", "main_data_j31_part8.json")
    .replace("gen_data_j28_part10.json", "gen_data_j31_part8.json"),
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

anal_p1 = extract_var(j31_p1, 'analytics_html')
anal_p2 = extract_var(j31_p2, 'analytics_p2')
anal_p3 = extract_var(j31_p3, 'analytics_p3')
anal_p4 = extract_var(j31_p4, 'analytics_p4')
anal_p5 = extract_var(j31_p5, 'analytics_p5')
anal_p6 = extract_var(j31_p6, 'analytics_p6')
anal_p7 = extract_var(j31_p7, 'analytics_p7')

monograph_p8 = '''
        <article id="rozdzial-29" class="chapter-card">
          <h3>Rozdział XXIX. Schyłek roku 1740: kradzieże polowe Błażeja Furmana i spory we młynie (listopad–grudzień 1740, #176–#181)</h3>
          <p>Na <code>pag. 86–88v</code> (#176–#181) dokończono spór <strong>Krzysztofa Czołeja</strong> z <strong>Stanisławem Woycikiem</strong> i wdową <strong>Łukaszową Woycikową</strong> (#176), a <strong>Marek Abramowicz</strong> skwitował <strong>Motka Abramowicza</strong> z pobicia, przyznając się do prowokacji po pijanemu (#177).</p>
          <p>W grudniu 1740 r. <strong>Szymon Marszałek</strong> oskarżył <strong>Błażeja Furmana</strong> o nocne zabieranie zboża z kop (zeznania <strong>Wojciecha Wilczyńskiego</strong> i dziewczyny <strong>Anny</strong> o <code>20 snopach</code> pszenicy, #177–#178). Wpisano też rachunek pogrzebowy i taksę opustoszałej chałupy po <strong>Marynie Włakowej</strong> (<code>13 zł</code> wydatków pogrzebowych, chałupa wyceniona na <code>10 zł</code>, #179) oraz kolejny proces młynarki grzebiennej <strong>Jakubowej Bieleckiej</strong> z <strong>Kazimierzem Rachoniem</strong> o śrut i otręby od łuba (zeznawał <strong>Maciej Taraszkiewicz</strong>, #179–#181).</p>
        </article>
        <article id="rozdzial-30" class="chapter-card">
          <h3>Rozdział XXX. Novus Annus 1741: areszt Lachmana, intromisja rynkowa i sprawa krowy z Olbięcina (styczeń–luty 1741, #182–#187)</h3>
          <p>Sekcja <em>Novus Annus 1741</em> (<code>pag. 89–91v</code>, #182–#187) otwiera się taksą białej sukmany <strong>Bartłomieja Łapki</strong> (<code>8 zł</code>) i dekretami na rzecz <strong>Berka Markowicza</strong> oraz <strong>Saula Wigdorowicza</strong> (#182). Ze względu na silny mróz i liche odzienie uwolniono za poręczeniem <strong>Stanisława Kidacza</strong>, <strong>Michała Sołoniaka</strong> i <strong>Antoniego Szulcińskiego</strong> więzionych w sprawie wołu z <strong>Olbięcina</strong> braci <strong>Jędrzeja i Jana Bogutów</strong> (#182–#183), jednak wkrótce na instancję wdowy <strong>Adamowej Wilczyńskiej</strong> córka Andrzeja Boguty <strong>Maryna</strong> przyznała pod groźbą rózg do zarżnięcia krowy w komorze u ojca (#187).</p>
          <p>Zamożność żydowskich elit rynkowych obrazuje intromisja domu w Rynku Kraśnickim (<code>50 czerwonych złotych</code>) sprzedanego przez <strong>Ezrę Libermanowicza</strong> i <strong>Sarę Moskowiczową</strong> na rzecz <strong>Nawtola Leyzorowicza</strong> i <strong>Esterki Marewiczówny</strong> (#185) oraz spis zastawionej przez <strong>Lachmana Słomowicza</strong> skrzyni modrzewiowej z poduszkami puchowymi i zasłoną harasową wartości <code>60 zł</code> (#184–#185). Ponadto <strong>Jakub Troyczak</strong> został osadzony w więzieniu za stawienie się pijanym przed sądem (#185–#187).</p>
        </article>
        <article id="rozdzial-31" class="chapter-card">
          <h3>Rozdział XXXI. Wielki proces o szkołę żydowskiego cechu krawieckiego i przysięgi w bożnicy (luty–marzec 1741, #188–#193)</h3>
          <p>Karty <code>pag. 92–94v</code> (#188–#193) zawierają niezwykle szczegółowy ciąg inkwizycji i manifestacji dotyczących sporu żydowskiego cechu krawieckiego (<strong>Wulw Jaskowicz</strong>, <strong>Marek Abramowicz</strong>, <strong>Wigdor Leybowicz</strong>, <strong>Leybuś Szymonowicz</strong>) z braćmi i starszymi (<strong>Motuś Abramowicz</strong>, <strong>Wulw Berkowicz</strong>, <strong>Ayzyk Szapsowicz</strong>) o zburzenie nowo wybudowanej przy bożnicy szkoły krawieckiej i pobicie Marka krawca.</p>
          <p>Zeznań dostarczyli mieszczanie i rzemieślnicy chrześcijańscy: <strong>Kazimierz Zachowicz</strong>, <strong>Kazimierz Brozdek</strong>, strażnik miejski <strong>Maciej Hażek</strong> (który z rozkazu Motusia nadciął słup siekierą), cieśla <strong>Maciej Kidacz</strong> i <strong>Wawrzyniec Jazdzyk</strong> (którzy za <code>2 zł 5 gr</code> budowali szkołę na miejscu dawnych schodów na izdebkę górną), <strong>Maciej Fruga</strong>, <strong>Józef Banaszek</strong> oraz <strong>Tomasz Maciej Kidacz</strong> (#188–#190). Dopełnieniem obrazu prawno-religijnego jest manifestacja z 2–3 marca 1741 r. z listą 11 świadków żydowskich (m.in. <strong>Eliasz Cyrulik</strong>, <strong>Gierszon Bakalarz</strong>, <strong>Juda Szmuklerz</strong>, <strong>Herszek Złotnik</strong>) oraz dokładny opis procedury przysięgi w bożnicy przed <strong>Sendykiem</strong> trzymającym Dziesięcioro Przykazań i sporu o język rot przysięgi (polski vs żydowski, #191–#193). Równolegle <strong>Grzegorz Pryciński</strong> z żoną <strong>Petronellą Szandrówną</strong> nabyli od <strong>Andrzeja Boguty</strong> dom z sadem i ogrodem za <code>215 zł</code> (#191).</p>
        </article>
        <article id="rozdzial-32" class="chapter-card">
          <h3>Rozdział XXXII. Kontrakt Myśliszowski, intromisja na Zarzeczu i nota z 1744 r. (marzec–maj 1741, wzm. 1744, #193–#200)</h3>
          <p>Ostatnie karty partii (<code>pag. 94v–98</code>, #193–#200) otwiera kontrakt <strong>Nawtola Leyzorowicza</strong> i <strong>Oszyi Moskowicza</strong> z <strong>Jakubem Latosiewiczem</strong> o chałupę po <strong>Stanisławie Myśliszu</strong> (przejętą za dług <code>190 zł</code>, sprzedaną za <code>135 zł</code>, wraz z wizją jej zdezolowania, #193–#194) oraz dwie kolejne intromisje: ogrodu <em>Kępińskiego</em> dla <strong>Wojciecha i Franciszki Potokowiczów</strong> (<code>55 zł</code>, #194) oraz chałupy ze stodołą na <strong>Zarzeczu</strong> sprzedanej przez <strong>Piotra i Zofię Rodzonków</strong> na rzecz <strong>Kazimierza i Agnieszki Rachoniów</strong> za <code>150 zł</code> (#195).</p>
          <p>Wiosenne sesje sądowe 1741 r. obejmują też wyrok za bójkę w błocie <strong>Stanisława Janczyka</strong> z <strong>Michałem Szyszką</strong> i <strong>Tomaszem Szymańskim</strong> (#195–#196), obdukcję rany ciętej pałaszem żołnierskim u młodziana <strong>Okunia</strong> (#196), cesję ćwierci <em>Maćkowskiej</em> przez wójta wyżnickiego <strong>Mikołaja Gosa</strong> (#197–#198), proces <strong>Józefa Kozy</strong> i <strong>Maciejowej Kidaczowej</strong> z <strong>Marcinem Ćwieką</strong> (#197–#199), ugodę <strong>Sebastiana Kozaczka</strong> z <strong>Augustynem Piotrowczykiem</strong> (#199–#200) oraz późniejszy dopisek z <code>6 kwietnia 1744 r.</code> o czynszu Żyda <strong>Pocztyka</strong> podpisany przez <strong>Antoniego Konopkę</strong> (#200).</p>
        </article>'''

analytics_p8 = '''
        <div class="card">
            <div class="card-header"><span>Karta 29 • Skany #176–#181 (1740)</span><span class="tag">Błażej Furman / Maryna Włakowa</span></div>
            <p><strong>Zakres:</strong> <code>pag. 86–88v</code>. Zeznania W. Wilczyńskiego i dziewczyny Anny o kradzieży <code>20 snopów</code> pszenicy S. Marszałka przez B. Furmana, rachunek pogrzebowy i taksa chałupy po <strong>Marynie Włakowej</strong> (<code>13 zł</code> i <code>10 zł</code>) oraz proces młynarki J. Bieleckiej z K. Rachoniem.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 30 • Skany #182–#187 (1741)</span><span class="tag">Novus Annus 1741 / Rynek</span></div>
            <p><strong>Zakres:</strong> <code>pag. 89–91v</code>. Intromisja domu w Rynku Kraśnickim za <code>50 czerwonych zł</code> (<strong>Nawtol Leyzorowicz</strong>), skrzynia modrzewiowa Lachmana Słomowicza (<code>60 zł</code>), sprawa wołu z Olbięcina i krowy A. Wilczyńskiej oraz uwięzienie J. Troyczaka za pijaństwo w sądzie.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 31 • Skany #188–#193 (1741)</span><span class="tag">Szkoła krawców żydowskich / Bożnica</span></div>
            <p><strong>Zakres:</strong> <code>pag. 92–94v</code>. Wielowątkowe inkwizycje w sprawie zburzenia szkoły żydowskiego cechu krawieckiego (<code>2 zł 5 gr</code> za budowę), lista 11 świadków żydowskich oraz opis procedury przysięgi przed <strong>Sendykiem</strong> w bożnicy (polski vs żydowski język roty).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 32 • Skany #194–#200 (1741, wzm. 1744)</span><span class="tag">Zarzecze / Wyżnica / Pałasz</span></div>
            <p><strong>Zakres:</strong> <code>pag. 95–98</code>. Kontrakt o chałupę Myśliszowską (<code>135 zł</code>), intromisje ogrodu Kępińskiego (<code>55 zł</code>) i na Zarzeczu (<code>150 zł</code>), cięcie pałaszem młodziana Okunia, cesja gruntu przez wójta wyżnickiego <strong>Mikołaja Gosa</strong> oraz nota czynszowa z <code>1744 r.</code></p>
        </div>'''

monograph_html = mono_p1 + mono_p2 + mono_p3 + mono_p4 + mono_p5 + mono_p6 + mono_p7 + monograph_p8
analytics_html = anal_p1 + anal_p2 + anal_p3 + anal_p4 + anal_p5 + anal_p6 + anal_p7 + analytics_p8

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
        "Księga dekretów urzędu wójtowskiego i ławniczego (1738–1745) • Partie 1–8 (skany 1–200 z 497) • Sygn. 35/40/0/1/31"
    )
    .replace(
        "Rozdziały I–XL (Kompletna Monografia)",
        "Rozdziały I–XXXII (Partie 1–8)"
    )
    .replace(
        "<span>👥</span> Baza Genealogiczna &amp; Słownik Nazwisk",
        "<span>👥</span> Baza Genealogiczna & Słownik Nazwisk"
    )
    .replace(
        "Wersja kompletna (248 / 248 skanów, Partie 1–10)",
        "Partie 1–8 (200 / 497 skanów)"
    )
    .replace(
        "Archiwum Państwowe w Lublinie • Sygn. 35/40/0/1/28z • Akta miasta Kraśnika (1742–1743)",
        "Archiwum Państwowe w Lublinie • Sygn. 35/40/0/1/31 • Akta miasta Kraśnika (1738–1745)"
    )
    .replace(
        "Partie 1–10: 237 / 237 skanów (100% woluminu: metryki, oprawa, fol. 1r–119v) • AP Lublin • AP Lublin",
        "Partie 1–8: 200 / 497 skanów (metryki, okładka, pag. 1–98) • AP Lublin"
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

print(f"Wygenerowano krasnik_j31_kompendium_calosc.html (Partie 1-8: {len(main_data)} skanów, {len(gen_data)} profili, {total_mentions} wzmianek).")
