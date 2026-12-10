#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 6 Jednostki 30 (skany #1-#150 z 176) — Generator krasnik_j30_kompendium_calosc.html
Generuje pełne kompendium J30 dla Partii 1-6 (150 skanów, 535 profili genealogicznych, 0 duplikatów).
"""
import json

with open('/home/ubuntu/workspace/Gen/main_data_j30_part6.json', encoding='utf-8') as f:
    main_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/gen_data_j30_part6.json', encoding='utf-8') as f:
    gen_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/generate_j28_html_part10_authentic.py', encoding='utf-8') as f:
    j28_src = f.read()

with open('/home/ubuntu/workspace/Gen/generate_j30_html_part1_authentic.py', encoding='utf-8') as f:
    j30_p1 = f.read()
with open('/home/ubuntu/workspace/Gen/generate_j30_html_part2_authentic.py', encoding='utf-8') as f:
    j30_p2 = f.read()
with open('/home/ubuntu/workspace/Gen/generate_j30_html_part3_authentic.py', encoding='utf-8') as f:
    j30_p3 = f.read()
with open('/home/ubuntu/workspace/Gen/generate_j30_html_part4_authentic.py', encoding='utf-8') as f:
    j30_p4 = f.read()
with open('/home/ubuntu/workspace/Gen/generate_j30_html_part5_authentic.py', encoding='utf-8') as f:
    j30_p5 = f.read()

def extract_var(src, var_name):
    marker = f"{var_name} = '''"
    s = src.index(marker) + len(marker)
    e = src.index("'''", s)
    return src[s:e]

ns = {}
exec(
    j28_src[:j28_src.index("monograph_html = '''")]
    .replace("main_data_j28_part10.json", "main_data_j30_part6.json")
    .replace("gen_data_j28_part10.json", "gen_data_j30_part6.json"),
    ns
)
head_part = ns['head_part'].replace(
    "Jednostka 28 – Liber Electionum Miasta Kraśnika (1708–1768)",
    "Jednostka 30 – Dekreta, Manifesta, Wizje i Regestra Miasta Kraśnika (1733–1752)"
)
mono_p1 = extract_var(j30_p1, 'monograph_html')
mono_p2 = extract_var(j30_p2, 'monograph_p2')
mono_p3 = extract_var(j30_p3, 'monograph_p3')
mono_p4 = extract_var(j30_p4, 'monograph_p4')
mono_p5 = extract_var(j30_p5, 'monograph_p5')

anal_p1 = extract_var(j30_p1, 'analytics_html')
anal_p2 = extract_var(j30_p2, 'analytics_p2')
anal_p3 = extract_var(j30_p3, 'analytics_p3')
anal_p4 = extract_var(j30_p4, 'analytics_p4')
anal_p5 = extract_var(j30_p5, 'analytics_p5')

monograph_p6 = '''
        <article id="rozdzial-21" class="chapter-card">
          <h3>Rozdział XXI. Nowy Liber Decretorum 1738 r.: Synagoga, wojskowi i długi (#126–#131)</h3>
          <p>Na <code>pag. 63v–66</code> (#126–#131) otwarto osobną serię akt z <strong>1738 r.</strong> zatytułowaną uroczyście <em>Laudetur Jesus Christus Amen / Liber Decretorum inceptum in Anno Domini 1738</em>. Po wizji podciętego płota pod Górami (#126) następuje proces deputowanych <strong>Synagogi Kraśnickiej</strong> — <strong>Szauła Wigdorowicza</strong> i <strong>Mośka Abramowicza</strong> — z <strong>Tomaszem Błaszkowiczem</strong> o chałupkę na Podwalu stojącą na okopisku żydowskim (#127), a także głośne sprawy oficerów i towarzyszy chorągwi J.K.M. rotmistrza <strong>Leona Krzeczowskiego</strong> (<strong>Kulikowskiego</strong> przeciw <strong>Maciejowi Frudze</strong> i <strong>Brzozowskiego</strong> przeciw deputatowi Trybunału Zamojskiego <strong>Mikołajowi Okuniowi</strong> o zajście przy gospodzie pocztowej <strong>Franciszka Kosidły</strong>, #128–#129).</p>
          <p>Uzupełnieniem są wyroki w sprawach długów (m.in. <strong>Szachy Moskowicza</strong>, <strong>Eliasza Moskowicza</strong> przeciw cechowi szewskiemu oraz panny <strong>Agnieszki Racimirszczanki</strong> przeciw <strong>Antoniemu Petrykowskiemu</strong> o dwie nici koralików, #130) oraz pierwszy z serii cenników zboża z 1738 r. — <em>Targ Śródpostny</em> z <code>pag. 66</code> (#131, pszenica ozima <code>14 zł</code>, jara <code>12 zł</code>, żyto <code>10 zł</code>).</p>
        </article>
        <article id="rozdzial-22" class="chapter-card">
          <h3>Rozdział XXII. Niwka Sitarzskiego, inkwizycje żydowskie i zastaw niwki Barankowskiej (#132–#137)</h3>
          <p>Karty <code>pag. 66v–69</code> (#132–#137) dokumentują ważne rozstrzygnięcia majątkowe i sąsiedzkie z wiosny <strong>1738 r.</strong>: proces rzeźnika <strong>Jakuba Gorajskiego</strong> z <strong>Kazimierzem Stachowiczem</strong> o <code>49 zł</code> na ogródku przy Winiarniach (#132), uwolnienie <strong>Antoniego Szulcińskiego</strong> od wosku cechowego z jatki legowanej <strong>Antoniemu Stachowiczowi</strong> (#133) oraz obszerny spór wójta <strong>Szymona Frankiewicza</strong> z żoną <strong>Maryanną z Piaseckich</strong> przeciw braciom <strong>Tomaszowi i Antoniemu Kępom</strong> o trzecią część niwki <em>Sitarzskiego</em> (<code>120 zł</code> z dekretu 1716 r.) zakończony uroczystą intromisją pod zieloną rózgą przez sługę miejskiego <strong>Andrzeja Gawlika</strong> (#133–#135).</p>
          <p>W tej samej części zapisano dwie inkwizycje obywateli żydowskich: justyfikację <strong>Berka Markowicza</strong> w sporze przed gubernatorem józefowskim <strong>Abramowiczem</strong> z <strong>Herszkiem Abramowiczem</strong> (#135–#136) oraz zeznania ławnika <strong>Franciszka Potokowicza</strong> dla <strong>Nawtola Leyzorowicza</strong> (#136), a także zastaw niwki <em>Barankowskiej</em> przez <strong>Benedykta Strzatkowskiego</strong> rękomizantom <strong>Mikołajowi Biegajowi</strong> i <strong>Janowi Czeleyowi</strong> za <code>50 zł</code> długu u <strong>Mośka Korzennika</strong> (#137).</p>
        </article>
        <article id="rozdzial-23" class="chapter-card">
          <h3>Rozdział XXIII. Cech tkacki, protestacje 1738–1739 oraz rozdział spadku po Stanisławie Mendali (#138–#144)</h3>
          <p>Na <code>pag. 69v–72v</code> (#138–#144) przeplatają się sprawy z lat <strong>1738–1741</strong>: napaść <strong>Jana Jajczyka</strong> na orzących <strong>Czostkowiczów</strong> (#138–#139), protestacja przeciw cechmistrzowi tkackiemu <strong>Józefowi Latosiewiczowi</strong> i jego spór z <strong>Grzegorzem Rycerzem</strong> (#139–#140), spór o ucznia <strong>Dominika Młynarskiego</strong> u majstra <strong>Wojciecha Potokowicza</strong> (#141) oraz sprawa pożyczki <code>8 zł</code> dochodzonej przez pocztowego <strong>Wojciecha Cyganowskiego</strong> (#141–#142).</p>
          <p>Szczególne znaczenie ma rozległy kompleks akt spadkowych po nieboszczyku <strong>Stanisławie Mendali</strong> z <strong>1741 r.</strong> (#142–#144): rozliczenie kosztów pogrzebowych i długów wierzycieli <strong>Mikołaja Nowaczka</strong> i <strong>Wojciecha Tokarczyka</strong>, taksacja mienia (para koni <code>48 zł</code>, wóz <code>6 zł</code>, chałupina na opalenie <code>6 zł</code>, stodoła <code>30 zł</code>, chlew <code>4 zł</code>) dokonana przez sześciu sąsiadów oraz dekret działowy zabezpieczający rolę i opiekę dla małoletniej córki <strong>Mendalonki</strong> wobec pretensji ciotki <strong>Maryanny Tokarczykowej</strong>.</p>
        </article>
        <article id="rozdzial-24" class="chapter-card">
          <h3>Rozdział XXIV. Seria taks zbóż 1741–1745, rezydencje magistratu i spór młynarza Czubartowskiego (#144–#150)</h3>
          <p>Karty <code>pag. 72v–75v</code> (#144–#150) tworzą unikalny ciąg chronologiczny cenników rynkowych zbóż (korzec miary lubelskiey) z lat <strong>1741–1745</strong> — od <em>Targu Śródpostnego</em> 1741 r. (pszenica ozima <code>18 zł</code>) przez ceny z 1742, 1743 i 1744 r. (w tym nasienie lniane <code>8 zł</code> i konopne <code>6 zł</code>) po targi z 1745 r. (#144–#146, #149–#150).</p>
          <p>Między cennikami wpisano rotacyjne obejmowanie trzymiesięcznych <strong>rezydencji burmistrzowskich</strong> w latach 1744–1745 (<strong>Antoni Petrykowski</strong>, <strong>Grzegorz Pitaszkiewicz</strong>, <strong>Mikołaj Biegay</strong>, <strong>Franciszek Potokowicz</strong>, #147, #149–#150), protestację wójta <strong>Szymona Marszałka</strong> przeciw ławnikowi <strong>Janowi Morelowi</strong> (#147), gwałtowny proces młynarza podmiejskiego <strong>Jana Czubartowskiego</strong> z <strong>Krzysztofem Grzymkiem</strong> zakończony apelacją do Trybunału Zamojskiego (#148–#149) oraz skargę <strong>Macieja Piotrowczyka</strong> przeciw <strong>Marcinowi Morelowi</strong> o porąbanie kół wozu (#150).</p>
        </article>'''

analytics_p6 = '''
        <div class="card">
            <div class="card-header"><span>Karta 21 • Skany #126–#131 (1738)</span><span class="tag">Synagoga / Wojsko J.K.M.</span></div>
            <p><strong>Zakres:</strong> <code>pag. 63v–66</code>. Otwarcie <em>Liber Decretorum</em> 1738 r.: sprawa deputowanych Synagogi Kraśnickiej o chałupkę na okopisku żydowskim, procesy towarzyszy chorągwi rotmistrza L. Krzeczowskiego, rozliczenie cechu szewskiego z E. Moskowiczem oraz <strong>Targ Śródpostny 1738 r.</strong> (pszenica ozima <code>14 zł</code>).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 22 • Skany #132–#137 (1738)</span><span class="tag">Intromisja / Inkwizycje</span></div>
            <p><strong>Zakres:</strong> <code>pag. 66v–69</code>. Spór wójta Sz. Frankiewicza z braćmi Kępami o niwkę <em>Sitarzskiego</em> (<code>120 zł</code>, intromisja pod zieloną rózgą), inkwizycja B. Markowicza przed gubernatorem józefowskim Abramowiczem oraz zastaw niwki <em>Barankowskiej</em> przez B. Strzatkowskiego za <code>50 zł</code>.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 23 • Skany #138–#144 (1738–1741)</span><span class="tag">Spadek Mendały / Taksa</span></div>
            <p><strong>Zakres:</strong> <code>pag. 69v–72v</code>. Protestacje w cechu tkackim (J. Latosiewicz), sprawa ucznia D. Młynarskiego, kompleks spadkowy po <strong>Stanisławie Mendali</strong> z <code>1741 r.</code> (taksa koni <code>48 zł</code>, stodoły <code>30 zł</code>, opieka nad córką <strong>Mendalonką</strong>) oraz <strong>Targ Śródpostny 1741 r.</strong> (pszenica <code>18 zł</code>).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 24 • Skany #145–#150 (1742–1746)</span><span class="tag">Targi 1742–1745 / Rezydencje</span></div>
            <p><strong>Zakres:</strong> <code>pag. 73–75v</code>. Seria 8 cenników zbóż z lat <strong>1742–1745</strong> (w tym nasienie lniane <code>8 zł</code> i konopne <code>6 zł</code>), rotacje rezydencji burmistrzowskich (Petrykowski, Pitaszkiewicz, Biegay, Potokowicz), spór młynarza <strong>Jana Czubartowskiego</strong> z K. Grzymkiem oraz skarga o porąbanie kół wozu.</p>
        </div>'''

monograph_html = mono_p1 + mono_p2 + mono_p3 + mono_p4 + mono_p5 + monograph_p6
analytics_html = anal_p1 + anal_p2 + anal_p3 + anal_p4 + anal_p5 + analytics_p6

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
        "Kompendium Źródłowe Miasta Kraśnika (1733–1752) • Sygn. 35/40/0/1/30"
    )
    .replace(
        "Archiwum Państwowe w Lublinie • Zespół 35/40/0/1/28z (Akta miasta Kraśnika)",
        "Archiwum Państwowe w Lublinie • Zespół 35/40/0/1/30 (Akta miasta Kraśnika)"
    )
    .replace(
        "Księga wójtowsko-radziecka spraw sądowych (1742–1743) • Partie 1–10 (komplet: skany 1–248 z 248) • Sygn. 35/40/0/1/28z",
        "[Księga ogólna burmistrzowsko-radziecka] / Dekreta, Manifesta, Wizje, Regestra i Symplowe (1733–1752) • Partie 1–6 (skany 1–150 z 176) • Sygn. 35/40/0/1/30"
    )
    .replace(
        "Rozdziały I–XL (Kompletna Monografia)",
        "Rozdziały I–XXIV (Partie 1–6)"
    )
    .replace(
        "<span>👥</span> Baza Genealogiczna &amp; Słownik Nazwisk",
        "<span>👥</span> Baza Genealogiczna & Słownik Nazwisk"
    )
    .replace(
        "Wersja kompletna (248 / 248 skanów, Partie 1–10)",
        "Partie 1–6 (150 / 176 skanów)"
    )
    .replace(
        "Archiwum Państwowe w Lublinie • Sygn. 35/40/0/1/28z • Akta miasta Kraśnika (1742–1743)",
        "Archiwum Państwowe w Lublinie • Sygn. 35/40/0/1/30 • Akta miasta Kraśnika (1733–1752)"
    )
    .replace(
        "Komplet: 248 / 248 skanów (1742–1743) • AP Lublin",
        "Partie 1–6: 150 / 176 skanów (metryki, oprawa, pag. 1–75v) • AP Lublin"
    )
    .replace(
        "Baza nazwisk (J28z):",
        "Baza nazwisk (J30):"
    )
    .replace(
        "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990228",
        "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990251"
    )
    .replace(
        "krasnik_j28_kompendium_calosc.html",
        "krasnik_j30_kompendium_calosc.html"
    )
    .replace(
        "krasnik_j28_slownik_genealogiczny.csv",
        "krasnik_j30_slownik_genealogiczny.csv"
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

with open('/home/ubuntu/workspace/Gen/krasnik_j30_kompendium_calosc.html', 'w', encoding='utf-8') as f:
    f.write(html_out)

print(f"Wygenerowano krasnik_j30_kompendium_calosc.html (Partie 1-6: {len(main_data)} skanów, {len(gen_data)} profili, {total_mentions} wzmianek).")
