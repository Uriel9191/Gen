#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 17 Jednostki 31 (skany #1-#425 z 497) — Generator krasnik_j31_kompendium_calosc.html
Generuje pełne kompendium J31 dla Partii 1-17 (425 skanów, 1147 profili genealogicznych, 0 duplikatów).
"""
import json

with open('/home/ubuntu/workspace/Gen/main_data_j31_part17.json', encoding='utf-8') as f:
    main_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/gen_data_j31_part17.json', encoding='utf-8') as f:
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
with open('/home/ubuntu/workspace/Gen/generate_j31_html_part14_authentic.py', encoding='utf-8') as f:
    j31_p14 = f.read()
with open('/home/ubuntu/workspace/Gen/generate_j31_html_part15_authentic.py', encoding='utf-8') as f:
    j31_p15 = f.read()
with open('/home/ubuntu/workspace/Gen/generate_j31_html_part16_authentic.py', encoding='utf-8') as f:
    j31_p16 = f.read()

def extract_var(src, var_name):
    marker = f"{var_name} = '''"
    s = src.index(marker) + len(marker)
    e = src.index("'''", s)
    return src[s:e]

ns = {}
exec(
    j28_src[:j28_src.index("monograph_html = '''")]
    .replace("main_data_j28_part10.json", "main_data_j31_part17.json")
    .replace("gen_data_j28_part10.json", "gen_data_j31_part17.json"),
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
mono_p14 = extract_var(j31_p14, 'monograph_p14')
mono_p15 = extract_var(j31_p15, 'monograph_p15')
mono_p16 = extract_var(j31_p16, 'monograph_p16')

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
anal_p14 = extract_var(j31_p14, 'analytics_p14')
anal_p15 = extract_var(j31_p15, 'analytics_p15')
anal_p16 = extract_var(j31_p16, 'analytics_p16')

monograph_p17 = '''
        <article id="rozdzial-65" class="chapter-card">
          <h3>Rozdział LXV. Sprawa przeora ks. Józefa Pałkowskiego, bójka cechowa i długi Saula Wigdorowicza (czerwiec 1744, #401–#407)</h3>
          <p>Na <code>pag. 196–199</code> (#401–#407) przeprowadzono inkwizycję na instancję <strong>Antoniego Okonia</strong> w sprawie bójki w domu cechmistrza <strong>Wojciecha Potokowicza</strong> (zeznania <strong>Bartłomieja Rzadkowskiego</strong>, <strong>Stanisława Kilianka</strong>, <strong>Mikołaja Nowaczka</strong> i <strong>Antoniego Szulcińskiego</strong>, #401–#402), odsyłając spór do wszystkich cechmistrzów z prawem apelacji. W sprawach kościelnych przeor Konwentu Kraśnickiego <strong>ks. Józef Pałkowski</strong> pozwał <strong>Augustyna Piotrowczyka</strong> za ucieczkę syna ze służby z sukienką klasztorną (<code>12 zł</code> za kontusik, więzienie i poręka <strong>Krzysztofa Grzymka</strong>, <strong>Mikołaja Nowaczka</strong> i Stanisława Kilianka, #402–#404).</p>
          <p>Ponadto <strong>Marcin i Zofia Zdybowie</strong> odstąpili <strong>Janowi Jayczykowi</strong> grunt pod chałupą za <code>8 zł</code> (#403–#404), <strong>Berek</strong> zięć Szymonowy uzyskał wyrok na Wojciecha Potokowicza (<code>49 zł 10 gr</code>, #404–#405), <strong>Saul Wigdorowicz</strong> procesował się z <strong>Bartłomiejem Rzadkowskim</strong> o <code>44 zł 29 gr</code> (#405–#406), a <strong>Nawtole Leyzorowicz</strong> wygrał z Potokowiczem <code>29 zł 25 gr</code> długu cechowego (#407).</p>
        </article>
        <article id="rozdzial-66" class="chapter-card">
          <h3>Rozdział LXVI. Ogródek Partyczynego z konsensem komisarza, spadek po Janie Smoku i sukcesja Truskawińskich (lipiec 1744, #408–#414)</h3>
          <p>Karty <code>pag. 199v–202v</code> (#408–#414) obejmują taksę ćwierci <em>Wawrzyńcowej</em> (<code>45 zł</code>), taksę trzech spódnic (#408) oraz dekret <strong>Wojciecha Potokowicza</strong> przeciw <strong>Michałowi Grymuzie</strong> o <code>16 zł</code> długu za skóry u Żyda (zabezpieczonych na półtorej ćwierci <em>Łazińskich</em> na Podlesiu, #408–#409). Wieloaspektowy spór <strong>Pawła Biegaja</strong> z żoną i jej siostrą przeciw <strong>Antoniemu Szulcińskiemu</strong> o ogródek <em>Partyczynego</em> rozstrzygnięto z poszanowaniem konsensu WJM Pana Komisarza i taksą na <code>30 zł</code> (#406, #409–#411).</p>
          <p>Zebrano również zeznania o majątku po nieboszczyku <strong>Janie Smoku</strong> (handlarzu żelazem, którego woły i statki przejął nieboszczyk <strong>Tomasz Tokarz</strong> — zeznania <strong>Barbary Tokarzowej</strong>, <strong>Agnieszki Jazdzykowej</strong> i <strong>Jana Czeleja</strong>, #409, #412–#413), osądzono <strong>Marcina Morela</strong> za pobicie chłopczaka ze Stróży u <strong>Jana Czubarowskiego</strong> (#412–#413) oraz zatwierdzono testament matki w sprawie wdowy <strong>Truskawińskiej</strong> przeciw <strong>Maciejowi Wilczyńskiemu</strong> (#413–#414).</p>
        </article>
        <article id="rozdzial-67" class="chapter-card">
          <h3>Rozdział LXVII. Spór o plac Soleckiego przy synagodze i procesy sąsiedzkie (lipiec 1744, #415–#420)</h3>
          <p>Na <code>pag. 203–205v</code> (#415–#420) wpisano obdukcje magistra szewskiego <strong>Kazimierza Młynarskiego</strong> pobitego przez <strong>Franciszka Barankowicza</strong> (#415–#416), <strong>Jędrzeja Jayczyka</strong> pobitego żerdzią przez <strong>Wojciecha Troyczaka</strong> (#415) oraz dekret <strong>Antoniego Jayczyka</strong> przeciw <strong>Wojciechowi Wilczyńskiemu</strong> o ćwierć <em>Smokowską</em>, przyznaną wujowi dla spłaty <code>40 zł</code> siostrzenicy <strong>Jadwidze Tokarzównie</strong> (#416–#417).</p>
          <p>Szczególnie doniosła jest manifestacja Starszych Synagogi Kraśnickiej — <strong>Eliasza Moskowicza</strong>, <strong>Szymona Eliaszowicza</strong>, <strong>Mortki Józefowicza</strong> i <strong>Dawida Michałowicza</strong> — przeciw <strong>Abciowi Moskowiczowi</strong> o bezprawną zabudowę placu <em>Soleckiego</em> i <em>Maryanki Marki</em> (kupionego przez nieboszczyka <strong>Pinkwasa</strong> dla przejazdu i ucieczki podczas pożaru, z naruszeniem żydowskich zapisów o 15 i 4 łokciach odległości, #418–#419). Na tych samych kartach osądzono też bójkę <strong>Katarzyny Radziwitowej</strong> z <strong>Kazimierzem Rachoniem</strong> i jego rodziną (#417, #419–#420).</p>
        </article>
        <article id="rozdzial-68" class="chapter-card">
          <h3>Rozdział LXVIII. Bójka praczek nad rzeką, widły Grzegorza Jazdzyka i wielka obraza Cechu Szewskiego (lipiec 1744, #421–#425)</h3>
          <p>Ostatnie karty partii (<code>pag. 206–208</code>, #421–#425) dokumentują barwny proces <strong>Jędrzejowej Rymarczykowej</strong> z córką <strong>Decykowej</strong> po bójce praczek nad rzeką (zeznania <strong>Janowej Plitankowej</strong>, <strong>Stanisława Kilianka</strong> i <strong>Józefa Łapki</strong>; kary więzienia zarówno dla dziewki, jak i dla pijanych mężów <strong>Marcina i Jędrzeja Rymarczyków</strong>, #420–#422), dekret dla wdowy <strong>Strzałkowskiej</strong> przeciw <strong>Antoniemu Kępie</strong> za szkody w grochu i marchwi (#422) oraz obustronną bójkę <strong>Grzegorza Jazdzyka</strong> z <strong>Kazimierzem i Kazimierzową Ćwiekami</strong> z użyciem żelaznych wideł (#424).</p>
          <p>Na zakończenie partii zapisano dwie głośne sprawy z końca lipca 1744 r.: skargę <strong>Marcina Morela</strong> przeciw <strong>Adamowej Pefsoniakowej</strong> o wyzwiska na Rynku oraz zbiorową protestację cechmistrza <strong>Wojciecha Potokowicza</strong> ze wszystkimi braćmi cechu szewskiego przeciw przedmieszczaninowi <strong>Sebastianowi Kozakowi</strong> za publiczne zelżenie całego zgromadzenia („że szewcy wszyscy złodzieje, cygańscy synowie, kanalije, szelmy”, #425).</p>
        </article>'''

analytics_p17 = '''
        <div class="card">
            <div class="card-header"><span>Karta 65 • Skany #401–#407 (VI 1744)</span><span class="tag">Przeor Pałkowski / Bójka cechowa</span></div>
            <p><strong>Zakres:</strong> <code>pag. 196–199</code>. Inkwizycja w bójce cechmistrza W. Potokowicza z A. Okoniem, skarga przeora ks. Józefa Pałkowskiego na A. Piotrowczyka o zbiegłego chłopca z kontusikiem (<code>12 zł</code>) oraz wyroki długowe Berka i Nawtolego.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 66 • Skany #408–#414 (VII 1744)</span><span class="tag">Ogródek Partyczynego / Spadek po Smoku</span></div>
            <p><strong>Zakres:</strong> <code>pag. 199v–202v</code>. Spór o ogródek Partyczynego z konsensem komisarza (<code>30 zł</code>), inkwizycja o majątek po handlarzu żelazem Janie Smoku oraz dekret Truskawińskich z M. Wilczyńskim.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 67 • Skany #415–#420 (VII 1744)</span><span class="tag">Starsi Synagogi vs Abcia Moskowicz</span></div>
            <p><strong>Zakres:</strong> <code>pag. 203–205v</code>. Sprawa o ćwierć Smokowską (<code>40 zł</code> dla Jadwigi Tokarzówny), manifestacja Starszych Synagogi przeciw Abciowi Moskowiczowi o zabudowę placu przejazdowego i przeciwpożarowego oraz wyrok K. Radziwitowej z K. Rachoniem.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 68 • Skany #421–#425 (VII 1744)</span><span class="tag">Bójka praczek / Obraza Cechu Szewskiego</span></div>
            <p><strong>Zakres:</strong> <code>pag. 206–208</code>. Proces Jędrzejowej Rymarczykowej z córką Decykowej po bójce nad rzeką, wyrok G. Jazdzyka z Ćwiekami o pobicie widłami oraz wielka protestacja Cechu Szewskiego przeciw S. Kozakowi.</p>
        </div>'''

monograph_html = mono_p1 + mono_p2 + mono_p3 + mono_p4 + mono_p5 + mono_p6 + mono_p7 + mono_p8 + mono_p9 + mono_p10 + mono_p11 + mono_p12 + mono_p13 + mono_p14 + mono_p15 + mono_p16 + monograph_p17
analytics_html = anal_p1 + anal_p2 + anal_p3 + anal_p4 + anal_p5 + anal_p6 + anal_p7 + anal_p8 + anal_p9 + anal_p10 + anal_p11 + anal_p12 + anal_p13 + anal_p14 + anal_p15 + anal_p16 + analytics_p17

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
        "Księga dekretów urzędu wójtowskiego i ławniczego (1738–1745) • Partie 1–17 (skany 1–425 z 497) • Sygn. 35/40/0/1/31"
    )
    .replace(
        "Rozdziały I–XL (Kompletna Monografia)",
        "Rozdziały I–LXVIII (Partie 1–17)"
    )
    .replace(
        "<span>👥</span> Baza Genealogiczna &amp; Słownik Nazwisk",
        "<span>👥</span> Baza Genealogiczna & Słownik Nazwisk"
    )
    .replace(
        "Wersja kompletna (248 / 248 skanów, Partie 1–10)",
        "Partie 1–17 (425 / 497 skanów)"
    )
    .replace(
        "Archiwum Państwowe w Lublinie • Sygn. 35/40/0/1/28z • Akta miasta Kraśnika (1742–1743)",
        "Archiwum Państwowe w Lublinie • Sygn. 35/40/0/1/31 • Akta miasta Kraśnika (1738–1745)"
    )
    .replace(
        "Partie 1–10: 237 / 237 skanów (100% woluminu: metryki, oprawa, fol. 1r–119v) • AP Lublin • AP Lublin",
        "Partie 1–17: 425 / 497 skanów (metryki, okładka, pag. 1–208) • AP Lublin"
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

print(f"Wygenerowano krasnik_j31_kompendium_calosc.html (Partie 1-17: {len(main_data)} skanów, {len(gen_data)} profili, {total_mentions} wzmianek).")
