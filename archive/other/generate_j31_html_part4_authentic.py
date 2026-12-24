#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 4 Jednostki 31 (skany #1-#100 z 497) — Generator krasnik_j31_kompendium_calosc.html
Generuje pełne kompendium J31 dla Partii 1-4 (100 skanów, 265 profili genealogicznych, 0 duplikatów).
"""
import json

with open('/home/ubuntu/workspace/Gen/main_data_j31_part4.json', encoding='utf-8') as f:
    main_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/gen_data_j31_part4.json', encoding='utf-8') as f:
    gen_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/generate_j28_html_part10_authentic.py', encoding='utf-8') as f:
    j28_src = f.read()

with open('/home/ubuntu/workspace/Gen/generate_j31_html_part1_authentic.py', encoding='utf-8') as f:
    j31_p1 = f.read()
with open('/home/ubuntu/workspace/Gen/generate_j31_html_part2_authentic.py', encoding='utf-8') as f:
    j31_p2 = f.read()
with open('/home/ubuntu/workspace/Gen/generate_j31_html_part3_authentic.py', encoding='utf-8') as f:
    j31_p3 = f.read()

def extract_var(src, var_name):
    marker = f"{var_name} = '''"
    s = src.index(marker) + len(marker)
    e = src.index("'''", s)
    return src[s:e]

ns = {}
exec(
    j28_src[:j28_src.index("monograph_html = '''")]
    .replace("main_data_j28_part10.json", "main_data_j31_part4.json")
    .replace("gen_data_j28_part10.json", "gen_data_j31_part4.json"),
    ns
)
head_part = ns['head_part'].replace(
    "Jednostka 28 – Liber Electionum Miasta Kraśnika (1708–1768)",
    "Jednostka 31 – Księga dekretów urzędu wójtowskiego i ławniczego Miasta Kraśnika (1738–1745)"
)

mono_p1 = extract_var(j31_p1, 'monograph_html')
mono_p2 = extract_var(j31_p2, 'monograph_p2')
mono_p3 = extract_var(j31_p3, 'monograph_p3')

anal_p1 = extract_var(j31_p1, 'analytics_html')
anal_p2 = extract_var(j31_p2, 'analytics_p2')
anal_p3 = extract_var(j31_p3, 'analytics_p3')

monograph_p4 = '''
        <article id="rozdzial-13" class="chapter-card">
          <h3>Rozdział XIII. Spory sąsiedzkie, ratalne długi i echa pożaru miasta (luty–marzec 1739, #76–#83)</h3>
          <p>Na <code>pag. 36–39v</code> (#76–#83) dokończono spór <strong>Antoniego Latosiewicza</strong> z <strong>Marcinową Ćwiekową</strong> o obrus kupiony za <code>1 zł 15 gr</code> i dwa garnczki gorzałki (#76) oraz rozstrzygnięto sprawę pobicia córek <strong>Bartłomieja Zdyba</strong> i <strong>Jakuba Troyczaka</strong> przez <strong>Krzysztofa Grzymka</strong> i jego siostrę <strong>Wojciechową Kaweyską</strong> (<code>2 grzywny</code> dla Zdyba, <code>1 grzywna</code> dla Troyczaka, <code>2 grzywny</code> sądowi i dzień więzienia, #76–#79).</p>
          <p>Liczne wpisy dotyczą kredytów ratalnych i przedwiosennej drożyzny: <strong>Nawtol Leyzorowicz</strong> dochodził <code>80 zł</code> od <strong>Jana Kępy</strong> i <code>16 zł</code> od wdowy <strong>Kazimierzowej Bartoszkowej</strong> (#78), <strong>Szacha Moskowicz</strong> rozliczał się z <strong>Mikołajem Grzymkiem</strong> (#79–#80), a towarzysz chorągwi J.K.M. <strong>Tomaszewicz</strong> oskarżył <strong>Stanisława Kilianka</strong> o zaginięcie <code>5 tynfów</code> i szóstaków podczas noclegu (#80–#81). W sprawie <strong>Antoniego Winiarza</strong> z <strong>Mikołajem Grzymkiem</strong> o kożuch zagrabiony na składkę przed spaleniem miasta i spalony wraz z klasztorem (#82–#83) oraz w taksie <em>Targu Śródopostnego</em> (#83: pszenica ozimia po <code>9 zł 10 gr</code>, żyto po <code>5 zł</code>) widać trudną sytuację gospodarczą Kraśnika.</p>
        </article>
        <article id="rozdzial-14" class="chapter-card">
          <h3>Rozdział XIV. Okaliczenie Jana Boguty, kwitacja bełżycka i taksy przedświąteczne (marzec–maj 1739, #84–#90)</h3>
          <p>Karty <code>pag. 40–43</code> (#84–#90) przynoszą wyrok w sprawie <strong>Józefa Jazdzika</strong> przeciw <strong>Janowi Koziołkowi</strong> o okaliczenie w głowę jeszcze z <code>1733 r.</code> (<code>8 zł</code> nawiązki i <code>1 grzywna</code> sądowi, #84), protestację młynarza podmiejskiego <strong>Tomasza Szymańskiego</strong> przeciw <strong>Mikołajowi Grzymkowi</strong> (#84–#85) oraz międzygminną kwitację mieszczanina z Bełżyc <strong>Jerzego Jareckiego</strong> dla szwagra <strong>Józefa Radomskiego</strong> (#85).</p>
          <p>Centralnym wątkiem jest ciężkie pobicie kłonicą w skroń <strong>Jana Boguty</strong> przez <strong>Wojciecha Zakowskiego</strong> (obdukcja urzędowa, zeznanie pocztowego <strong>Michała Truszelońskiego</strong>, wizja chorego i zasądzenie <code>8 zł</code> na leczenie, #86–#88), a także spory gruntowe: <strong>Wojciechowej Kurdyszowej</strong> z <strong>Józefem Jazdzikiem</strong> o zaorane tatarczysko (#87) oraz <strong>Marcina Wardęgi</strong> z <strong>Maciejem Wilczkiem</strong> o dwa stajka na niwce kłopotowskiej i wykopane drzewka owocowe (#88–#89). Na <code>pag. 43</code> (#90) burmistrz <strong>Adam Sołoniak</strong> dokonał obdukcji pobitego brata <strong>Michała Sołoniaka</strong> (pchniętego widłami w bok i oszpeconego gnojem przez młodszego brata).</p>
        </article>
        <article id="rozdzial-15" class="chapter-card">
          <h3>Rozdział XV. Jurysdykcja dworu stróskiego i dział majątku Szadziłów na Podlesiu (maj–lipiec 1739, #91–#95)</h3>
          <p>Na <code>pag. 43v–45v</code> (#91–#95) zanotowano spór <strong>Oszyi Moskowicza</strong> z <strong>Janem Ćwiekiem</strong> o przędzę kowaną (zaaresztowany do przybycia komisarza, #91), czerwcową taksę zbożową przed św. Janem Chrzcicielem (#92: pszenica ozimia <code>10 zł</code>, jara <code>9 zł</code>) oraz pobicia między <strong>Maciejem Kidaczem</strong> a <strong>Józefem Kozą</strong> (#92). W sprawie <strong>Macieja Latoszewicza</strong> przeciw <strong>Jakubowi Baroszewiczowi</strong> ze wsi Pasieki o padłą klacz sąd nakazał podział szkody po połowie (<code>16 zł 15 gr</code> na jarmarku w Wyżnicy, #93).</p>
          <p>Ważny precedens kompetencyjny stanowi sprawa <strong>Wojciecha Troyczaka</strong> przeciw wdowie <strong>Wojciechowej Sitarskiej</strong> o kradzież pieniędzy w arendzie <strong>Gierszona Eliaszowicza</strong> w Stróży: sąd miejski odmówił przyjęcia przysięgi i odesłał sprawę do jurysdykcji dworu stróskiego, gdyż <em>„Żydzi do naszego Sądu Jurysdykcyi nie należą”</em> (#93–#94). Na <code>pag. 45–45v</code> (#94–#95) spisano wizję i rodzinną donację chałupki i ogródka na Przedmieściu Podlesiu po <strong>Wawrzyńcu i Ewie Szadziłach</strong> (taksa <code>40 zł</code>): syn <strong>Maciej</strong> oraz zamężne córki <strong>Maryanna Kidaczowa</strong> i <strong>Zofia Bałassina</strong> ustąpili swoje działy siostrze <strong>Annie Kozinie</strong> i jej mężowi <strong>Józefowi Kozie</strong> z obowiązkiem opieki nad panną <strong>Jadwigą</strong> i spłaty <code>18 zł</code> długu pogrzebowego <strong>Maciejowi Kidaczowi</strong>.</p>
        </article>
        <article id="rozdzial-16" class="chapter-card">
          <h3>Rozdział XVI. Konflikty z burmistrzami, zajście w karczmie Lewka i konfiskata chleba (lipiec–sierpień 1739, #95–#100)</h3>
          <p>Ostatnie karty partii (<code>pag. 45v–48</code>, #95–#100) ukazują ostre napięcia między urzędnikami a mieszczanami i karczmarzami. Burmistrz <strong>Benedykt Strzałkowski</strong> starł się z <strong>Kazimierzem Barankowiczem</strong> (uderzenie laską w piersi oraz wzajemna reprotestacja o znieważenie burmistrzostwa i żony na rynku, #95–#96), a deputat Trybunału Zamojskiego <strong>Szymon Marszałek</strong> spoliczkował <strong>Michała Sołoniaka</strong> i mieszczanina zaklikowskiego <strong>Macieja Nadrożowicza</strong> po tym, jak żona Marszałka wylała gościowi gorzałkę (#100).</p>
          <p>Obszerny ciąg wzajemnych skarg i inkwizycji dotyczy nocnej awantury <strong>Piotra Potokowicza</strong> w domu <strong>Lewka (Leybusia) Eliaszowicza</strong> o czwarty kufel piwa, zablokowaną piwnicę, rozbite szkło i wywleczenie za czuprynę przy pomocy krewnych <strong>Labawińskich</strong> (#96–#98). Partię zamykają protestacje młynarki grzebiennej <strong>Jakubowej Biedckiej</strong> przeciw <strong>Pawłowi Wiatkowi</strong> oraz wdowy <strong>Szymonowej Truskawiny</strong> (z córką <strong>Pawłową Swiecliną</strong> i <strong>Franciszkiem Potokowiczem</strong>) przeciw rezydentowi <strong>Franciszkowi Rosidle</strong> o konfiskatę chleba na rynku w dzień św. Wawrzyńca przy asyście żołnierza skarbowego i strażników miejskich (#99–#100).</p>
        </article>'''

analytics_p4 = '''
        <div class="card">
            <div class="card-header"><span>Karta 13 • Skany #76–#83 (1739)</span><span class="tag">Długi / Kożuch / Taksa Śródopostna</span></div>
            <p><strong>Zakres:</strong> <code>pag. 36–39v</code>. Sprawy o obrus M. Ćwiekowej i pobicie córek Zdyba oraz Troyczaka, ratalne długi J. Kępy (<code>80 zł</code>) i M. Grzymka, zaginięcie pieniędzy towarzysza J.K.M., kożuch zagrabiony przed spaleniem miasta oraz <em>Targ Śródopostny</em> (pszenica <code>9 zł 10 gr</code>).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 14 • Skany #84–#90 (1739, wzm. 1733, 1738)</span><span class="tag">Jan Boguta / Kłopotów / Bełżyce</span></div>
            <p><strong>Zakres:</strong> <code>pag. 40–43</code>. Wyrok w sprawie okaliczenia J. Jazdzika z <code>1733 r.</code>, kwitacja <strong>Jerzego Jareckiego z Bełżyc</strong>, ciężkie pobicie kłonicą <strong>Jana Boguty</strong> przez W. Zakowskiego (<code>8 zł</code> na leczenie), spory rolne na niwce kłopotowskiej oraz obdukcja M. Sołoniaka.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 15 • Skany #91–#95 (1739)</span><span class="tag">Dwór Stróża / Donacja Szadziłów</span></div>
            <p><strong>Zakres:</strong> <code>pag. 43v–45v</code>. Czerwcowa taksa zbożowa (pszenica <code>10 zł</code>), sprawa o padłą klacz w Pasiece (<code>16 zł 15 gr</code> w Wyżnicy), odesłanie sporu z arendy stróskiej do <strong>jurysdykcji dworskiej</strong> oraz donacja chałupki i ogródka po Szadziłach na Podlesiu (<code>40 zł</code>).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 16 • Skany #96–#100 (1739)</span><span class="tag">Burmistrzowie / Karczma Lewka / Chleb</span></div>
            <p><strong>Zakres:</strong> <code>pag. 46–48</code>. Konflikt burmistrza <strong>B. Strzałkowskiego</strong> z K. Barankowiczem, nocna bójka P. Potokowicza z <strong>Lewkiem Eliaszowiczem</strong> i Labawińskimi, konfiskata chleba przez F. Rosidłę oraz pobicie <strong>Macieja Nadrożowicza z Zaklikowa</strong> przez S. Marszałka.</p>
        </div>'''

monograph_html = mono_p1 + mono_p2 + mono_p3 + monograph_p4
analytics_html = anal_p1 + anal_p2 + anal_p3 + analytics_p4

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
        "Księga dekretów urzędu wójtowskiego i ławniczego (1738–1745) • Partie 1–4 (skany 1–100 z 497) • Sygn. 35/40/0/1/31"
    )
    .replace(
        "Rozdziały I–XL (Kompletna Monografia)",
        "Rozdziały I–XVI (Partie 1–4)"
    )
    .replace(
        "<span>👥</span> Baza Genealogiczna &amp; Słownik Nazwisk",
        "<span>👥</span> Baza Genealogiczna & Słownik Nazwisk"
    )
    .replace(
        "Wersja kompletna (248 / 248 skanów, Partie 1–10)",
        "Partie 1–4 (100 / 497 skanów)"
    )
    .replace(
        "Archiwum Państwowe w Lublinie • Sygn. 35/40/0/1/28z • Akta miasta Kraśnika (1742–1743)",
        "Archiwum Państwowe w Lublinie • Sygn. 35/40/0/1/31 • Akta miasta Kraśnika (1738–1745)"
    )
    .replace(
        "Partie 1–10: 237 / 237 skanów (100% woluminu: metryki, oprawa, fol. 1r–119v) • AP Lublin • AP Lublin",
        "Partie 1–4: 100 / 497 skanów (metryki, okładka, pag. 1–48) • AP Lublin"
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

print(f"Wygenerowano krasnik_j31_kompendium_calosc.html (Partie 1-4: {len(main_data)} skanów, {len(gen_data)} profili, {total_mentions} wzmianek).")
