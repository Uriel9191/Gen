#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 14 Jednostki 31 (skany #1-#350 z 497) — Generator krasnik_j31_kompendium_calosc.html
Generuje pełne kompendium J31 dla Partii 1-14 (350 skanów, 978 profili genealogicznych, 0 duplikatów).
"""
import json

with open('/home/ubuntu/workspace/Gen/main_data_j31_part14.json', encoding='utf-8') as f:
    main_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/gen_data_j31_part14.json', encoding='utf-8') as f:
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
with open('/home/ubuntu/workspace/Gen/generate_j31_html_part9_authentic.py', encoding='utf-8') as f:
    j31_p9 = f.read()
with open('/home/ubuntu/workspace/Gen/generate_j31_html_part10_authentic.py', encoding='utf-8') as f:
    j31_p10 = f.read()
with open('/home/ubuntu/workspace/Gen/generate_j31_html_part11_authentic.py', encoding='utf-8') as f:
    j31_p11 = f.read()
with open('/home/ubuntu/workspace/Gen/generate_j31_html_part12_authentic.py', encoding='utf-8') as f:
    j31_p12 = f.read()
with open('/home/ubuntu/workspace/Gen/generate_j31_html_part13_authentic.py', encoding='utf-8') as f:
    j31_p13 = f.read()

def extract_var(src, var_name):
    marker = f"{var_name} = '''"
    s = src.index(marker) + len(marker)
    e = src.index("'''", s)
    return src[s:e]

ns = {}
exec(
    j28_src[:j28_src.index("monograph_html = '''")]
    .replace("main_data_j28_part10.json", "main_data_j31_part14.json")
    .replace("gen_data_j28_part10.json", "gen_data_j31_part14.json"),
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
mono_p9 = extract_var(j31_p9, 'monograph_p9')
mono_p10 = extract_var(j31_p10, 'monograph_p10')
mono_p11 = extract_var(j31_p11, 'monograph_p11')
mono_p12 = extract_var(j31_p12, 'monograph_p12')
mono_p13 = extract_var(j31_p13, 'monograph_p13')

anal_p1 = extract_var(j31_p1, 'analytics_html')
anal_p2 = extract_var(j31_p2, 'analytics_p2')
anal_p3 = extract_var(j31_p3, 'analytics_p3')
anal_p4 = extract_var(j31_p4, 'analytics_p4')
anal_p5 = extract_var(j31_p5, 'analytics_p5')
anal_p6 = extract_var(j31_p6, 'analytics_p6')
anal_p7 = extract_var(j31_p7, 'analytics_p7')
anal_p8 = extract_var(j31_p8, 'analytics_p8')
anal_p9 = extract_var(j31_p9, 'analytics_p9')
anal_p10 = extract_var(j31_p10, 'analytics_p10')
anal_p11 = extract_var(j31_p11, 'analytics_p11')
anal_p12 = extract_var(j31_p12, 'analytics_p12')
anal_p13 = extract_var(j31_p13, 'analytics_p13')

monograph_p14 = '''
        <article id="rozdzial-53" class="chapter-card">
          <h3>Rozdział LIII. Finał sporu Pilaszkiewicza, długi rzeźnicze i konflikt w cechu szewskim (październik–listopad 1742, #326–#333)</h3>
          <p>Na <code>pag. 158v–160</code> (#326–#329) zapadł wyrok w procesie organisty <strong>Dominika Frankiewicza</strong> przeciw <strong>Grzegorzowi Pilaszkiewiczowi</strong> o spasienie tatarki i odbicie koni ze szpitala (odszkodowanie, pół kamienia wosku do zakrystii i deprekacja ks. Proboszczowi, #326). Równocześnie <strong>Marcin Morel</strong> zeznał o nocnym pobiciu <strong>Kazimierza Barankowicza</strong> przez Pilaszkiewicza (#326–#327), a rzeźnik <strong>Mosiek</strong> uzyskał wyroki na <strong>Piotra Potokowicza</strong> (<code>12 zł 15 gr</code>) i <strong>Michała Pefsoniaka</strong> (<code>32 zł 5 gr</code>, #327–#328). W sprawach rolnych <strong>JM Pan Zawadzki</strong> wygrał proces przeciw <strong>Wojciechowi Wilczyńskiemu</strong> i <strong>Grzegorzowi Pilaszkiewiczowi</strong> o spalenie jabłoni w sadzie (#329).</p>
          <p>Listopadowe karty <code>pag. 160–162v</code> (#329–#334) zdominował ostry kryzys w <strong>cechu szewskim</strong>: młodsi bracia <strong>Antoni Dudkowski</strong> i <strong>Jędrzej Potokowicz</strong> oskarżyli starszego cechmistrza <strong>Stanisława Kidacza</strong> o pobicie na sesji (zeznania <strong>Macieja Pryczka</strong>, <strong>Jana Morela</strong>, <strong>Wojciecha Michotka</strong> i <strong>Michała Pefsoniaka</strong>, #330–#331). Sąd skazał Kidacza na <code>2 funty wosku</code>, grzywny i deprekację oraz przeprowadził szczegółową kalkulację kasy cechowej (<code>65 zł 29 gr</code> percepty, <code>49 zł</code> ekspensy, <code>16 zł 29 gr</code> reszty do zwrotu i nakaz prowadzenia rejestrów, #332–#334).</p>
        </article>
        <article id="rozdzial-54" class="chapter-card">
          <h3>Rozdział LIV. Wielki rejestr kradzieży Pawła Kudrela i zakończenie roku 1742 (grudzień 1742, #334–#337)</h3>
          <p>Na <code>pag. 162v–164</code> (#334–#337) sąd odesłał spór o mielenie słodu w Popkowicach do rozsądku pańskiego (#334) i rozstrzygnął sprawę <strong>Lewkowej wdowy</strong> przeciw <strong>Wojciechowi Zakowskiemu</strong> o <code>25 zł 18 gr</code> z prowizją (#334–#335, #337).</p>
          <p>Szczególną wartość źródłową ma spisany w dzień św. Łucji (<code>13 grudnia 1742 r.</code>) siedmiopunktowy rejestr pretensji przedmieszczan kraśnickich do obwinionego złodzieja <strong>Pawła Kudrela</strong> oraz jego żony i córki (#335–#337). Zeznali kolejno: ławnik <strong>Józef Jazdzyk</strong> (o kradzieżach zboża, słoniny, masła, pszczół i <code>46 głów kapusty</code> sprzedanych Żydom), <strong>Stanisław Wójcik</strong> (żelazo płużne p. Świechowskiego), <strong>Paweł Biegaj</strong>, <strong>Mikołaj Biegaj</strong> (pszczoły i zboże dla brata <strong>Bartłomieja Troyczaka</strong>), <strong>Wojciech Koza</strong>, <strong>Marcin Koza</strong> oraz <strong>Stanisław Piotrowczyk</strong> (<code>3 sukmany</code>, sukmana okszowska za <code>12 zł</code>, płótno, pasy, sznurówki).</p>
        </article>
        <article id="rozdzial-55" class="chapter-card">
          <h3>Rozdział LV. Novus Annus 1743: proces o spadek po Sebastianie Rabaku, inkwizycja janowska i komornik żydowski (styczeń–luty 1743, #338–#344)</h3>
          <p>Pod hasłem <strong>NOVUS ANNUS 1743</strong> (<code>pag. 164v–166</code>, #338–#341) spisano zeznanie chorej <strong>Łukaszowej Wójcikowej</strong> (1 voto po <strong>Sebastianie Rabaku</strong>) wysłuchane w domu przez deputowanych ławników w sporze z <strong>Maciejem i Zofią Kofijkowiczami [Zofijkowiczami?]</strong> o <code>40 zł</code> sprzed 36 lat, zakończone ugodą za <code>1,5 korca</code> żyta i <code>1,5 korca</code> jęczmienia (#338–#341). Zapisano też manifestację <strong>Jakuba Cerulika</strong> przeciw <strong>Wojciechowi Zakowskiemu</strong> (#340) oraz długi <strong>Adama Pefsoniaka</strong> wobec <strong>Szachnowej Bakałarki</strong> (<code>50 zł</code>, #341) i <strong>Berka Markowicza</strong> (#343).</p>
          <p>Kolejne karty (<code>pag. 166v–167v</code>, #342–#344) zawierają inkwizycję na instancję mieszczanina janowskiego <strong>Antoniego Czerneckiego</strong> po bójce w domu Starego Eliasza pod murem (#342), spory braci <strong>Antoniego i Macieja Latoszowiczów</strong> o świnie kupione od Macieja Wilczyńskiego (#343) oraz interwencję <strong>Icka Mendlowicza</strong> w sprawie zakazu przyjmowania komornika do ciasnej izdebki na poddaszu u <strong>Leybusia Maierowicza</strong> (#344).</p>
        </article>
        <article id="rozdzial-56" class="chapter-card">
          <h3>Rozdział LVI. Dział po Sebastianie Sowie, tumult w cechu szewskim i skarga o pochówek pod Figurą (marzec–kwiecień 1743, #345–#350)</h3>
          <p>Na <code>pag. 168–169v</code> (#345–#348) dokonano pełnego działu gruntów i budynków po zmarłym <strong>Sebastianie Sowie</strong> między sukcesorów <strong>Stanisława Kilianka</strong>, <strong>Marcina Zdyba</strong>, <strong>Jana Jayczyka</strong> i <strong>Macieja Czeleja</strong> (ćwierć Kaganowska, pola Sowińskie i Szczygłowskie, dopłata <code>8 zł</code> i sprzedaż klaczy na obiad ubogich za <code>15 zł 29 gr</code>, #345–#346). Rozpatrywano też nowy konflikt w cechu szewskim (<strong>Michał Pefsoniak</strong> i <strong>Antoni Szulciński</strong> vs cechmistrzowie <strong>Wojciech Potokowicz</strong> i <strong>Stanisław Kidacz</strong>, #346–#348) oraz wyroki długowe <strong>Mordki Józefowicza</strong> (#347) i wdowy <strong>Łaskowej</strong> (#348).</p>
          <p>Ostatnie karty partii (<code>pag. 170–170v</code>, #349–#350) obejmują manifestację <strong>Chai Herszkowej</strong> i <strong>Dawidowej</strong> przeciw <strong>Rochli Szymonowej</strong>, taksę fantów <strong>Wojciecha Zakowskiego</strong> przez wójta <strong>Szymona Szankiewicza</strong> i krawców Żydów (#349), kwitację <strong>Andrzeja Boguty</strong> z <code>40 zł</code> na niwce <em>Lelakiej</em> (#349–#350) oraz głośną skargę <strong>Konwentu Kraśnickiego</strong> przeciw <strong>Pawłowi i Jadwidze Bieńkom</strong> o pochowanie zmarłej na Budzyniu u ojczyma <strong>Jędrzeja Korsaka</strong> siostry <strong>Zofii Paluchowej</strong> pod Figurą bez zgody kościelnej i dworskiej (<code>9 zł</code> na msze, leżenie krzyżem przez dwie niedziele i przeprosiny ks. Proboszcza, #350).</p>
        </article>'''

analytics_p14 = '''
        <div class="card">
            <div class="card-header"><span>Karta 53 • Skany #326–#333 (X–XI 1742)</span><span class="tag">Cech szewski / Rachunki cechowe</span></div>
            <p><strong>Zakres:</strong> <code>pag. 158v–162</code>. Finał procesu organisty D. Frankiewicza z G. Pilaszkiewiczem, wyroki długowe rzeźnika Mośka, spalenie jabłoni JM Pana Zawadzkiego oraz sąd nad starszym cechmistrzem szewskim S. Kidaczem z kalkulacją kasy cechowej (<code>65 zł 29 gr</code>).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 54 • Skany #334–#337 (XII 1742)</span><span class="tag">Rejestr kradzieży Pawła Kudrela</span></div>
            <p><strong>Zakres:</strong> <code>pag. 162v–164</code>. Sprawa słodu popkowickiego, proces Lewkowej wdowy z W. Zakowskim (<code>25 zł 18 gr</code>) oraz 7-punktowy spis kradzieży przedmieszczan kraśnickich przeciw Pawłowi Kudrelowi, jego żonie i córce.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 55 • Skany #338–#344 (I–II 1743)</span><span class="tag">Novus Annus 1743 / Inkwizycja janowska</span></div>
            <p><strong>Zakres:</strong> <code>pag. 164v–167v</code>. Otwarcie roku 1743, zeznanie chorej Łukaszowej Wójcikowej i ugoda Kofijkowiczów, inkwizycja A. Czerneckiego z Janowa oraz interwencja I. Mendlowicza w sprawie ciasnej izdebki komornika.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 56 • Skany #345–#350 (III–IV 1743)</span><span class="tag">Dział po Sowie / Pochówek pod Figurą</span></div>
            <p><strong>Zakres:</strong> <code>pag. 168–170v</code>. Dział spadkowy po Sebastianie Sowie, tumult szewski (Potokowicz i Kidacz vs Pefsoniak i Szulciński), taksa fantów przez krawców Żydów oraz skarga Konwentu o pochowanie Zofii Paluchowej pod Figurą na Budzyniu.</p>
        </div>'''

monograph_html = mono_p1 + mono_p2 + mono_p3 + mono_p4 + mono_p5 + mono_p6 + mono_p7 + mono_p8 + mono_p9 + mono_p10 + mono_p11 + mono_p12 + mono_p13 + monograph_p14
analytics_html = anal_p1 + anal_p2 + anal_p3 + anal_p4 + anal_p5 + anal_p6 + anal_p7 + anal_p8 + anal_p9 + anal_p10 + anal_p11 + anal_p12 + anal_p13 + analytics_p14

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
        "Księga dekretów urzędu wójtowskiego i ławniczego (1738–1745) • Partie 1–14 (skany 1–350 z 497) • Sygn. 35/40/0/1/31"
    )
    .replace(
        "Rozdziały I–XL (Kompletna Monografia)",
        "Rozdziały I–LVI (Partie 1–14)"
    )
    .replace(
        "<span>👥</span> Baza Genealogiczna &amp; Słownik Nazwisk",
        "<span>👥</span> Baza Genealogiczna & Słownik Nazwisk"
    )
    .replace(
        "Wersja kompletna (248 / 248 skanów, Partie 1–10)",
        "Partie 1–14 (350 / 497 skanów)"
    )
    .replace(
        "Archiwum Państwowe w Lublinie • Sygn. 35/40/0/1/28z • Akta miasta Kraśnika (1742–1743)",
        "Archiwum Państwowe w Lublinie • Sygn. 35/40/0/1/31 • Akta miasta Kraśnika (1738–1745)"
    )
    .replace(
        "Partie 1–10: 237 / 237 skanów (100% woluminu: metryki, oprawa, fol. 1r–119v) • AP Lublin • AP Lublin",
        "Partie 1–14: 350 / 497 skanów (metryki, okładka, pag. 1–170v) • AP Lublin"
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

print(f"Wygenerowano krasnik_j31_kompendium_calosc.html (Partie 1-14: {len(main_data)} skanów, {len(gen_data)} profili, {total_mentions} wzmianek).")
