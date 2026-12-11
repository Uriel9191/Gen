#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 2 Jednostki 32 (skany #1-#50 z 306) — Generator krasnik_j32_kompendium_calosc.html
Generuje pełne kompendium J32 dla Partii 1-2 (50 skanów, 196 profili genealogicznych, 0 duplikatów).
"""
import json

with open('/home/ubuntu/workspace/Gen/main_data_j32_part2.json', encoding='utf-8') as f:
    main_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/gen_data_j32_part2.json', encoding='utf-8') as f:
    gen_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/generate_j28_html_part10_authentic.py', encoding='utf-8') as f:
    j28_src = f.read()

with open('/home/ubuntu/workspace/Gen/generate_j32_html_part1_authentic.py', encoding='utf-8') as f:
    j32_p1 = f.read()

def extract_var(src, var_name):
    marker = f"{var_name} = '''"
    s = src.index(marker) + len(marker)
    e = src.index("'''", s)
    return src[s:e]

ns = {}
exec(
    j28_src[:j28_src.index("monograph_html = '''")]
    .replace("main_data_j28_part10.json", "main_data_j32_part2.json")
    .replace("gen_data_j28_part10.json", "gen_data_j32_part2.json"),
    ns
)
head_part = ns['head_part'].replace(
    "Jednostka 28 – Liber Electionum Miasta Kraśnika (1708–1768)",
    "Jednostka 32 – Księga ogólna wójtowsko-ławnicza (czystopis) Miasta Kraśnika (1745–1749, 1755)"
)

mono_p1 = extract_var(j32_p1, 'monograph_html')
anal_p1 = extract_var(j32_p1, 'analytics_html')

monograph_p2 = '''
        <article id="rozdzial-5" class="chapter-card">
          <h3>Rozdział V. Sprawa zboża popkowickiego, cerulik Jakub i płótno zgrzebne oraz wosk dla Bractwa Różańca Świętego (październik–listopad 1745, #26–#33)</h3>
          <p>Na <code>pag. 11–14v</code> (#26–#33) sąd wójtowski wymierzył karę <strong>Stanisławowi Wójcikowi</strong> za przyjęcie nocą skradzionego żyta z Popkowic (<code>8 grzywien</code> do kaplicy Matki Najświętszej Różańcowej i <code>4 grzywny</code> sądowi, zamienione następnie przed skarbnikami Bractwa Różańca Św. na <code>4 funty wosku</code> na kwiaty w <code>1746 r.</code>, #26, #32) oraz za pobicie służebnej <strong>Maryny Piorunkówny</strong> (<code>7 grzywien</code> dla niej i <code>4 grzywny</code> sądowi, #27–#28).</p>
          <p>Równocześnie <strong>Jakub Cerulik</strong> dochodził od <strong>Macieja Frugi</strong> <code>10 zł</code> za kurację (#26), <strong>Szymon Eliaszowicz</strong> uzyskał <code>19 zł 15 gr</code> od <strong>Wojciecha Żakowskiego</strong> (#26–#27), <strong>Oszyia Moskowicz</strong> otrzymał intromisję na grunt <strong>Balcera Racinowskiego</strong> za <code>46 zł</code> (#30), <strong>Janowa Ćwikowa</strong> wygrała spór o <code>15 łokci</code> płótna zgrzebnego z <strong>Szymonem Krzyżowskim</strong> (#31–#32), a <strong>Maciej Latoszowicz</strong> z <strong>Marcinem Kozą</strong> starli się w karczmie u Leybusia o snopki Pana Lenczowskiego (#29, #31–#33).</p>
        </article>
        <article id="rozdzial-6" class="chapter-card">
          <h3>Rozdział VI. Kryzys w cechu szewskim: proces o bezprawne bicie bez schyłku braterskiego i apelacja do Trybunału Zamoyskiego (listopad–grudzień 1745, #34–#40)</h3>
          <p>Karty <code>pag. 15–18</code> (#34–#40) odsłaniają ostry konflikt wewnątrz elity rzemieślniczej Kraśnika: burmistrz <strong>Franciszek Potokowicz</strong> z żoną <strong>Jadwigą</strong> starli się z <strong>Maciejem Frugą</strong> (#33–#34), a na sesji cechu szewskiego Starszy Cechmistrz <strong>Wojciech Potokowicz</strong> i Vice-Cechmistrz <strong>Michał Grymuza</strong> kazali spoliczkować i obić obyczajami bez schyłku braterskiego <strong>Antoniego Szulcińskiego</strong> oraz braci <strong>Michała, Adama i Wawrzyńca Pefsoniaków</strong> (przy udziale <strong>Antoniego i Jana Okoniów</strong>, #34–#38).</p>
          <p>Po przesłuchaniu świadków (<strong>Jędrzeja Jankowicza</strong>, <strong>Augustyna Jazdzyka</strong>, <strong>Piotra Potokowicza</strong>) sąd miejski uznał złamanie 6. artykułu praw cechowych, skazał cechmistrza <strong>Wojciecha Potokowicza</strong> i <strong>Antoniego Okonia</strong> na wosk do ołtarza św. Anny oraz grzywny i więzienie, na co cechmistrz <strong>apelował do Najwyższych Sądów Trybunału Zamoyskiego</strong> (#39). Równocześnie na <code>pag. 18</code> (#40) wpisano intromisję <strong>Herszka Lewkowicza</strong> i <strong>Rifki</strong> na plac <em>Ząmbkowski</em> na ul. Lubelskiej za <code>50 zł</code> (z aresztem <strong>Chaimka Moskowicza</strong> i <strong>Rubina Leybusiowicza</strong> do rozsądku u <strong>Rabina Kraśnickiego</strong>).</p>
        </article>
        <article id="rozdzial-7" class="chapter-card">
          <h3>Rozdział VII. Wyrok na burmistrza Potokowicza, spór młynarski i skarga Konwentu na cechy przed Nowym Rokiem 1746 (grudzień 1745 – styczeń 1746, #41–#46)</h3>
          <p>Na <code>pag. 18v–21</code> (#41–#46) dokończono proces o pobicie między <strong>Franciszkim Potokowiczem</strong> a <strong>Maciejem Frugą</strong> — sąd ukarał zarówno Frugę (<code>2 grzywny</code>), jak i burmistrza (<code>2 grzywny</code> pozwanemu i <code>2 grzywny</code> sądowi, przypominając, że urząd burmistrzowski nie powinien bić po gospodach, #41, #43–#44). Rozstrzygnięto też spór młynarza <strong>Jana Szubartowskiego</strong> z <strong>Józefem Kozą</strong> o usypanie jęczmienia na koszu (#41–#42, #44–#45) oraz sprawę wiana <strong>Maryny</strong> córki <strong>Wojciecha Składki</strong> po <strong>Jakubie Troyczaku</strong> (#42).</p>
          <p>Na <code>pag. 21</code> (#46) organista i plenipotent Konwentu Kraśnickiego <strong>Dominik Frankiewicz</strong> wniósł skargę przeciw wszystkim cechmistrzom kraśnickim (krawcom, kuśnierzom, szewcom i kowalom) o zaniedbywanie służby kościelnej, mszy za zmarłych, wychodzenia z wachlami w Boże Narodzenie oraz pracę w święta uroczyste. Bezpośrednio po tym akcie otwarto <strong>Novus Annus 1746</strong> (<code>#46</code>).</p>
        </article>
        <article id="rozdzial-8" class="chapter-card">
          <h3>Rozdział VIII. Testament Rochli Pinkwasówny (1000 zł), ugoda Siejdów z Biegayem i wadium cechowe (styczeń 1746, #47–#50)</h3>
          <p>Pierwsze karty roku <code>1746</code> (<code>pag. 21v–23</code>, #47–#50) dokumentują zapis <code>20 zł</code> przez wdowę <strong>Zofię Rymarzównę</strong> na kwaterze na Piasku dla drugiego męża <strong>Błażeja Młodziana</strong> (#46–#47), dekret <strong>Laskowej wdowy</strong> z kramarzem <strong>Kazimierzem Leśniowskim</strong> (#47) oraz głośną dyspozycję ostatniej woli <strong>Rochli z Pinkwasów Eliaszowiczowej</strong> na <code>1000 zł</code> spadku po ojcu <strong>Pinkwasie Dawidowiczu</strong> (z dekretu <strong>Rabina Szczebrzeskiego</strong> i duchownych kraśnickich, poświadczoną przez wójta <strong>Sz. Marszałka</strong>, burmistrza <strong>F. Potokowicza</strong> i pisarza <strong>A. Sadłowskiego</strong>, #47–#48).</p>
          <p>Ponadto <strong>Bartłomiej Siejda</strong> i <strong>Teresa z Biegayów</strong> z synem <strong>Stefanem Biegayem</strong> zrzekli się za <code>20 zł</code> trzeciej części półłanka <em>Pysikowskiego</em> na rzecz <strong>Mikołaja Biegaya</strong> (#48), wyznaczono komisję do działu spadkowego braci <strong>Jędrzeja i Marcina Jajczyków</strong> (#49), <strong>Wojciech Potokowicz</strong> i <strong>Antoni Szulciński</strong> zapisali wzajemne wadium <code>20 grzywien</code> (#49), a <strong>Jakub Cerulik</strong> otrzymał nakaz przysięgi w bożnicy na rodał w sprawie <code>10 zł</code> za leki od <strong>Macieja Frugi</strong> (#50).</p>
        </article>'''

analytics_p2 = '''
        <div class="card">
            <div class="card-header"><span>Karta 5 • Skany #26–#33 (X–XI 1745)</span><span class="tag">Wosk Bractwa Różańca / Płótno</span></div>
            <p><strong>Zakres:</strong> <code>pag. 11–14v</code>. Wyrok o żyto popkowickie (<code>8 + 4 grzywny</code>, zamiana na <code>4 funty wosku</code>), kuracja J. Cerulika, sprawa S. Eliaszowicza (<code>19 zł 15 gr</code>) oraz <code>15 łokci</code> płótna J. Ćwikowej.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 6 • Skany #34–#40 (XI–XII 1745)</span><span class="tag">Cech szewski / Trybunał Zamoyski</span></div>
            <p><strong>Zakres:</strong> <code>pag. 15–18</code>. Proces o pobicie w cechu szewskim bez schyłku braterskiego, wosk do ołtarza św. Anny, apelacja do Trybunału Zamoyskiego oraz intromisja na plac <em>Ząmbkowski</em> (<code>50 zł</code>).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 7 • Skany #41–#46 (XII 1745 – I 1746)</span><span class="tag">Skarga Konwentu / Novus Annus 1746</span></div>
            <p><strong>Zakres:</strong> <code>pag. 18v–21</code>. Wyrok na burmistrza F. Potokowicza, kradzież na koszu we młynie, skarga Konwentu Kraśnickiego na 4 cechy o służbę kościelną oraz otwarcie roku <code>1746</code>.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 8 • Skany #47–#50 (I 1746)</span><span class="tag">Testament 1000 zł / Wadium 20 grzywien</span></div>
            <p><strong>Zakres:</strong> <code>pag. 21v–23</code>. Testament Rochli Pinkwasówny na <code>1000 zł</code> (dekret Rabina Szczebrzeskiego), ugoda Siejdów z Biegayem (<code>20 zł</code>), dział Jajczyków oraz wadium cechowe <code>20 grzywien</code>.</p>
        </div>'''

monograph_html = mono_p1 + monograph_p2
analytics_html = anal_p1 + analytics_p2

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
        "Kompendium Źródłowe Miasta Kraśnika (1745–1749, 1755) • Sygn. 35/40/0/1/32"
    )
    .replace(
        "Archiwum Państwowe w Lublinie • Zespół 35/40/0/1/28z (Akta miasta Kraśnika)",
        "Archiwum Państwowe w Lublinie • Zespół 35/40/0/1/32 (Akta miasta Kraśnika)"
    )
    .replace(
        "Liber electionum miasta Kraśnika (1708–1768) • Partie 1–10 (100% woluminu • skany 1–237 z 237) • Sygn. 35/40/0/1/28",
        "Księga ogólna wójtowsko-ławnicza (czystopis, 1745–1749, 1755) • Partie 1–2 (skany 1–50 z 306) • Sygn. 35/40/0/1/32"
    )
    .replace(
        "Rozdziały I–XL (Kompletna Monografia)",
        "Rozdziały I–VIII (Partie 1–2)"
    )
    .replace(
        "<span>👥</span> Baza Genealogiczna &amp; Słownik Nazwisk",
        "<span>👥</span> Baza Genealogiczna & Słownik Nazwisk"
    )
    .replace(
        "Wersja kompletna (248 / 248 skanów, Partie 1–10)",
        "Partie 1–2 (50 / 306 skanów)"
    )
    .replace(
        "Archiwum Państwowe w Lublinie • Sygn. 35/40/0/1/28z • Akta miasta Kraśnika (1742–1743)",
        "Archiwum Państwowe w Lublinie • Sygn. 35/40/0/1/32 • Akta miasta Kraśnika (1745–1749, 1755)"
    )
    .replace(
        "Partie 1–10: 237 / 237 skanów (100% woluminu: metryki, oprawa, fol. 1r–119v) • AP Lublin • AP Lublin",
        "Partie 1–2: 50 / 306 skanów (metryki, okładka, pag. 1–23) • AP Lublin"
    )
    .replace(
        "Baza nazwisk (J28z):",
        "Baza nazwisk (J32):"
    )
    .replace(
        "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990228",
        "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990281"
    )
    .replace(
        "krasnik_j28_kompendium_calosc.html",
        "krasnik_j32_kompendium_calosc.html"
    )
    .replace(
        "krasnik_j28_slownik_genealogiczny.csv",
        "krasnik_j32_slownik_genealogiczny.csv"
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

with open('/home/ubuntu/workspace/Gen/krasnik_j32_kompendium_calosc.html', 'w', encoding='utf-8') as f:
    f.write(html_out)

print(f"Wygenerowano krasnik_j32_kompendium_calosc.html (Partie 1-2: {len(main_data)} skanów, {len(gen_data)} profili, {total_mentions} wzmianek).")
