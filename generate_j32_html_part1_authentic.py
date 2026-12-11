#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 1 Jednostki 32 (skany #1-#25 z 306) — Generator krasnik_j32_kompendium_calosc.html
Generuje pełne kompendium J32 dla Partii 1 (25 skanów, 110 profili genealogicznych, 0 duplikatów).
"""
import json

with open('/home/ubuntu/workspace/Gen/main_data_j32_part1.json', encoding='utf-8') as f:
    main_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/gen_data_j32_part1.json', encoding='utf-8') as f:
    gen_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/generate_j28_html_part10_authentic.py', encoding='utf-8') as f:
    j28_src = f.read()

ns = {}
exec(
    j28_src[:j28_src.index("monograph_html = '''")]
    .replace("main_data_j28_part10.json", "main_data_j32_part1.json")
    .replace("gen_data_j28_part10.json", "gen_data_j32_part1.json"),
    ns
)
head_part = ns['head_part'].replace(
    "Jednostka 28 – Liber Electionum Miasta Kraśnika (1708–1768)",
    "Jednostka 32 – Księga ogólna wójtowsko-ławnicza (czystopis) Miasta Kraśnika (1745–1749, 1755)"
)

monograph_html = '''
        <article id="rozdzial-1" class="chapter-card">
          <h3>Rozdział I. Kodykologia i otwarcie Księgi Nr 16 (1745–1749, 1755): metryki, okładka i pierwsze dekrety majowe (maj–czerwiec 1745, #1–#8)</h3>
          <p>Jednostka archiwalna <strong>35/40/0/1/32</strong> (<em>Miasto Kraśnik. Dekreta, Manifesta, Wizye, Intromissye, Cyrkularze Skarbowe. Od Roku 1745 do 1749, 1755. Nro 16</em>) otwiera się metryką mikrofilmu nr <code>110365</code> z <code>26 października 1959 r.</code> (#1–#3) oraz oryginalną okładką tomu nr <code>16</code> (#4).</p>
          <p>Pierwsze karty (<code>pag. 1–2v</code>, #5–#8) rozpoczynają się w maju <code>1745 r.</code> (z parafką weryfikacyjną <strong>Dolińskiego</strong> z <code>1827 r.</code>) od protestacji <strong>Macieja Frugi</strong> przeciw młodzianowi <strong>Wojciechowi Ćwikowi</strong> (#5), rozliczeń długów za skóry <strong>Mośka Rzeźnika</strong> i wykazu wierzycieli złodzieja <strong>Michała Sołoniaka</strong> (#5), sporu <strong>Jakuba Wojciechowskiego ślusarza</strong> z braćmi <strong>Maciejem i Antonim Latoszowiczami</strong> o zatrzymane pęta i bójkę w gospodzie (#6–#7), dekretu <strong>Mordki Abramowicza</strong> przeciw <strong>Wawrzyńcowi Sołoniakowi</strong> (<code>22 zł</code>, #7) oraz sporu <strong>Jana i Janowej Łagarów</strong> z <strong>Maciejem Łapką</strong> o pobicie luśnią i siekierą w polu (#8).</p>
        </article>
        <article id="rozdzial-2" class="chapter-card">
          <h3>Rozdział II. Procesy sąsiedzkie, rzeźnicy żydowscy i libertacja Józefa Troyczaka (czerwiec–lipiec 1745, #9–#15)</h3>
          <p>Na <code>pag. 3–5v</code> (#9–#15, z dubletem mikrofilmu <code>pag. 3</code> na #9–#10) rozstrzygnięto sprawę <strong>Dawida Maierowicza</strong> z <strong>Jędrzejem Potokowiczem</strong> o skóry i trzewiki (<code>34 zł 18 gr 1 szel.</code> w trzech ratach, #9–#10), zasądzono <code>10 zł</code> od <strong>Błażeja Nauminskiego</strong> za zabitego wieprza <strong>Grzegorza Pilaszkiewicza</strong> (#9–#10) oraz rozpatrzono bójkę <strong>Wojciecha Troyczaka</strong> z <strong>Jakubem Bieleckim</strong> i jego żoną <strong>Jadwigą</strong> o hak nad rzeką (#9–#11).</p>
          <p>W lipcu <code>1745 r.</code> arendarze <strong>Jankiel Moskowicz</strong> i <strong>Mordka Abramowicz</strong> skonfiskowali chleb <strong>Lewkowi Lewkowiczowi</strong> za rzekomy handel rynkowy (#12), <strong>Józef Leybowicz</strong> procesował się z <strong>Bartłomiejem Rzadkowskim</strong> o żelaza zostawione w drodze u chłopa (#12), <strong>Józef Troyczak</strong> otrzymał 6-niedzielną libertację budowlaną (#13), a <strong>Szafrana</strong> dochodziła na <strong>Augustynie Piotrowczyku</strong> i <strong>Kazimierzu Łysaku</strong> długu <strong>Marcina Kępy</strong> z <code>1729 r.</code> (<code>30 zł</code>, #13–#14). Odnotowano także spór <strong>Szymona Kilianka</strong> z pogorzelcem <strong>Maciejem Jaroszłowiczem</strong> o kwaterę pola (#15).</p>
        </article>
        <article id="rozdzial-3" class="chapter-card">
          <h3>Rozdział III. Wielka sukcesja Stasiców, protestacja żołnierza skarbowego i intromisje na Górach (lipiec–wrzesień 1745, #16–#20)</h3>
          <p>Karta <code>pag. 6</code> (#16) zawiera obszerny dekret sukcesyjny w sprawie <strong>Katarzyny Stasicowej wdowy</strong> przeciw <strong>Kazimierzowi Stolarskiemu</strong> po zmarłej <strong>Zofii ze Stasiców</strong> (25 lat małżeństwa, wyliczenie posagu, pogrzebu za <code>70 zł</code>, krów z Ludwinowa od <strong>Pana Sienkiewicza</strong> i podział ćwierci pod Dąbrową). Następnie żołnierz skarbowy <strong>Pan Sułowski</strong> zaskarżył burmistrza <strong>Franciszka Potokowicza</strong> o zelżenie (#17), a <strong>Stanisław Partyka</strong> i <strong>Augustyn Piotrowczyk</strong> skwitowali odbiór należności od <strong>Antoniego Szulcińskiego</strong> (<code>24 zł</code>) i <strong>Jędrzeja Przybylskiego</strong> z <strong>Józefem Laską</strong> (<code>16 zł</code>, #17–#18).</p>
          <p>Na <code>pag. 7–8</code> (#18–#20) <strong>Mordka Abramowicz</strong> zaskarżył <strong>Jakuba Herszkowicza</strong> o pobicie na Woli i wybicie dwóch zębów (apelacja do Komisarza Zamku Zamoyskiego, #18–#19), przeprowadzono taksę (<code>45 zł</code>) i intromisję <strong>Jana Szubartowskiego</strong> młynarza podmłyńskiego na ćwierć <em>Wolakowską</em> na Górach za <code>58 zł</code> (spłata długów <strong>Piotra Wolaka</strong> wobec <strong>Mośka Abramowicza</strong> i <strong>Piotra Rodzonka</strong>, #19–#20) oraz intromisję <strong>Wojciecha Potokowicza</strong> na niwkę za ogrodem wymieńskim za <code>60 zł</code> od <strong>Adama Pefsoniaka</strong> (#19).</p>
        </article>
        <article id="rozdzial-4" class="chapter-card">
          <h3>Rozdział IV. Dług z 1731 r. Frankiewiczów, winiarnia Marka Józefowicza i śledztwo z Popkowic (wrzesień–październik 1745, #21–#25)</h3>
          <p>Końcowe karty partii (<code>pag. 8v–10v</code>, #21–#25) przynoszą dekret w sprawie <strong>Lochmanowej wdowy</strong> przeciw <strong>Dominikowi Frankiewiczowi</strong> o dług <strong>Kaspra Frankiewicza</strong> z <code>1731 r.</code> (<code>25 zł</code> na ogrodzie pod przysięgą w bożnicy na rodał i <code>9 zł 11 gr</code> za pobicie przez <strong>Wojciecha Frankiewicza</strong>, #21–#22), procesy <strong>Stanisława Kilianka</strong> z <strong>Błażejową Pefsoniaczką</strong> o umowę nawozu po nieboszczyku <strong>Mikołaju Przepadzie</strong> (<code>20 zł</code>, #21, #23) oraz wizję szkody w rzepie (<code>14 zł</code>, #23).</p>
          <p>W październiku <code>1745 r.</code> winiarz <strong>Marko Józefowicz</strong> wywalczył usunięcie ławy <strong>Macieja Baryczka</strong> sprzed winiarni (#24), <strong>Maciej Latoszowicz</strong> uzyskał <code>4 zł</code> od <strong>Antoniego Troyczaka</strong> za słoninę ojca (#24), a gubernator wsi Popkowic <strong>Imć Pan Krzysztof Godowski</strong> przeprowadził śledztwo przeciw przedmieszczaninowi <strong>Stanisławowi Wójcikowi</strong> o przyjmowanie nocą kradzionego żyta dworskiego przez służebną <strong>Maryannę Piorunkównę</strong> i poganiacza <strong>Izydora</strong> (#25).</p>
        </article>'''

analytics_html = '''
        <div class="card">
            <div class="card-header"><span>Karta 1 • Skany #1–#8 (V–VI 1745)</span><span class="tag">Otwarcie Tomu 16 / Długi Sołoniaka</span></div>
            <p><strong>Zakres:</strong> metryki <code>1959</code>, okładka, <code>pag. 1–2v</code>. Rozpoczęcie Księgi Nr 16 z parafką z <code>1827 r.</code>, rejestr wierzycieli złodzieja Michała Sołoniaka oraz proces ślusarza J. Wojciechowskiego z braćmi Latoszowiczami.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 2 • Skany #9–#15 (VI–VII 1745)</span><span class="tag">Konfiskata chleba / Libertacja</span></div>
            <p><strong>Zakres:</strong> <code>pag. 3–5v</code> (dublet <code>pag. 3</code>). Dekret D. Maierowicza (<code>34 zł 18 gr 1 szel.</code>), spór o chleb L. Lewkowicza z arendarzami, libertacja budowlana J. Troyczaka oraz sprawa o dług M. Kępy z <code>1729 r.</code></p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 3 • Skany #16–#20 (VII–IX 1745)</span><span class="tag">Sukcesja Stasiców / Intromisje</span></div>
            <p><strong>Zakres:</strong> <code>pag. 6–8</code>. Podział spadku po Zofii ze Stasiców Stolarskiej, protestacja żołnierza skarbowego Sułowskiego, intromisje W. Potokowicza (<code>60 zł</code>) i J. Szubartowskiego na ćwierć Wolakowską (<code>58 zł</code>).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 4 • Skany #21–#25 (IX–X 1745)</span><span class="tag">Dług z 1731 r. / Zboże z Popkowic</span></div>
            <p><strong>Zakres:</strong> <code>pag. 8v–10v</code>. Dekret Lochmanowej wdowy vs D. Frankiewicz (<code>25 zł</code> na ogrodzie z <code>1731 r.</code>), sprawa ławy przed winiarnią M. Józefowicza oraz inkwizycja gubernatora Popkowic K. Godowskiego.</p>
        </div>'''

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
        "Księga ogólna wójtowsko-ławnicza (czystopis, 1745–1749, 1755) • Partia 1 (skany 1–25 z 306) • Sygn. 35/40/0/1/32"
    )
    .replace(
        "Rozdziały I–XL (Kompletna Monografia)",
        "Rozdziały I–IV (Partia 1)"
    )
    .replace(
        "<span>👥</span> Baza Genealogiczna &amp; Słownik Nazwisk",
        "<span>👥</span> Baza Genealogiczna & Słownik Nazwisk"
    )
    .replace(
        "Wersja kompletna (248 / 248 skanów, Partie 1–10)",
        "Partia 1 (25 / 306 skanów)"
    )
    .replace(
        "Archiwum Państwowe w Lublinie • Sygn. 35/40/0/1/28z • Akta miasta Kraśnika (1742–1743)",
        "Archiwum Państwowe w Lublinie • Sygn. 35/40/0/1/32 • Akta miasta Kraśnika (1745–1749, 1755)"
    )
    .replace(
        "Partie 1–10: 237 / 237 skanów (100% woluminu: metryki, oprawa, fol. 1r–119v) • AP Lublin • AP Lublin",
        "Partia 1: 25 / 306 skanów (metryki, okładka, pag. 1–10v) • AP Lublin"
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

print(f"Wygenerowano krasnik_j32_kompendium_calosc.html (Partia 1: {len(main_data)} skanów, {len(gen_data)} profili, {total_mentions} wzmianek).")
