#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 5 Jednostki 30 (skany #1-#125 z 176) — Generator krasnik_j30_kompendium_calosc.html
w pełnej zgodności z kanonem UI/DOM J40.
"""
import json

with open('/home/ubuntu/workspace/Gen/main_data_j30_part5.json', encoding='utf-8') as f:
    main_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/gen_data_j30_part5.json', encoding='utf-8') as f:
    gen_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/generate_j30_html_part4_authentic.py', encoding='utf-8') as f:
    j30_p4_src = f.read()

with open('/home/ubuntu/workspace/Gen/generate_j30_html_part3_authentic.py', encoding='utf-8') as f:
    j30_p3_src = f.read()

with open('/home/ubuntu/workspace/Gen/generate_j30_html_part2_authentic.py', encoding='utf-8') as f:
    j30_p2_src = f.read()

with open('/home/ubuntu/workspace/Gen/generate_j30_html_part1_authentic.py', encoding='utf-8') as f:
    j30_p1_src = f.read()

with open('/home/ubuntu/workspace/Gen/generate_j28_html_part10_authentic.py', encoding='utf-8') as f:
    j28_src = f.read()

ns = {}
exec(
    j28_src[:j28_src.index("monograph_html = '''")]
    .replace("main_data_j28_part10.json", "main_data_j30_part5.json")
    .replace("gen_data_j28_part10.json", "gen_data_j30_part5.json"),
    ns
)
head_part = ns['head_part'].replace(
    "Jednostka 28 – Liber Electionum Miasta Kraśnika (1708–1768)",
    "Jednostka 30 – Dekreta, Manifesta, Wizje i Regestra Miasta Kraśnika (1733–1752)"
)

mono_p1 = j30_p1_src[j30_p1_src.index("monograph_html = '''") + len("monograph_html = '''"):j30_p1_src.index("'''\n\nanalytics_html")]
anal_p1 = j30_p1_src[j30_p1_src.index("analytics_html = '''") + len("analytics_html = '''"):j30_p1_src.index("'''\n\nmain_data_json")]

mono_p2 = j30_p2_src[j30_p2_src.index("monograph_p2 = '''") + len("monograph_p2 = '''"):j30_p2_src.index("'''\n\nanalytics_p2")]
anal_p2 = j30_p2_src[j30_p2_src.index("analytics_p2 = '''") + len("analytics_p2 = '''"):j30_p2_src.index("'''\n\nmonograph_html")]

mono_p3 = j30_p3_src[j30_p3_src.index("monograph_p3 = '''") + len("monograph_p3 = '''"):j30_p3_src.index("'''\n\nanalytics_p3")]
anal_p3 = j30_p3_src[j30_p3_src.index("analytics_p3 = '''") + len("analytics_p3 = '''"):j30_p3_src.index("'''\n\nmonograph_html")]

mono_p4 = j30_p4_src[j30_p4_src.index("monograph_p4 = '''") + len("monograph_p4 = '''"):j30_p4_src.index("'''\n\nanalytics_p4")]
anal_p4 = j30_p4_src[j30_p4_src.index("analytics_p4 = '''") + len("analytics_p4 = '''"):j30_p4_src.index("'''\n\nmonograph_html")]

monograph_p5 = '''
        <article id="rozdzial-17" class="chapter-card">
          <h3>Rozdział XVII. Zakończenie rejestrów przedmiejskich 1742–1744 oraz intromisje 1750 r. (#101–#107)</h3>
          <p>Na <code>pag. 50–51</code> (#101–#103) zamknięto cykl rejestrów podatkowych lat <strong>1742–1744</strong> dla przedmieść: <strong>Piasku</strong> (<code>812 zł 27 gr</code>, wójtowie <strong>Mikołaj Nowaczek</strong>, <strong>Wojciech Troyczak</strong>, <strong>Wojciech Czeley</strong>, <strong>Marcin Zdyb</strong>), <strong>Zarzecza</strong> (<code>876 zł 22 gr</code>, wójtowie <strong>Andrzej Rymarczyk</strong>, <strong>Krzysztof Czeley</strong>, <strong>Szymon Kotron</strong>) oraz <strong>Gór i Podlesia</strong> (<code>703 zł 29 gr</code>, wójtowie <strong>Jakub Troyczak</strong>, <strong>Antoni Tokarczyk</strong>, <strong>Jan Cwieka</strong>, <strong>Krzysztof Grzymek</strong>). Puste odwrocia <code>51v</code> i <code>53v</code> nie były mikrofilmowane (#3).</p>
          <p>Od <code>pag. 52</code> (#104) księga przechodzi do protokołów sądowych i majątkowych z <strong>1750 r.</strong>: <strong>Mosiek Lewkowicz</strong> uzyskał dwie intromisje na mocy zapisów aprobowanych w Zamościu przez <strong>Marcyalla Blumberga</strong> (własnoręczny podpis <code>P: C: A: Blumberk mapro</code>) — na półplacu <strong>Szandlowej</strong> za <code>250 zł</code> (#104) oraz na domostwo i sklep murowany przed Szkołą Żydowską po <strong>Berku Markowiczu</strong> i synu <strong>Wulfie</strong> za <code>850 zł</code> (#105). Na <code>pag. 52v–53</code> (#105–#106) zapisano komplanację <strong>Jędrzeja Marcowicza</strong> z braćmi <strong>Łapkami</strong> po zmarłym <strong>Józefie Bąku</strong>, a na <code>pag. 54</code> (#107) darowiznę <code>200 zł</code> długu <strong>Wigdora Leybowicza Czapnika</strong> dokonaną przez sołtysa z Dzierzkowic <strong>Wojciecha Rycerza</strong> na rzecz Kościoła Kraśnickiego.</p>
        </article>
        <article id="rozdzial-18" class="chapter-card">
          <h3>Rozdział XVIII. Procesy 1750 r.: spadek Barankiewiczów i afera kradzieży trzody (#108–#116)</h3>
          <p>Karty <code>pag. 54v–56</code> (#108–#111) dokumentują przewlekły spór spadkowy <strong>Franciszka Barankiewicza</strong> przeciw <strong>Kazimierzowej Barankiewiczowej</strong> i jej zięciowi <strong>Kazimierzowi Młynarskiemu</strong> o ogród po dziadzie <strong>Janie Barankiewiczu</strong> i trzy niwy (<em>Sytarska</em>, <em>Szafrańkowska</em>, <em>Pańgłowska</em>), rozstrzygnięty przysądzeniem ogrodu Franciszkowi za dopłatą <code>8 zł</code> (#111). W tym czasie rozpatrzono także ugodę <strong>Jana Okonia</strong> z <strong>Maciejem Młynarczykiem</strong> (<code>5 zł</code>, #111–#112) i skargę podskarbiego brackiego <strong>Mikołaja Biegaja</strong> na braci <strong>Zdybów</strong> o zaległy wyderkaf <code>3 zł 15 gr</code> (#112).</p>
          <p>Głównym wątkiem kryminalnym wiosny i lata <strong>1750 r.</strong> (#113–#115) jest manifestacja burmistrza <strong>Grzegorza Pilaszkiewicza</strong> przeciw wójtowi <strong>Szymonowi Marszałkowi</strong> i <strong>Kazimierzowi Młynarskiemu</strong>, w której zeznania pięciu świadków (<strong>Jędrzej Kępa</strong>, <strong>Antoni Szulciński</strong>, <strong>Józef Godowski</strong>, <strong>Kazimierz Montowski</strong>, <strong>Matyaszowa Kępina</strong>) ujawniły serię kradzieży: siedmiorga świń <strong>Józefa Godowskiego</strong>, dwojga prosiąt <strong>Adama Sołoniaka</strong>, świni <strong>Janowej Barankiewiczowej</strong> oraz dojnej kozy <strong>Szymona Frankiewicza</strong> zabitej i zakopanej pod progiem w dzień św. Marcina.</p>
        </article>
        <article id="rozdzial-19" class="chapter-card">
          <h3>Rozdział XIX. Zajście z prebendarzem wilkołaskim (1750) oraz elekcja i taksy 1746 r. (#116–#121)</h3>
          <p>Na <code>pag. 58v–59v</code> (#116–#118) zapisano m.in. skazanie zbiegłego chłopca <strong>Krzysztofa</strong> na <code>30</code> plag w procesie <strong>Walentego Jorgiela</strong> z <strong>Adamową Tokarczykową</strong>, najście nocne <strong>Wojciecha Musioła</strong> na Pasieczanów (#117) oraz urzędowe zeznanie wójta <strong>Szymona Frankiewicza</strong> i prezydenta <strong>Szymona Marszałkowskiego</strong> o ostrym zajściu słownym między prebendarzem wilkołaskim ks. <strong>Józefem Kietlińskim</strong> a Żydem <strong>Keliaszem Iżyckim</strong> w sieni wójtowskiej (#118).</p>
          <p>Od <code>pag. 60</code> (#119) wszyto starszą warstwę protokołów z <strong>1746 r.</strong>: protestację arendarza <strong>Mośka Abramowicza</strong> przeciw <strong>Marcinowi Szantyce</strong> ze Stróży o awanturę weselną i poronienie ciężarnej żony (#119), dwa cenniki zboża z marca i czerwca <code>1746 r.</code> (pszenica ozima po <code>18</code> i <code>16 zł</code>, #119–#120) oraz uroczystą elekcję władz z lipca <strong>1746 r.</strong> (#121: wójt <strong>Szymon Marszałek</strong>, konsulowie <strong>S. Frankiewicz</strong>, <strong>G. Pilaszkiewicz</strong>, <strong>A. Petrykowski</strong>, <strong>W. Potokowicz</strong>, ławnicy <strong>J. Morel</strong>, <strong>M. Łaszkowicz</strong> i pięciu cechmistrzów).</p>
        </article>
        <article id="rozdzial-20" class="chapter-card">
          <h3>Rozdział XX. Spory podskarbich brackich 1746 r. i wizja szkód z 1738 r. (#122–#125)</h3>
          <p>Na <code>pag. 61v–62v</code> (#122–#124) zapisano sprawy majątkowe i dyscyplinarne jesieni <strong>1746 r.</strong>: proces <strong>Macieja Frugi</strong> z <strong>Wojciechem Busiem</strong> o <code>20 zł</code> po <strong>Jakubie Troyczaku</strong> (#122), kwitację z podpisem hebrajskim rzeźnika <strong>Jakuba Gorajskiego</strong> dla wdów <strong>Pawłowej Wiatrkowej</strong> i <strong>Bartłomiejowej Decykowej</strong> (po <code>12 zł</code> na poczet długu <strong>Jana Chamowicza</strong>, #122–#123), libertację pogorzelca <strong>Macieja Taraszkiewicza</strong> (#123) oraz wyrok apelacyjny w bójce podskarbich Bractwa Różańca Świętego — <strong>Macieja Frugi</strong> i <strong>Jana Szubartowskiego</strong> (#124).</p>
          <p>Ostatni skan Partii 5 (<code>pag. 63</code>, #125) zachował wklejone dwa akty z maja <strong>1738 r.</strong>: urzędową wizję <strong>Mikołaja Biegaja</strong> i <strong>Jana Boguty</strong> szkody <code>20</code> snopów żyta u <strong>Macieja Frugi</strong> (<code>15</code> snopów do zwrotu przez <strong>Wojciecha Żakowskiego</strong> i <strong>Marcina Cwiekę</strong>) oraz <em>Targ Świąteczny</em> zboża z 1738 r. (pszenica ozima po <code>10 zł</code>, żyto po <code>8 zł</code>, owies po <code>4 zł</code>).</p>
        </article>'''

analytics_p5 = '''
        <div class="card">
            <div class="card-header"><span>Karta 17 • Skany #101–#107 (1742–1750)</span><span class="tag">Przedmieścia / Blumberg / Dzierzkowice</span></div>
            <p><strong>Zakres:</strong> <code>pag. 50–54</code> (luki puste <code>51v, 53v</code>). Rachunki 1742–1744 Piasku (<code>812 zł 27 gr</code>), Zarzecza (<code>876 zł 22 gr</code>) i Gór z Podlesiem (<code>703 zł 29 gr</code>), dwie intromisje <strong>Mośka Lewkowicza</strong> z aprobatą <strong>P. C. A. Blumberga</strong> (<code>250 zł</code> i <code>850 zł</code>) oraz darowizna <code>200 zł</code> długu W. Czapnika przez sołtysa W. Rycerza z Dzierzkowic na Kościół Kraśnicki.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 18 • Skany #108–#115 (1750)</span><span class="tag">Spadek / Kradzież trzody</span></div>
            <p><strong>Zakres:</strong> <code>pag. 54v–58</code>. Proces spadkowy F. Barankiewicza z K. Barankiewiczową i K. Młynarskim (<code>10 zł</code> spłaty), ugoda J. Okonia z M. Młynarczykiem (<code>5 zł</code>), skarga bracka na braci Zdybów oraz zeznania 5 świadków (w tym M. Kępiny) w aferze kradzieży 7 świń J. Godowskiego, prosiąt A. Sołoniaka i kozy S. Frankiewicza.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 19 • Skany #116–#121 (1746–1750)</span><span class="tag">Elekcja 1746 / Targi / Kietliński</span></div>
            <p><strong>Zakres:</strong> <code>pag. 58v–61</code>. Wyrok na chłopca Krzysztofa (<code>30</code> plag), najście W. Musioła na Pasieczanów, zajście ks. J. Kietlińskiego z Keliaszem Iżyckim, skarga arendarza M. Abramowicza na M. Szantykę ze Stróży, cenniki zbóż z <code>1746 r.</code> (pszenica ozima <code>18 zł</code>) oraz <strong>elekcja władz 1746 r.</strong> (wójt Sz. Marszałek).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 20 • Skany #122–#125 (1738, 1746)</span><span class="tag">Podskarbiowie / Wizja 1738</span></div>
            <p><strong>Zakres:</strong> <code>pag. 61v–63</code>. Kwitacja hebrajska rzeźnika J. Gorajskiego dla wdów Wiatrkowej i Decykowej (po <code>12 zł</code>), libertacja pogorzelca M. Taraszkiewicza, proces apelacyjny podskarbich brackich M. Frugi i J. Szubartowskiego, wizja szkody <code>20</code> snopów żyta oraz <strong>Targ Świąteczny 1738 r.</strong> (pszenica <code>10 zł</code>).</p>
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
        "AP Lublin • Zespół 35/40/0 • Sygn. 35/40/0/1/28 (dawna sygn. 12 / mikr. 110361) [1708–1768]",
        "AP Lublin • Zespół 35/40/0 • Sygn. 35/40/0/1/30 (dawna sygn. 14 / mikr. 110363) [1733–1752]"
    )
    .replace(
        "Akta Miasta Kraśnika – Liber Electionum Miasta Kraśnika (J28)",
        "Akta Miasta Kraśnika – Dekreta, Manifesta, Wizje i Regestra (J30)"
    )
    .replace(
        "Liber electionum miasta Kraśnika (1708–1768) • Partie 1–10 (100% woluminu • skany 1–237 z 237) • Sygn. 35/40/0/1/28",
        "[Księga ogólna burmistrzowsko-radziecka] / Dekreta, Manifesta, Wizje, Regestra i Symplowe (1733–1752) • Partie 1–5 (skany 1–125 z 176) • Sygn. 35/40/0/1/30"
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
        "Postęp Indeksacji Jednostki 30"
    )
    .replace(
        "Partie 1–10: 237 / 237 skanów (100% woluminu: metryki, oprawa, fol. 1r–119v) • AP Lublin • AP Lublin",
        "Partie 1–5: 125 / 176 skanów (metryki, oprawa, pag. 1–63) • AP Lublin"
    )
    .replace(
        "krasnik_j28_slownik_genealogiczny.csv",
        "krasnik_j30_slownik_genealogiczny.csv"
    )
    .replace(
        "Jednostki 28",
        "Jednostki 30"
    )
    .replace(
        "jednostka/6990228",
        "jednostka/6990251"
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

output_path = '/home/ubuntu/workspace/Gen/krasnik_j30_kompendium_calosc.html'
with open(output_path, 'w', encoding='utf-8') as f:
    f.write(html_out)

print(f"Generated {output_path} successfully ({len(html_out)} bytes).")
