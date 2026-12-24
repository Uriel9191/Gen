#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 7 Jednostki 31 (skany #1-#175 z 497) — Generator krasnik_j31_kompendium_calosc.html
Generuje pełne kompendium J31 dla Partii 1-7 (175 skanów, 442 profili genealogicznych, 0 duplikatów).
"""
import json

with open('/home/ubuntu/workspace/Gen/main_data_j31_part7.json', encoding='utf-8') as f:
    main_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/gen_data_j31_part7.json', encoding='utf-8') as f:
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

def extract_var(src, var_name):
    marker = f"{var_name} = '''"
    s = src.index(marker) + len(marker)
    e = src.index("'''", s)
    return src[s:e]

ns = {}
exec(
    j28_src[:j28_src.index("monograph_html = '''")]
    .replace("main_data_j28_part10.json", "main_data_j31_part7.json")
    .replace("gen_data_j28_part10.json", "gen_data_j31_part7.json"),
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

anal_p1 = extract_var(j31_p1, 'analytics_html')
anal_p2 = extract_var(j31_p2, 'analytics_p2')
anal_p3 = extract_var(j31_p3, 'analytics_p3')
anal_p4 = extract_var(j31_p4, 'analytics_p4')
anal_p5 = extract_var(j31_p5, 'analytics_p5')
anal_p6 = extract_var(j31_p6, 'analytics_p6')

monograph_p7 = '''
        <article id="rozdzial-25" class="chapter-card">
          <h3>Rozdział XXV. Testament Katarzyny Grzymkowej, apelacja Zdyba i spory gorzelnicze (lipiec–sierpień 1740, #151–#157)</h3>
          <p>Na <code>pag. 73v–76v</code> (#151–#157) dokończono manifestację <strong>Jana Politańskiego</strong> przeciw rezydentowi <strong>Franciszkowi Rosidle</strong> (#151) oraz rozstrzygnięto spór o ćwierć roli między <strong>Antonim Tokarczykiem</strong> z żoną a braćmi <strong>Marcinem i Bartoszem Zdybami</strong> (odwołanie do dekretu z <code>1738 r.</code>, apelacja Marcina Zdyba do Trybunału Ordynacji Zamoyskiej, #151).</p>
          <p>Szczególnie cennym dokumentem rodzinnym jest rozporządzenie testamentowe wdowy <strong>Katarzyny Grzymkowej</strong> (po zmarłym <strong>Marcinie Grzymku</strong>) z 29 lipca 1740 r. (#152), dzielącej trzy ćwierci roli (dwie <em>Lisowskie</em> i pustą <em>Niedźwiadkowską</em>) między czworo dzieci: <strong>Mikołaja</strong>, <strong>Krzysztofa</strong>, <strong>Katarzynę</strong> i <strong>Jadwigę</strong> wraz z dokładnym wymiarem dożywocia w zbożu i warzywach. W kolejnych wpisach zawarto ugodę o służbę syna <strong>Tomasza Rachonia</strong> u <strong>Pawła Biegaja</strong> (#153), spory gorzelnicze <strong>Leybusia Ayzykowicza</strong> z <strong>Szymonem Winiarzem</strong> i <strong>Majera Eliaszowicza</strong> z <strong>Marcinem Latosiewiczem</strong> (#155–#157) oraz zeznanie <strong>Pawłowej Czaplińskiej</strong> o spłacie długu mieszczan urzędowskich <strong>Piotra i Ewy Koruchów</strong> u <strong>Szauła Wigdorowicza</strong> sprzed 12–13 lat (#157).</p>
        </article>
        <article id="rozdzial-26" class="chapter-card">
          <h3>Rozdział XXVI. Spór o bity szóstak i wielka bójka w cechu szewskim (sierpień 1740, #158–#166)</h3>
          <p>Karty <code>pag. 77–81</code> (#158–#166) odsłaniają kulisy dwóch głośnych konfliktów w kraśnickim cechu szewskim. Pierwszy dotyczył zhańbienia zgromadzenia przez <strong>Matyasza Frugę</strong> w sporze z <strong>Wojciechem Potokowiczem</strong> (inkwizycja <strong>Mikołaja Grzymka</strong> i <strong>Wawrzyńca Sołoniaka</strong>, wyrok skazujący Frugę na <code>2 funty</code> wosku do ołtarza św. Anny i przeprosiny przed bracią cechową, #160–#162).</p>
          <p>Drugi, znacznie poważniejszy zatarg wybuchł przy piciu miodu na gospodzie między <strong>Grzegorzem Pilaszkiewiczem</strong> a <strong>Stanisławem Kidaczem</strong> o bity szóstak, przeradzając się w krwawą bójkę z udziałem żon, <strong>Adama Sołoniaka</strong> i <strong>Jana Okunia</strong> (zeznania <strong>Antoniego Szulcińskiego</strong>, <strong>Mikołaja Przepała</strong> i <strong>Macieja Hażka</strong>; wyrok z 26 sierpnia 1740 r. i apelacja Pilaszkiewicza do Trybunału Zamoyskiego, #158–#160, #162–#166). Równolegle na <code>pag. 77v</code> (#159) urząd wydzielił pusty plac pogorzeliskowy (<code>12 x 12 łokci</code>) dla <strong>Herszka Saulowicza</strong> i <strong>Judyty Zorachówny</strong>, a <strong>Antoni Janicki</strong> uzyskał ratalną spłatę <code>31 zł</code> od <strong>Szymona Marszałka</strong> (#165).</p>
        </article>
        <article id="rozdzial-27" class="chapter-card">
          <h3>Rozdział XXVII. Kontusz Fabrowicza, spory sąsiedzkie i pobicie podparobczego Pełki (wrzesień 1740, #167–#172)</h3>
          <p>Na <code>pag. 81v–84</code> (#167–#172) odnotowano skargę <strong>Pawła Wiatka</strong> i jego córki <strong>Maciejowej Łapczyny</strong> przeciw teściowej, starej <strong>Łapiskiej</strong> (#167), taksę zastawionego makowego kontusza <strong>Walentego Fabrowicza</strong> u <strong>Icka Oszyjowicza</strong> (<code>12 zł</code>, #167) oraz sąsiedzką protestację <strong>Kazimierza Tokarczyka</strong> przeciw rodzinie <strong>Kazimierza Rachonia</strong> (#167).</p>
          <p>Wrześniowe i październikowe sesje zdominowały kolejne pobicia: obdukcja <strong>Jakuba Latosiewicza</strong> pobitego przez <strong>Stanisława Kidacza</strong> (#168), wizja szkody w owsie <strong>Bartłomieja Zdyba</strong> (<code>20 snopów</code> przypisanych braciom Grzymkom, #168), skarga <strong>Krzysztofa Grzymka</strong> i jego podparobczego <strong>Łukasza Pełki</strong> pobitego kijem tarnowym przez <strong>Szymona Marszałka</strong> (#168–#169), wzajemne skargi <strong>Jana Tysiora</strong> z <strong>Janem Jazdzykiem</strong> (#169), proces <strong>Pawłowej Kudrelowej</strong> z <strong>Wojciechem Kozą</strong> (#169–#170, #172–#173), napomnienie obyczajowe <strong>Maryny Sobity</strong> (#170), powtórna manifestacja <strong>Icka Oszyjowicza</strong> o <code>700 zł</code> przeciw <strong>Leybusiowi Ayzykowiczowi</strong> (#170–#171) oraz starcie <strong>Jana Morela</strong> i <strong>Franciszka Potokowicza</strong> z <strong>Wojciechem Michotem</strong> i <strong>Krzysztofem Grzymkiem</strong> (#171–#172).</p>
        </article>
        <article id="rozdzial-28" class="chapter-card">
          <h3>Rozdział XXVIII. Walka o bractwo żydowskiego cechu krawieckiego i winiarnia na trakcie lubelskim (październik 1740, #173–#175)</h3>
          <p>Ostatnie karty partii (<code>pag. 84v–85v</code>, #173–#175) zawierają dwa wyjątkowej wagi dokumenty dotyczące społeczności żydowskiej Kraśnika. Na <code>pag. 84v–85</code> (#173–#174) <strong>Szauł Wigdorowicz</strong> manifestował się przeciw <strong>Szapsy Lewkowiczowi</strong> w sprawie kupionej połowy opustoszałej winiarni przy trakcie lubelskim (<code>60 zł</code>) i niedopuszczenia do intromisji urzędowej ani naprawy studni.</p>
          <p>Bezprecedensowym świadectwem życia religijno-zawodowego jest manifestacja z 14 października 1740 r. (#174–#175) całego <strong>Żydowskiego Cechu Krawieckiego</strong> i bractwa przeciw <strong>Motusiowi Abramowiczowi</strong>, <strong>Szłomowi Berkowiczowi</strong> i <strong>Ayzykowi Lewkowiczowi</strong> o rozburzenie własnego ołtarza brackiego (zatwierdzonego od kilkudziesięciu lat przez rabinów i starszych synagogi kraśnickiej) oraz pobicie krawca <strong>Marka Abramowicza</strong> podczas nabożeństwa w bożnicy. Partię zamykają dekret w sprawie <strong>Jana Ragandy</strong> z wdową <strong>Marcinową Jasiewiczową</strong> o prosięta (<code>5 zł 10 gr</code>) i początek sprawy <strong>Krzysztofa Czołeja</strong> z <strong>Stanisławem Woycikiem</strong> (#175).</p>
        </article>'''

analytics_p7 = '''
        <div class="card">
            <div class="card-header"><span>Karta 25 • Skany #151–#157 (1740, wzm. 1727, 1738)</span><span class="tag">Testament Grzymkowej / Urzędów</span></div>
            <p><strong>Zakres:</strong> <code>pag. 73v–76v</code>. Podział trzech ćwierci roli w testamencie <strong>Katarzyny Grzymkowej</strong> (<code>100 zł</code>), apelacja M. Zdyba do Trybunału Ordynacji Zamoyskiej, spory gorzelnicze oraz zeznanie o długu <strong>Piotra Korucha z Urzędowa</strong>.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 26 • Skany #158–#166 (1740)</span><span class="tag">Bity szóstak / Cech szewski</span></div>
            <p><strong>Zakres:</strong> <code>pag. 77–81</code>. Procesy w cechu szewskim: <strong>W. Potokowicz vs M. Fruga</strong> oraz krwawa bójka <strong>G. Pilaszkiewicza ze S. Kidaczem</strong> o bity szóstak (apelacja do Trybunału Zamoyskiego), a także nadanie placu <code>12 x 12 łokci</code> H. Saulowiczowi.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 27 • Skany #167–#172 (1740)</span><span class="tag">Kontusz / Łukasz Pełka / 700 zł</span></div>
            <p><strong>Zakres:</strong> <code>pag. 81v–84</code>. Taksa kontusza makowego <strong>W. Fabrowicza</strong> (<code>12 zł</code>), pobicie podparobczego <strong>Łukasza Pełki</strong> przez S. Marszałka, powtórna manifestacja I. Oszyjowicza o <code>700 zł</code> oraz starcie J. Morela i F. Potokowicza z W. Michotem.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 28 • Skany #173–#175 (1740)</span><span class="tag">Cech krawiecki żydowski / Winiarnia</span></div>
            <p><strong>Zakres:</strong> <code>pag. 84v–85v</code>. Spór <strong>Szauła Wigdorowicza</strong> z Sz. Lewkowiczem o winiarnię przy trakcie lubelskim (<code>60 zł</code>) oraz manifestacja <strong>Żydowskiego Cechu Krawieckiego</strong> przeciw M. Abramowiczowi o rozburzenie ołtarza brackiego w bożnicy.</p>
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
        "Kompendium Źródłowe Miasta Kraśnika (1738–1745) • Sygn. 35/40/0/1/31"
    )
    .replace(
        "Archiwum Państwowe w Lublinie • Zespół 35/40/0/1/28z (Akta miasta Kraśnika)",
        "Archiwum Państwowe w Lublinie • Zespół 35/40/0/1/31 (Akta miasta Kraśnika)"
    )
    .replace(
        "Liber electionum miasta Kraśnika (1708–1768) • Partie 1–10 (100% woluminu • skany 1–237 z 237) • Sygn. 35/40/0/1/28",
        "Księga dekretów urzędu wójtowskiego i ławniczego (1738–1745) • Partie 1–7 (skany 1–175 z 497) • Sygn. 35/40/0/1/31"
    )
    .replace(
        "Rozdziały I–XL (Kompletna Monografia)",
        "Rozdziały I–XXVIII (Partie 1–7)"
    )
    .replace(
        "<span>👥</span> Baza Genealogiczna &amp; Słownik Nazwisk",
        "<span>👥</span> Baza Genealogiczna & Słownik Nazwisk"
    )
    .replace(
        "Wersja kompletna (248 / 248 skanów, Partie 1–10)",
        "Partie 1–7 (175 / 497 skanów)"
    )
    .replace(
        "Archiwum Państwowe w Lublinie • Sygn. 35/40/0/1/28z • Akta miasta Kraśnika (1742–1743)",
        "Archiwum Państwowe w Lublinie • Sygn. 35/40/0/1/31 • Akta miasta Kraśnika (1738–1745)"
    )
    .replace(
        "Partie 1–10: 237 / 237 skanów (100% woluminu: metryki, oprawa, fol. 1r–119v) • AP Lublin • AP Lublin",
        "Partie 1–7: 175 / 497 skanów (metryki, okładka, pag. 1–85v) • AP Lublin"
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

print(f"Wygenerowano krasnik_j31_kompendium_calosc.html (Partie 1-7: {len(main_data)} skanów, {len(gen_data)} profili, {total_mentions} wzmianek).")
