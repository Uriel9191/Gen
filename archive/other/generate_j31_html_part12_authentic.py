#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 12 Jednostki 31 (skany #1-#300 z 497) — Generator krasnik_j31_kompendium_calosc.html
Generuje pełne kompendium J31 dla Partii 1-12 (300 skanów, 852 profili genealogicznych, 0 duplikatów).
"""
import json

with open('/home/ubuntu/workspace/Gen/main_data_j31_part12.json', encoding='utf-8') as f:
    main_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/gen_data_j31_part12.json', encoding='utf-8') as f:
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

def extract_var(src, var_name):
    marker = f"{var_name} = '''"
    s = src.index(marker) + len(marker)
    e = src.index("'''", s)
    return src[s:e]

ns = {}
exec(
    j28_src[:j28_src.index("monograph_html = '''")]
    .replace("main_data_j28_part10.json", "main_data_j31_part12.json")
    .replace("gen_data_j28_part10.json", "gen_data_j31_part12.json"),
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

monograph_p12 = '''
        <article id="rozdzial-45" class="chapter-card">
          <h3>Rozdział XLV. Testament Pawła Rymarczyka (1739), sprawa korali Chany Herszkowej i szkoda na Górach (sierpień–wrzesień 1742, wzm. 1739–1740, #276–#281)</h3>
          <p>Na <code>pag. 135v–138</code> (#276–#281) oblatowano testament z <code>16 marca 1739 r.</code> (Pawła Rymarczyka), w którym testator legował synom starszym <strong>Szymonowi i Matyaszowi</strong> chałupę i łąkę <em>Tkaczukowską</em> (<code>50 zł</code>) z obowiązkiem spłaty sióstr <strong>Ewy i Zofii</strong> (po <code>20 zł</code>), a czworgu dzieciom z drugiego małżeństwa pustą ćwierć <em>Rymarczykowską</em> na Zarzeczu, oraz przekazano <code>14 zł</code> <strong>Katarzynie Mendalinie</strong> (kwitacja z <code>29 lutego 1740 r.</code>, #276–#277).</p>
          <p>Rozstrzygnięto też sprawę <strong>Chany Herszkowej</strong> przeciw <strong>Franciszkowej Kościelskiej</strong> z Dzierżkowic o 15 nitek korali utraconych na jarmarku w Urzędowie (<code>6 zł</code>, #277–#278), skargę <strong>Eliasza Moskowicza</strong> na byłego winiarza <strong>Borucha</strong> (#278–#279) oraz zbiorowy dekret dla <strong>Macieja Frugi</strong> o wypasione żyto na Górach (<code>45 snopów</code> od <strong>Jakuba Troyczaka</strong> oraz <code>5–20 snopów</code> od 7 sąsiadów, #279). Na <code>pag. 137v–138</code> (#280–#281) zapisano napaść <strong>Wojciecha Żakowskiego</strong> na eleemozynariusza Bractwa Różańca Św. <strong>Franciszka Jazdzyka</strong> i <strong>Bartłomieja Zdyba</strong>.</p>
        </article>
        <article id="rozdzial-46" class="chapter-card">
          <h3>Rozdział XLVI. Spory rzemieślników, intromisja niwki Barankowiczowskiej i przejście do roku 1743 (wrzesień 1742 – wrzesień 1743, #281–#286)</h3>
          <p>Karty <code>pag. 138–140</code> (#281–#286, w tym dublet mikrofilmu <code>pag. 139v</code> na #285) obejmują proces ślusarza <strong>Jędrzeja Bieleckiego</strong> i jego żony <strong>Maryanny</strong> przeciw kowalowi <strong>Grzegorzowi Rycerzowi</strong> i <strong>Wojciechowi Troyczakowi</strong> o zatrzymane rzeczy służącej i zasługi (po <code>7 zł</code>, kwitacja własnoręczna, #281–#282), intromisję <strong>Jakuba i Franciszki Latoszowiczów</strong> na niwkę <em>Barankowiczowską</em> kupioną od <strong>Kazimierza i Agnieszki Barankowiczów</strong> za <code>66 zł</code> (#283) oraz inkwizycję po bójce w gospodzie po pogrzebie dziecka <strong>Antoniego Kępki</strong> (zeznania <strong>Stanisława Kidacza</strong>, <strong>Szymona Dudka</strong> i <strong>Jana Boguty</strong>, #283–#285).</p>
          <p>Od <code>pag. 140</code> (#286) księga przechodzi bezpośrednio do wpisów z <strong>września 1743 r.</strong>: obdukcji <strong>Wojciecha Żakowskiego</strong> pobitego przez <strong>Antoniego Okonia</strong> oraz poręczenia przez sześciu/siedmiu Żydów (m.in. <strong>Boruch Lewkowicz</strong>, <strong>Mosiek i Wulw Chaimowiczowie</strong>, <strong>Wigdor Leybowicz</strong>, <strong>Mosiek Herszkowicz</strong>, <strong>Lewek Szymonowicz</strong>) za osadzonego w więzieniu <strong>Jakuba Cerulika</strong>.</p>
        </article>
        <article id="rozdzial-47" class="chapter-card">
          <h3>Rozdział XLVII. Wielka bójka budzyńska na rynku, karta z 1698 r. i porządek na cmentarzu Św. Ducha (wrzesień–październik 1743, wzm. 1698, #286–#293)</h3>
          <p>Na <code>pag. 140–143v</code> (#286–#293) szczegółowo udokumentowano krwawą bójkę mieszkańców Budzynia — <strong>Szymona Decyka</strong> i <strong>Mikołaja Przepada</strong> (z synem <strong>Maciejem</strong> i córką <strong>Adamową Pefsoniakową</strong>) — pod kramnicą na rynku w święto Narodzenia NMP, gdzie użyto okowanej luźni z woza drabiniastego, wybijając Decykowi cztery zęby. Zeznawali m.in. pisarz solnego skarbu J.K.Mci <strong>Wojciech Pułtowski</strong>, <strong>Jan Okoń</strong>, <strong>Franciszek Penczyk</strong> i <strong>Jan Jazdzyk</strong>, a ugodę zawarto przy administratorze wyżnickim <strong>JM Panu Zbysławie</strong> i wójcie <strong>Szymonie Szankiewiczu</strong> (<code>40 zł</code> dla Decyka, <code>20 zł</code> cerulikowi, <code>6 zł</code> dla Kaplicy Różańcowej, #286–#289).</p>
          <p>Wpisano również ugodę żołnierza <strong>Jana Gąsiorowskiego</strong> z <strong>Antonim Okoniem</strong> i <strong>Antonim Dudkowskim</strong> (#290), obdukcję <strong>Jakuba Bieleckiego</strong> pobitego przez zięcia <strong>Jędrzeja Rzadkowskiego</strong> (#290), powołanie się <strong>Pawła Biegaja</strong> na kartę długu z <code>1698 r.</code> na sadzie <em>Partyczyńskim</em> (<code>36 zł</code>, #291), sprawę skradzionej niebieskiej żupki kupionej w Skorczycach przez <strong>Jakuba Manelowicza</strong> (#291) oraz manifestację <strong>Kazimierza Młynarskiego</strong> przeciw <strong>Maciejowi Frudze</strong> po kłótni przy cechmistrzu <strong>Wojciechu Potokowiczu</strong> i na cmentarzu Św. Ducha (#292–#293).</p>
        </article>
        <article id="rozdzial-48" class="chapter-card">
          <h3>Rozdział XLVIII. Koniec roku 1743: inkwizycja Józefa Saulowicza, szpital Św. Ducha i spory młyńskie (październik–grudzień 1743, #293–#300)</h3>
          <p>Ostatnie karty partii (<code>pag. 143v–145v</code>, #293–#297, powtórzone jako dublety mikrofilmu <code>144v–145v</code> na #298–#300) zawierają manifestację i inkwizycję <strong>Józefa Saulowicza</strong> z żoną przeciw <strong>Wojciechowi Czostkowiczowi</strong> i jego żonie (zeznania <strong>Zofii Tokarczykowej</strong> z Gór i Pani <strong>Maryanny Zubrzyckiej</strong> zaprzysiężone przed krucyfiksem, #293–#294), protestację <strong>Wojciecha Łonyńskiego</strong> przeciw <strong>Stanisławowi Kwieci</strong> o wybicie zęba (#294) oraz zeznania świadków w sprawie bójki <strong>Wojciecha Kępki</strong> ze <strong>Stanisławem Wójcikiem</strong> o skradzioną cholewę (#295, #298).</p>
          <p>Grudniowe wpisy z 1743 r. dokumentują sprawę zaginionej siekiery (<strong>Marcin Zdyb</strong> vs <strong>Jan Jayczyk</strong>, #296), wyrok dla <strong>Dominika Młynarskiego</strong> za pobicie żony rzeźnika <strong>Mośka</strong> po sporze o koszulę zagubioną w praniu (#296–#297), obdukcję córki gospodarza szpitala Kościoła Św. Ducha <strong>Stanisława Pryczka</strong> skaleczonej przez <strong>Macieja Zdyba</strong> (#297) oraz proces wdowy <strong>Jasiewiczowej</strong> przeciw młynarzowi grzebiennemu <strong>Jakubowi Bieleckiemu</strong> o półkorca zboża zaginionego ze młyna (#296–#297).</p>
        </article>'''

analytics_p12 = '''
        <div class="card">
            <div class="card-header"><span>Karta 45 • Skany #276–#281 (1742, wzm. 1739–1740)</span><span class="tag">Testament Rymarczyka / Chana Herszkowa</span></div>
            <p><strong>Zakres:</strong> <code>pag. 135v–138</code>. Oblata testamentu Pawła Rymarczyka z 1739 r. (<code>50 zł</code> łąki, spłaty córek i długów), proces Chany Herszkowej o korale w Urzędowie (<code>6 zł</code>), wypas żyta na Górach (<code>140 snopów</code> dla M. Frugi) oraz napaść na eleemozynariusza Bractwa Różańca Św.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 46 • Skany #282–#286 (1742–1743)</span><span class="tag">Rzemieślnicy / Poręczenie Żydów</span></div>
            <p><strong>Zakres:</strong> <code>pag. 138v–140</code> (z dubletem <code>139v</code> na #285). Ugoda i kwitacja ślusarza J. Bieleckiego z kowalem G. Rycerzem i W. Troyczakiem, intromisja niwki Barankowiczowskiej (<code>66 zł</code>) oraz poręczenie 6/7 Żydów za więźnia Jakuba Cerulika (1743 r.).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 47 • Skany #287–#293 (1743, wzm. 1698)</span><span class="tag">Bójka budzyńska / Karta z 1698 r.</span></div>
            <p><strong>Zakres:</strong> <code>pag. 140v–143v</code>. Krwawa bójka budzyńska luśnią na rynku (Sz. Decyk vs M. Przepad, ugoda <code>40 zł + 20 zł + 6 zł</code> przy pisarzu solnym W. Pułtowskim i administratorze Zbysławie), karta długu z <code>1698 r.</code> (<code>36 zł</code>) oraz spór przy cmentarzu Św. Ducha.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 48 • Skany #294–#300 (1743)</span><span class="tag">J. Saulowicz / Szpital Św. Ducha / Dublety</span></div>
            <p><strong>Zakres:</strong> <code>pag. 144–145v</code> (z dubletami #298–#300). Inkwizycja Józefa Saulowicza z zeznaniem M. Zubrzyckiej przed krucyfiksem, proces Mośka rzeźnika z D. Młynarskim, obdukcja córki gospodarza szpitala Św. Ducha S. Pryczka oraz proces wdowy Jasiewiczowej z młynarzem J. Bieleckim.</p>
        </div>'''

monograph_html = mono_p1 + mono_p2 + mono_p3 + mono_p4 + mono_p5 + mono_p6 + mono_p7 + mono_p8 + mono_p9 + mono_p10 + mono_p11 + monograph_p12
analytics_html = anal_p1 + anal_p2 + anal_p3 + anal_p4 + anal_p5 + anal_p6 + anal_p7 + anal_p8 + anal_p9 + anal_p10 + anal_p11 + analytics_p12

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
        "Księga dekretów urzędu wójtowskiego i ławniczego (1738–1745) • Partie 1–12 (skany 1–300 z 497) • Sygn. 35/40/0/1/31"
    )
    .replace(
        "Rozdziały I–XL (Kompletna Monografia)",
        "Rozdziały I–XLVIII (Partie 1–12)"
    )
    .replace(
        "<span>👥</span> Baza Genealogiczna &amp; Słownik Nazwisk",
        "<span>👥</span> Baza Genealogiczna & Słownik Nazwisk"
    )
    .replace(
        "Wersja kompletna (248 / 248 skanów, Partie 1–10)",
        "Partie 1–12 (300 / 497 skanów)"
    )
    .replace(
        "Archiwum Państwowe w Lublinie • Sygn. 35/40/0/1/28z • Akta miasta Kraśnika (1742–1743)",
        "Archiwum Państwowe w Lublinie • Sygn. 35/40/0/1/31 • Akta miasta Kraśnika (1738–1745)"
    )
    .replace(
        "Partie 1–10: 237 / 237 skanów (100% woluminu: metryki, oprawa, fol. 1r–119v) • AP Lublin • AP Lublin",
        "Partie 1–12: 300 / 497 skanów (metryki, okładka, pag. 1–145v) • AP Lublin"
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

print(f"Wygenerowano krasnik_j31_kompendium_calosc.html (Partie 1-12: {len(main_data)} skanów, {len(gen_data)} profili, {total_mentions} wzmianek).")
