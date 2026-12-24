#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 5 Jednostki 31 (skany #1-#125 z 497) — Generator krasnik_j31_kompendium_calosc.html
Generuje pełne kompendium J31 dla Partii 1-5 (125 skanów, 332 profili genealogicznych, 0 duplikatów).
"""
import json

with open('/home/ubuntu/workspace/Gen/main_data_j31_part5.json', encoding='utf-8') as f:
    main_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/gen_data_j31_part5.json', encoding='utf-8') as f:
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

def extract_var(src, var_name):
    marker = f"{var_name} = '''"
    s = src.index(marker) + len(marker)
    e = src.index("'''", s)
    return src[s:e]

ns = {}
exec(
    j28_src[:j28_src.index("monograph_html = '''")]
    .replace("main_data_j28_part10.json", "main_data_j31_part5.json")
    .replace("gen_data_j28_part10.json", "gen_data_j31_part5.json"),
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

anal_p1 = extract_var(j31_p1, 'analytics_html')
anal_p2 = extract_var(j31_p2, 'analytics_p2')
anal_p3 = extract_var(j31_p3, 'analytics_p3')
anal_p4 = extract_var(j31_p4, 'analytics_p4')

monograph_p5 = '''
        <article id="rozdzial-17" class="chapter-card">
          <h3>Rozdział XVII. Spór Młynarczyka z Grzymkami, wizje szkód polowych i intromisja Wardężyńska (wrzesień–październik 1739, #101–#106)</h3>
          <p>Na <code>pag. 48v–51</code> (#101–#106) zapisano konflikt wdowy <strong>Stanisławowej Rządkowskiej</strong> z <strong>Tomaszem Młynarczykiem</strong> i jego żoną o gruszkę, stodołę i wywieziony gnój (#101), a następnie głośne pobicie Młynarczyka i jego żony przez braci <strong>Mikołaja i Krzysztofa Grzymków</strong> (zeznania <strong>Mikołaja Przepała z Budzyna</strong> i <strong>Stanisławowej Bałassiny</strong> z gospody na Stróżce, zakończone komplanacją za <code>6 zł</code> pod vadium <code>12 grzywien</code>, #101–#104).</p>
          <p>Wrześniowe i październikowe sesje przyniosły ponadto serię wizji szkód polowych (#102: w owsie <strong>JMci Pana Politańskiego</strong> i na niwce <em>Stargorskiej</em> oraz w tatarce <strong>Józefa Latosiewicza</strong>), podział zasiewu grochu i owsa między <strong>Wojciechem Kozą</strong> a <strong>Pawłem Wiatkiem</strong> (#105), ugodę <strong>Wawrzyńca Sołoniaka</strong> z <strong>Piotrem Potokowiczem</strong> (#105–#106) oraz intromisję ćwierci pola <em>Wardężyńskiej</em> z chałupką i sadzikiem sprzedanej przez <strong>Wojciecha Wardęgę</strong> <strong>Tomaszowi i Krystynie Rachoniom</strong> za <code>40 zł</code> (#106).</p>
        </article>
        <article id="rozdzial-18" class="chapter-card">
          <h3>Rozdział XVIII. Pas ze Skorczyc, rozliczenia śliwkowe i ugoda na Górach (październik–grudzień 1739, #106–#112)</h3>
          <p>Karty <code>pag. 51–54</code> (#106–#112) dokumentują dochodzenie <strong>Wojciecha Chudzika ze Skorczyc</strong> w sprawie skradzionego pasa kałamaykowego, kupionego przez <strong>Bartłomieja Zdyba</strong> za <code>1 zł 15 gr</code> od terminatora szewskiego <strong>Antoniego Stachowicza</strong> (#106–#107), a także spór <strong>Jana Chordejowskiego</strong> z <strong>Michałem Grymuzą</strong> i <strong>Kazimierzem Stachowiczem</strong> o zapłatę <code>20 zł</code> za furę śliw i pobicie (#107–#108).</p>
          <p>W listopadzie i grudniu 1739 r. rozstrzygnięto rozliczenia <strong>Jakuba Węgorkiewicza</strong> z <strong>Adamem Sołoniakiem</strong> (zastawiona żupka oraz buty i pantofle dla <strong>JMci Księdza Przeora</strong>, #109–#110), złożono do urzędu miary blaszane przez leśnego <strong>Macieja Chatasa</strong> (#110) oraz zawarto na Przedmieściu Górach głośną ugodę <strong>Andrzeja i Krystyny Pionków</strong> z <strong>Berkiem Szczebrzeskim</strong> za <code>15 zł</code> po wypchnięciu Pionka przez próg przy targowaniu krup i jagieł (#110–#112). Rok 1739 zamknął dekret <strong>Mordki Józefowicza</strong> przeciw winiarzowi <strong>Walentemu Rogulskiemu</strong> o odrobek <code>9 zł 16 gr</code> w gorzelni (#112).</p>
        </article>
        <article id="rozdzial-19" class="chapter-card">
          <h3>Rozdział XIX. Otwarcie roku 1740: rozliczenia z Rochlą i spory rzemieślnicze (styczeń–marzec 1740, #113–#120)</h3>
          <p>Sekcja <em>Novus Annus 1740</em> (<code>pag. 54v–58</code>, #113–#120) rozpoczyna się obdukcją <strong>Łukasza Macalskiego</strong> (#113) i sprawą <strong>Pawłowej Kendrelowej</strong> przeciw <strong>Wojciechowi Troyczakowi</strong> o skrzynię wziętą przez dziada szpitalnego na trumnę (#113). Parobek <strong>Sebastian</strong> wywalczył u <strong>Wojciecha Zalewskiego</strong> sukmanę i kopę żyta zasług (#114), a <strong>Adam Sołoniak</strong> prowadził obszerny proces z <strong>Oszyją Moskowiczem</strong> o rozliczenia z nieboszczką <strong>Rochlą</strong> (zastaw pierzynki i <code>10 par</code> trzewików u Chaimowej, zeznania <strong>Stanisława Sidacza</strong>, <strong>Antoniego Szulcińskiego</strong> i <strong>Michała Dzięgielewskiego</strong>, #114–#116).</p>
          <p>Odnotowano także obdukcję <strong>Macieja Bryczka</strong> pobitego przez dwóch synów <strong>Mikołaja Okunia</strong> (#116), taksę zastawionej granatowej żupki <strong>Franciszka Jędrzejowskiego</strong> u <strong>Leybusia Boruchowicza</strong> (<code>3 zł 15 gr</code>, #117), wyrok w sprawie siekiery między <strong>Adamem Sołoniakiem</strong> a <strong>Bartłomiejem Flijbiem</strong> i <strong>Wojciechem Ćwiką</strong> (#118), rozliczenie gorzałki <strong>Leybusia Boruchowicza</strong> z winiarzem <strong>Stanisławem Bałassą</strong> (#118–#119) oraz skargę służebnicy <strong>Maryanny</strong> pobitej i poszczutej psem przez służebnego młynarza przedmiejskiego (#119).</p>
        </article>
        <article id="rozdzial-20" class="chapter-card">
          <h3>Rozdział XX. Spór Ezry Libermana z Szapsą Lewkowiczem i donacja przy mogiłkach żydowskich (marzec–maj 1740, #120–#125)</h3>
          <p>Karty <code>pag. 58–60v</code> (#120–#125) przynoszą wyrok w sporze <strong>Stanisławowej Rządkowskiej</strong> z <strong>Tomaszem Młynarczykiem</strong> o 30 fur gnoju i rozebraną komórkę (#120–#121), a także <em>Targ Śródopostny</em> 1740 r. (pszenica ozimia wyborna po <code>10 zł 15 gr</code>, jara bez wyki i kąkolu <code>8 zł</code>, żyto <code>5 zł</code>, owies <code>3 zł 20 gr</code>, #121).</p>
          <p>Najobszerniejszy blok procesowy tej części stanowią wzajemne manifestacje i rozbudowane inkwizycje między <strong>Ezrą Libermanem</strong> a <strong>Szapsą Lewkowiczem</strong> (oraz <strong>Ickiem Ezerowiczem</strong>) o pobicie koło bożnicy, znoszenie fantów do Stróży i zajście w browarze starego <strong>Izraela</strong>, gdzie zeznawali mistrz ciesielski <strong>Michał Szyszka</strong>, <strong>Sebastian Tuszyński</strong>, piwowar <strong>Kazimierz Pilaszkiewicz</strong>, dzwonnik <strong>Kazimierz Kłyszowski</strong>, <strong>Jakub Kędziora</strong> i żołnierka <strong>Zofia Dzięgielowska</strong> (#117–#118, #121–#123, #125). Na <code>pag. 60</code> (#124) wpisano ponadto wieczystą donację placu i zrębu izdebki (<code>7 łokci</code> szerokości) blisko furtki ku mogiłkom żydowskim dokonaną przez <strong>Manela i Leię Abramowiczów</strong> dla córki wdowy <strong>Feydzy</strong>. Partię zamyka obdukcja i początek inkwizycji <strong>Pawła Czaplińskiego</strong> przeciw <strong>Marcinowi Latosiewiczowi</strong> (#125).</p>
        </article>'''

analytics_p5 = '''
        <div class="card">
            <div class="card-header"><span>Karta 17 • Skany #101–#106 (1739)</span><span class="tag">Młynarczyk vs Grzymkowie / Wardężyńska</span></div>
            <p><strong>Zakres:</strong> <code>pag. 48v–51</code>. Komplanacja <strong>Tomasza Młynarczyka</strong> z braćmi Grzymkami (<code>6 zł</code>, vadium <code>12 grzywien</code>), wizje szkód polowych u <strong>JMci Pana Politańskiego</strong> i J. Latosiewicza oraz intromisja ćwierci pola <em>Wardężyńskiej</em> za <code>40 zł</code>.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 18 • Skany #107–#112 (1739–1740)</span><span class="tag">Skorczyce / Pionek / Miary</span></div>
            <p><strong>Zakres:</strong> <code>pag. 51v–54</code>. Śledztwo o pas ze <strong>Skorczyc</strong> (<code>1 zł 15 gr</code>), spór J. Chordejowskiego o furę śliw (<code>20 zł</code>), złożenie miar blaszanych przez leśnego M. Chatasa oraz ugoda na Górach <strong>Andrzeja Pionka</strong> z Berkiem Szczebrzeskim (<code>15 zł</code>).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 19 • Skany #113–#119 (1740)</span><span class="tag">Novus Annus 1740 / Rochla</span></div>
            <p><strong>Zakres:</strong> <code>pag. 54v–57v</code>. Zasługi parobka Sebastiana, proces <strong>Adama Sołoniaka</strong> z <strong>Oszyją Moskowiczem</strong> o długi po Rochli (<code>10 par</code> trzewików), taksa żupki F. Jędrzejowskiego (<code>3 zł 15 gr</code>) i pobicie służebnicy Maryanny przez służebnego młynarza.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 20 • Skany #120–#125 (1740)</span><span class="tag">Ezra vs Szapsa / Mogiłki żydowskie</span></div>
            <p><strong>Zakres:</strong> <code>pag. 58–60v</code>. <em>Targ Śródopostny</em> 1740 r. (pszenica <code>10 zł 15 gr</code>), inkwizycje w sprawie <strong>Ezry Libermana</strong> i <strong>Szapsy Lewkowicza</strong> (browar starego Izraela) oraz donacja placu ze zrębem przy mogiłkach żydowskich dla wdowy <strong>Feydzy</strong>.</p>
        </div>'''

monograph_html = mono_p1 + mono_p2 + mono_p3 + mono_p4 + monograph_p5
analytics_html = anal_p1 + anal_p2 + anal_p3 + anal_p4 + analytics_p5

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
        "Księga dekretów urzędu wójtowskiego i ławniczego (1738–1745) • Partie 1–5 (skany 1–125 z 497) • Sygn. 35/40/0/1/31"
    )
    .replace(
        "Rozdziały I–XL (Kompletna Monografia)",
        "Rozdziały I–XX (Partie 1–5)"
    )
    .replace(
        "<span>👥</span> Baza Genealogiczna &amp; Słownik Nazwisk",
        "<span>👥</span> Baza Genealogiczna & Słownik Nazwisk"
    )
    .replace(
        "Wersja kompletna (248 / 248 skanów, Partie 1–10)",
        "Partie 1–5 (125 / 497 skanów)"
    )
    .replace(
        "Archiwum Państwowe w Lublinie • Sygn. 35/40/0/1/28z • Akta miasta Kraśnika (1742–1743)",
        "Archiwum Państwowe w Lublinie • Sygn. 35/40/0/1/31 • Akta miasta Kraśnika (1738–1745)"
    )
    .replace(
        "Partie 1–10: 237 / 237 skanów (100% woluminu: metryki, oprawa, fol. 1r–119v) • AP Lublin • AP Lublin",
        "Partie 1–5: 125 / 497 skanów (metryki, okładka, pag. 1–60v) • AP Lublin"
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

print(f"Wygenerowano krasnik_j31_kompendium_calosc.html (Partie 1-5: {len(main_data)} skanów, {len(gen_data)} profili, {total_mentions} wzmianek).")
