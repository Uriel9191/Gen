#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 2 Jednostki 31 (skany #1-#50 z 497) — Generator krasnik_j31_kompendium_calosc.html
Generuje pełne kompendium J31 dla Partii 1-2 (50 skanów, 145 profili genealogicznych, 0 duplikatów).
"""
import json

with open('/home/ubuntu/workspace/Gen/main_data_j31_part2.json', encoding='utf-8') as f:
    main_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/gen_data_j31_part2.json', encoding='utf-8') as f:
    gen_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/generate_j28_html_part10_authentic.py', encoding='utf-8') as f:
    j28_src = f.read()

with open('/home/ubuntu/workspace/Gen/generate_j31_html_part1_authentic.py', encoding='utf-8') as f:
    j31_p1 = f.read()

def extract_var(src, var_name):
    marker = f"{var_name} = '''"
    s = src.index(marker) + len(marker)
    e = src.index("'''", s)
    return src[s:e]

ns = {}
exec(
    j28_src[:j28_src.index("monograph_html = '''")]
    .replace("main_data_j28_part10.json", "main_data_j31_part2.json")
    .replace("gen_data_j28_part10.json", "gen_data_j31_part2.json"),
    ns
)
head_part = ns['head_part'].replace(
    "Jednostka 28 – Liber Electionum Miasta Kraśnika (1708–1768)",
    "Jednostka 31 – Księga dekretów urzędu wójtowskiego i ławniczego Miasta Kraśnika (1738–1745)"
)

mono_p1 = extract_var(j31_p1, 'monograph_html')
anal_p1 = extract_var(j31_p1, 'analytics_html')

monograph_p2 = '''
        <article id="rozdzial-5" class="chapter-card">
          <h3>Rozdział V. Spory o szkody polne i ugody braterskie na Piasku i Górach (#26–#32)</h3>
          <p>Na <code>pag. 11–14</code> (#26–#32) zapisano serię spraw z maja <strong>1738 r.</strong>: skargę <strong>Michała Grymuzy</strong> przeciw szafarzowi <strong>Mikołajowi Biegajowi</strong> o grabienie brzemiennej żony (#26, zakończoną ugodą #32), wizję <code>15 snopów</code> szkody w życie <strong>Macieja Frugi</strong> oraz głośne zajście z <strong>Wojciechem Żakowskim</strong>, który podczas wizji znieważył ławników <strong>Franciszka Potokowicza</strong> i <strong>Mikołaja Grzymka</strong> (#26–#27, #31–#32).</p>
          <p>W tym samym bloku wpisano intromisję <strong>Adama i Ewy Sołoniaków</strong> do niwki <em>Grymuzińskiej</em> na Górach za <code>70 zł</code> (#28) oraz ważny dwuetapowy dział braci rodzonych <strong>Mikołaja i Tomasza Nowaczków</strong> na Przedmieściu Piasku (kwatery <em>Nowaczkowska</em> i <em>Kowalska</em> po stryju <strong>Krzysztofie Nowaczku</strong>, ze spłatą siostry <strong>Teresy Właczkowej</strong> udokumentowaną w <code>1725 r.</code>, #28–#31).</p>
        </article>
        <article id="rozdzial-6" class="chapter-card">
          <h3>Rozdział VI. Konflikty sąsiedzkie, kradzież u Żydówki Łaskownej i zastawy 1738 r. (#33–#39)</h3>
          <p>Karty <code>pag. 14v–17v</code> (#33–#39) przynoszą sprawę o kalumnię na rynku między <strong>Maciejem Latosiewiczem</strong> a <strong>Marcinową Ćwiekową</strong> (oskarżenie o rozkradanie pieniędzy z pogorzeliska, skwitowane grzywnami i vadium <code>12 grzywien</code>, #33, #35–#37), taksę kożucha <strong>Antoniego Latosiewicza</strong> u <strong>Szapsy Lewkowicza</strong> (#33) oraz przysięgę Żyda <strong>Marka</strong> na rodał przed administratorem <strong>Maciejem Kamińskim</strong> (#33).</p>
          <p>Zapisano także intromisję <strong>Macieja i Zofii Frugów</strong> do chałupki za <code>18 zł</code> od <strong>Antoniego Janickiego</strong>, notatkę o podkopaniu i okradzeniu nocującego <strong>Antoniego Rydzinskiego</strong> z konwisarzami z Niemiec u Żydówki <strong>Łaskownej</strong> (#34), obligację zastawną <strong>Jana Kępy</strong> dla <strong>Szymona Bańki</strong> na niwce <em>Piaseckiej</em> za <code>91 zł</code> (#36–#37) oraz surowy wyrok na <strong>Wojciecha Żakowskiego</strong> za znieważenie ławników i pisarza <strong>Andrzeja Sadowskiego</strong> (#37–#39).</p>
        </article>
        <article id="rozdzial-7" class="chapter-card">
          <h3>Rozdział VII. Proces spadkowy po Wojciechu Tokarzu i dekret obyczajowy 1738 r. (#40–#45)</h3>
          <p>Na <code>pag. 18–20v</code> (#40–#45) utrwalono apelację cechową <strong>Franciszka i Wojciecha Potokowiczów</strong> przeciw starszym cechu szewskiego (#40), obszerny proces spadkowy <strong>Pawłowej Swietlińskiej</strong> i jej syna <strong>Antoniego Tokarza</strong> przeciw pasierbowi <strong>Pawłowi Tokarczykowi</strong> o podział ćwierci i spłaty po nieboszczyku <strong>Wojciechu Tokarzu</strong> (#40–#42), a także protestację <strong>Macieja Frugi</strong> przeciw szwagrowi <strong>Marcinowi Latosiewiczowi</strong> (#42).</p>
          <p>Szczególne znaczenie obyczajowe ma głośna sprawa karna przeciw młodzianowi <strong>Kazimierzowi Cwiece</strong> i wdowie <strong>Katarzynie Kaweynej</strong> o grzech cielesny w pokrewieństwie (#42–#45): mimo łagodzącej wyrok troski o osierocone dzieci sąd wymierzył im wysokie grzywny (<code>45</code> i <code>32</code> grzywny na zakrystię, Bractwo Różańcowe, skarb, dwór, sąd, reparację więzienia i szpital św. Ducha) oraz publiczną pokutę leżenia krzyżem w kościele.</p>
        </article>
        <article id="rozdzial-8" class="chapter-card">
          <h3>Rozdział VIII. Zajścia cechowe, obdukcje i szkody polne w sierpniu 1738 r. (#46–#50)</h3>
          <p>Karty <code>pag. 21–23</code> (#46–#50) dokumentują burzliwe wydarzenia sierpnia <strong>1738 r.</strong>: wizję w ogrodzie <strong>Walentego Rogulskiego</strong> i jego spór z <strong>Augustynem Piotrowczykiem</strong> (#46), gwałtowną bójkę podczas kongregacji braci cechu szewskiego w domu <strong>Piotra Potokowicza</strong> między deputatem Trybunału Zamojskiego <strong>Mikołajem Okuniem</strong> a braćmi <strong>Michałem i Adamem Sołoniakami</strong> (#46–#47), oraz wzajemne obdukcje i protestacje <strong>Kazimierzowej Pilaszkiewiczowej</strong> i <strong>Wojciecha Czostkowicza</strong> (#47).</p>
          <p>Końcowe karty partii zamykają spory o zbiory i szkody polne: wyrok w sprawie <strong>Wawrzyńca Josia</strong> z <strong>Kazimierzem Tkarczykiem</strong> o pszenicę jarą (#48), rozliczenie długu <strong>Macieja Łosiejowskiego</strong> z <strong>Michałem Grymuzą</strong> (#48–#49), wizje i dekret o szkody w życie i owsie <strong>Mikołaja Nowaczka</strong> (#48–#50) oraz zeznanie <strong>Antoniego Boguty</strong> w sprawie słupa granicznego <strong>Wojciecha Żakowskiego</strong> (#50).</p>
        </article>'''

analytics_p2 = '''
        <div class="card">
            <div class="card-header"><span>Karta 5 • Skany #26–#32 (1738, wzm. 1725)</span><span class="tag">Piasek / Górne / Żakowski</span></div>
            <p><strong>Zakres:</strong> <code>pag. 11–14</code>. Wizja <code>15 snopów</code> szkody w życie M. Frugi i znieważenie ławników przez W. Żakowskiego, intromisja Sołoniaków na Górach (<code>70 zł</code>) oraz ugoda braci <strong>Mikołaja i Tomasza Nowaczków</strong> na Piasku (z przywołaniem kwitacji z <code>1725 r.</code>).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 6 • Skany #33–#39 (1738)</span><span class="tag">Kalumnia / Kradzież / Obligacja</span></div>
            <p><strong>Zakres:</strong> <code>pag. 14v–17v</code>. Proces o kalumnię pogorzeliskową (M. Latosiewicz vs M. Ćwiekowa), przysięga Żyda Marka na rodał, okradzenie A. Rydzinskiego u Żydówki Łaskownej, obligacja <strong>Jana Kępy</strong> na niwce Piaseckiej (<code>91 zł</code>) oraz surowy wyrok na W. Żakowskiego.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 7 • Skany #40–#45 (1738)</span><span class="tag">Spadek Tokarza / Dekret karny</span></div>
            <p><strong>Zakres:</strong> <code>pag. 18–20v</code>. Dział spadkowy po <strong>Wojciechu Tokarzu</strong> (P. Swietlińska i A. Tokarz vs P. Tokarczyk), apelacja cechowa Potokowiczów oraz głośny dekret obyczajowy przeciw K. Cwiece i K. Kaweynej (<code>45</code> i <code>32</code> grzywny na kościół, bractwo, szpital i urząd).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 8 • Skany #46–#50 (1738)</span><span class="tag">Cech szewski / Szkody polne</span></div>
            <p><strong>Zakres:</strong> <code>pag. 21–23</code>. Bójka deputata <strong>Mikołaja Okunia</strong> z braćmi Sołoniakami na sesji cechu szewskiego, obdukcja K. Pilaszkiewiczowej, spory o szkody w owsie M. Nowaczka (<code>1,5 kopy</code>) oraz zeznanie A. Boguty w sprawie słupa W. Żakowskiego.</p>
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
        "Kompendium Źródłowe Miasta Kraśnika (1738–1745) • Sygn. 35/40/0/1/31"
    )
    .replace(
        "Archiwum Państwowe w Lublinie • Zespół 35/40/0/1/28z (Akta miasta Kraśnika)",
        "Archiwum Państwowe w Lublinie • Zespół 35/40/0/1/31 (Akta miasta Kraśnika)"
    )
    .replace(
        "Księga wójtowsko-radziecka spraw sądowych (1742–1743) • Partie 1–10 (komplet: skany 1–248 z 248) • Sygn. 35/40/0/1/28z",
        "Księga dekretów urzędu wójtowskiego i ławniczego (1738–1745) • Partie 1–2 (skany 1–50 z 497) • Sygn. 35/40/0/1/31"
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
        "Partie 1–2 (50 / 497 skanów)"
    )
    .replace(
        "Archiwum Państwowe w Lublinie • Sygn. 35/40/0/1/28z • Akta miasta Kraśnika (1742–1743)",
        "Archiwum Państwowe w Lublinie • Sygn. 35/40/0/1/31 • Akta miasta Kraśnika (1738–1745)"
    )
    .replace(
        "Komplet: 248 / 248 skanów (1742–1743) • AP Lublin",
        "Partie 1–2: 50 / 497 skanów (metryki, okładka, pag. 1–23) • AP Lublin"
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

print(f"Wygenerowano krasnik_j31_kompendium_calosc.html (Partie 1-2: {len(main_data)} skanów, {len(gen_data)} profili, {total_mentions} wzmianek).")
