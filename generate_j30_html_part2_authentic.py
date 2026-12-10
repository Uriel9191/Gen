#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 2 Jednostki 30 (skany #1-#50 z 176) — Generator krasnik_j30_kompendium_calosc.html
w pełnej zgodności z kanonem UI/DOM J40.
"""
import json

with open('/home/ubuntu/workspace/Gen/main_data_j30_part2.json', encoding='utf-8') as f:
    main_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/gen_data_j30_part2.json', encoding='utf-8') as f:
    gen_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/generate_j30_html_part1_authentic.py', encoding='utf-8') as f:
    j30_p1_src = f.read()

with open('/home/ubuntu/workspace/Gen/generate_j28_html_part10_authentic.py', encoding='utf-8') as f:
    j28_src = f.read()

ns = {}
exec(
    j28_src[:j28_src.index("monograph_html = '''")]
    .replace("main_data_j28_part10.json", "main_data_j30_part2.json")
    .replace("gen_data_j28_part10.json", "gen_data_j30_part2.json"),
    ns
)
head_part = ns['head_part'].replace(
    "Jednostka 28 – Liber Electionum Miasta Kraśnika (1708–1768)",
    "Jednostka 30 – Dekreta, Manifesta, Wizje i Regestra Miasta Kraśnika (1733–1752)"
)

# Pobieramy Rozdziały I–IV oraz Karty 1–4 z Partii 1
mono_p1_start = j30_p1_src.index("monograph_html = '''") + len("monograph_html = '''")
mono_p1_end = j30_p1_src.index("'''\n\nanalytics_html")
monograph_p1 = j30_p1_src[mono_p1_start:mono_p1_end]

anal_p1_start = j30_p1_src.index("analytics_html = '''") + len("analytics_html = '''")
anal_p1_end = j30_p1_src.index("'''\n\nmain_data_json")
analytics_p1 = j30_p1_src[anal_p1_start:anal_p1_end]

monograph_p2 = '''
        <article id="rozdzial-5" class="chapter-card">
          <h3>Rozdział V. Spory cechowe, nocna wyprawa strażnika i targi zbożowe 1734 r. (#26–#33)</h3>
          <p>Na <code>pag. 10v–12</code> (#26–#29) odnotowano dalszy ciąg konfliktu między szafarzem <strong>Mikołajem Okuniem</strong> a <strong>Michałem Grymutą</strong>, obdukcję ran <strong>Stanisława Sidaczyka</strong> po zasadzce <strong>Marcina Łaszkowicza</strong> w bramie, protestację <strong>Kazimierza Stachowicza</strong> przeciw Okuniowi (#27) oraz wielowątkową inkwizycję na żądanie <strong>Augustyna Piotrowczyka</strong> w sprawie kradzieży miodu z <code>8</code> starych i <code>2</code> młodych ulów (#27–#29). Zeznania karczmarza <strong>Leyzora Dawidowicza</strong>, strażnika miejskiego <strong>Wojciecha Bojka</strong> i <strong>Mikołaja Biegańczyka</strong> odtwarzają topografię nocnych wędrówek przez gospody <strong>Szyi</strong>, <strong>Judki</strong>, <strong>Rochli</strong> i <strong>Śmigielskiego</strong>.</p>
          <p>Na <code>pag. 12v–14</code> (#30–#33) zapisano targ śródpostny zbóż z <strong>1734 r.</strong> (pszenica ozima <code>6 zł 15 gr</code>, jara <code>4 zł 10 gr</code>, żyto <code>3 zł</code>, jęczmień i tatarka <code>2 zł</code>, owies <code>1 zł 20 gr</code>, groch <code>6 zł</code>), protestację <strong>Matyasza Frugi</strong> przeciw młynarzowi <strong>Stanisławowi Wilczyńskiemu</strong> o wpis pasierba <strong>Marcina</strong> do cechu szewskiego oraz głośny proces o pobicie <strong>Jana Fijałkowicza</strong> na podsieniu u kramnic przez szafarza <strong>Mikołaja</strong> i <strong>Krzysztofa Grymków</strong> (<code>7</code> dni wieży dla Fijałkowicza, grzywny dla obu stron na Zamek i do Kaplicy Różańcowej, #31–#33).</p>
        </article>
        <article id="rozdzial-6" class="chapter-card">
          <h3>Rozdział VI. Taksy zastawów, pomiar gruntów i Uniwersał fortyfikacyjny Ordynata Zamoyskiego (#34–#39)</h3>
          <p>W kwietniu i maju <strong>1734 r.</strong> (#34–#38) urząd szacował zastawy po zmarłym <strong>Janie Kępie Starym</strong> (sukno u <strong>Marka Jozefowicza</strong> za <code>10 zł 25 gr</code>) i <strong>Janie Jazdyku</strong> (żupan za <code>9 zł</code>), wymierzył <strong>Pinkwasowi Dawidowiczowi</strong> grunt za starym parkanem na skład drzewa (<code>18 × 12</code> łokci, #35–#36), rozstrzygnął sprawę <strong>Jana Sobczyka</strong> z Księżej Rzeczycy przeciw <strong>Jędrzejowi Pionkowi</strong> (funt wosku i noc więzienia, #36) oraz komplanację <strong>Jana Kępy</strong> z siostrą <strong>Marcinową Cwickową</strong> (<code>6 zł 12 gr</code>, podpisy <strong>Jana Borzęckiego</strong>, <strong>Wawrzyńca Pilaszkiewicza</strong> i burmistrzów, #37).</p>
          <p>Kluczowe źródło skarbowo-wojskowe stanowi karta <code>pag. 17</code> (#39): po majowym rozmiarkowaniu ogrodu <strong>Wiatrowiczów</strong> i <strong>Jana Jazdyka</strong> przy ulicy do kościoła Loreto oraz nowym targu zbożowym z <strong>30 V 1734 r.</strong> wpisano uniwersał ordynata <strong>Michała Zdzisława Zamoyskiego</strong>, wojewody smoleńskiego, nakazujący wszystkim miastom i wsiom ordynackim wysłanie ludzi pieszych z rydlami na <code>3</code> tygodnie do sypania fortyfikacji Zamościa.</p>
        </article>
        <article id="rozdzial-7" class="chapter-card">
          <h3>Rozdział VII. Tumult z Hoplikowiczem, sprawy obyczajowe i bójka z poddanymi z Rzeczycy (#40–#47)</h3>
          <p>Na <code>pag. 17v–19</code> (#40–#44; skan #41 jest dubletem mikrofilmowym karty <code>17v</code>) skazano młynarkę <strong>Stanisławową Wilczyńską</strong> na <code>15</code> grzywien za klątwy (#40), a następnie przeprowadzono serię przesłuchań w sprawie tumultu między szafarzem <strong>Mikołajem Grymkiem</strong> a <strong>Mośkiem Szymonowiczem</strong>, <strong>Mośkiem Hoplikowiczem</strong> i <strong>synem Maryanczynym</strong> o konia zabranego na Stróżę (#40–#44). Z kolei na <code>pag. 19–19v</code> (#44–#45) zapisano zeznania w sprawie obyczajowej <strong>Jana Fiszera (Kotlarza)</strong> i <strong>Kazimierzowej Pilaszkiewiczowej</strong>.</p>
          <p>W lipcu <strong>1734 r.</strong> (#45–#47) przed sądem złożonym z udziałem administratora oraz ekonoma z Kamienia rozpatrzono krwawą bójkę w karczmie Maryanki między poddanymi <strong>Michała Wronowskiego</strong> z Rzeczycy Ziemiańskiej (<strong>Grzegorz Bitka</strong>, <strong>Marcin Zdyb</strong>) a mieszczanami kraśnickimi (<strong>Grzegorz Kowal / Rycyk</strong>, <strong>Wojciech</strong>, <strong>Michał</strong> i <strong>Krzysztof Grymkowie</strong>), zakończoną karami grzywien na Zamek, Sąd i Kaplicę Różańcową, tygodniem więzienia i przeprosinami <strong>Aleksandra Wronowskiego</strong> (#47).</p>
        </article>
        <article id="rozdzial-8" class="chapter-card">
          <h3>Rozdział VIII. Libertacja budowlana i kasacja bezprawnego dekretu na młynarkę Wilkową (#47–#50)</h3>
          <p>Na <code>pag. 20v–21</code> (#47–#48) uregulowano spór spadkowy <strong>Antoniego Szulcińskiego</strong> i <strong>Kazimierza Stachowicza</strong> o chałupę oszacowaną na <code>70 zł</code>, udzielono rocznej libertacji budowlanej <strong>Augustynowi Piaseckiemu</strong> do św. Jana Chrzciciela <code>1735 r.</code> oraz otaksowano zastawy odzieży u <strong>Mośki Abramowicza</strong> i <strong>Mośki Józefowicza</strong> (<strong>Józefowa Surowska</strong>, <strong>Marcin Zdyb</strong>, <strong>Andrzej Synkowicz</strong>).</p>
          <p>Zwieńczeniem Partii 2 jest wyjątkowy akt ustrojowo-sądowy z <strong>21 VIII 1734 r.</strong> na <code>pag. 21v–22</code> (#49–#50): ekonom generalny Ordynacji Zamoyskiej <strong>Samuel Wierzbowski</strong> po osobistym śledztwie ostro skarcił radnych kraśnickich za bezprawne skazanie na pręgierz i plagi <strong>Maryanny Wilkowej</strong> (żony młynarza miejskiego <strong>Stanisława Wilka</strong>) z pozwu przeora konwentu ks. <strong>Palkowskiego</strong> i donosu <strong>Łukasza Poręby</strong> — bez inkwizycji i bez obecności męża. Ekonom całkowicie skasował i nakazał wymazać wyrok z ksiąg miejskich pod utratą urzędów, przywracając honor rodzinie Wilków.</p>
        </article>'''

analytics_p2 = '''
        <div class="card">
            <div class="card-header"><span>Karta 5 • Skany #26–#33 (1734)</span><span class="tag">Inkwizycje / Cennik zbóż</span></div>
            <p><strong>Zakres:</strong> <code>pag. 10v–14</code>. Obdukcja S. Sidaczyka, zeznania L. Dawidowicza, strażnika W. Bojka i M. Biegańczyka o nocnych wędrówkach i kradzieży miodu z 10 ulów A. Piotrowczyka, <strong>Targ śródpostny zbóż 1734 r.</strong> (pszenica ozima <code>6 zł 15 gr</code>) oraz wyrok w bójce J. Fijałkowicza z braćmi Grymkami (<code>7</code> dni wieży).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 6 • Skany #34–#39 (1734)</span><span class="tag">Ordynacja / Zastawy / Zamość</span></div>
            <p><strong>Zakres:</strong> <code>pag. 14v–17</code>. Taksy zastawów (J. Kępa Stary, J. Jazdyk), pomiar gruntu za parkanem dla Pinkwasa Dawidowicza (<code>18 × 12</code> łokci), komplanacja J. Kępy z M. Cwickową (<code>6 zł 12 gr</code>, podpis J. Borzęckiego), cennik zbóż z <code>30 V 1734 r.</code> oraz <strong>uniwersał Michała Zdzisława Zamoyskiego</strong> o wysyłce pieszych z rydlami do fortyfikacji Zamościa.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 7 • Skany #40–#47 (1734)</span><span class="tag">Dublet / Tumulty / Rzeczyca</span></div>
            <p><strong>Zakres:</strong> <code>pag. 17v–20v</code> (<code>#41</code> dublet <code>17v</code>). Wyrok <code>15</code> grzywien na S. Wilczyńską, tumult między M. Grymkiem a M. Szymonowiczem i M. Hoplikowiczem, sprawa obyczajowa J. Kotlarza z K. Pilaszkiewiczową oraz dekret w bójce poddanych M. Wronowskiego z Rzeczycy Ziemiańskiej z braćmi Grymkami i G. Kowalem.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 8 • Skany #47–#50 (1734)</span><span class="tag">Libertacja / Kasacja dekretu</span></div>
            <p><strong>Zakres:</strong> <code>pag. 20v–22</code>. Spór spadkowy A. Szulcińskiego z K. Stachowiczem (chałupa za <code>70 zł</code>), libertacja budowlana A. Piaseckiego do <code>1735 r.</code>, taksy zastawów odzieży oraz <strong>dekret kasacyjny Samuela Wierzbowskiego</strong> (21 VIII 1734) unieważniający niesłuszne skazanie na pręgierz młynarki Maryanny Wilkowej.</p>
        </div>'''

monograph_html = monograph_p1 + monograph_p2
analytics_html = analytics_p1 + analytics_p2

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
        "[Księga ogólna burmistrzowsko-radziecka] / Dekreta, Manifesta, Wizje, Regestra i Symplowe (1733–1752) • Partie 1–2 (skany 1–50 z 176) • Sygn. 35/40/0/1/30"
    )
    .replace(
        "Rozdziały I–XL (Kompletna Monografia)",
        "Rozdziały I–VIII (Partie 1–2)"
    )
    .replace(
        "Karty 1–40 (Pełna Synteza)",
        "Karty 1–8 (Partie 1–2)"
    )
    .replace(
        "Postęp Indeksacji Jednostki 27",
        "Postęp Indeksacji Jednostki 30"
    )
    .replace(
        "Partie 1–10: 237 / 237 skanów (100% woluminu: metryki, oprawa, fol. 1r–119v) • AP Lublin • AP Lublin",
        "Partie 1–2: 50 / 176 skanów (metryki, oprawa, pag. 1–22) • AP Lublin"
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
