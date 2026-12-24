#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 1 Jednostki 30 (skany #1-#25 z 176) — Generator krasnik_j30_kompendium_calosc.html
w pełnej zgodności z kanonem UI/DOM J40.
"""
import json

with open('/home/ubuntu/workspace/Gen/main_data_j30_part1.json', encoding='utf-8') as f:
    main_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/gen_data_j30_part1.json', encoding='utf-8') as f:
    gen_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/generate_j28_html_part10_authentic.py', encoding='utf-8') as f:
    j28_src = f.read()

ns = {}
exec(
    j28_src[:j28_src.index("monograph_html = '''")]
    .replace("main_data_j28_part10.json", "main_data_j30_part1.json")
    .replace("gen_data_j28_part10.json", "gen_data_j30_part1.json"),
    ns
)
head_part = ns['head_part'].replace(
    "Jednostka 28 – Liber Electionum Miasta Kraśnika (1708–1768)",
    "Jednostka 30 – Dekreta, Manifesta, Wizje i Regestra Miasta Kraśnika (1733–1752)"
)

monograph_html = '''        <article id="rozdzial-1" class="chapter-card">
          <h3>Rozdział I. Kodykologia Księgi Nr 14 i Elekcja Władz Kraśnika z 1733 r. (#1–#8)</h3>
          <p>Jednostka archiwalna <strong>35/40/0/1/30</strong> (dawna sygnatura <strong>14</strong>, rosyjska sygnatura inwentarzowa <code>по описи N. 460</code>, mikrofilm AP Lublin nr <code>110363</code> z <code>12 IX 1959 r.</code>, przygotowana <code>2 IV 1959 r.</code>, wymiary <code>33 × 21 cm</code>, <code>176</code> skanów wobec <code>168</code> zdjęć zadeklarowanych na karcie informacyjnej) nosi w Szukaj w Archiwach tytuł <em>[Księga ogólna burmistrzowsko-radziecka (czystopis)]</em> (<code>1733–1752</code>), a na nalepce okładkowej (#4): <em>Miasto Krasnik. Dekreta, Manifesta, Wizye, Regestra, tudzież Symplowe na Miasto i Przedmieścia Od Roku 1733. do 1750. Nr 14</em>. Karta informacyjna (#3) odnotowuje osiem stron pustych niefilmowanych: <code>39v, 40v, 43v, 44v, 45v, 51v, 53v, 88v</code>, a karta ochronna (#6) zawiera drobny rachunek z <code>6 zł</code> pozostałymi u <strong>Grzegorza Jarzlicy</strong>.</p>
          <p>Właściwy tekst akt otwiera na <code>pag. 1</code> (#7) uroczysta <em>Electio Solennis et Laudabilis</em> z czwartku po Narodzeniu NMP <strong>1733 r.</strong>: wójtem obrano <strong>Wawrzyńca Pilaszkiewicza</strong>, konsulami zostali <strong>Szymon Frankiewicz</strong>, <strong>Adam Wilczyński</strong>, <strong>Szymon Marszałek</strong> i <strong>Andrzej Zdybiowicz</strong>, ławnikami <strong>Albert Tokarz</strong>, <strong>Jakub Zysko</strong>, <strong>Mikołaj Okun</strong>, <strong>Franciszek Wietrzycki</strong>, <strong>Franciszek Kosidło</strong> i <strong>Józef Łaszkowicz</strong>. Odnotowano także cechmistrzów (m.in. <strong>Jana Morela</strong> u tkaczy) oraz wójtów przedmiejskich z Piasku (<strong>Sebastian Bartoszek</strong>), Zarzecza (<strong>Paweł Wiatrek</strong>) i Gór z Podlesiem (<strong>Tomasz Młynarczyk</strong>). Na <code>pag. 1v</code> (#8) wpisano proces <strong>IchMć Panów Sczuckich</strong> przeciwko <strong>Pawłowi Kępie</strong> o przechowanie rzeczy szlacheckich przez jego córkę (kara <code>50</code> plag).</p>
        </article>
        <article id="rozdzial-2" class="chapter-card">
          <h3>Rozdział II. Sprawy obyczajowe, dyspartyment ordynacki 1734 r. i głośny proces Pilaszkiewiczów (#9–#17)</h3>
          <p>Na <code>pag. 2–2v</code> (#9–#10) zapisano dekret na żonę <strong>Jędrzeja Smeleckiego</strong>, zbiegłą z więzienia z <strong>Michołem z Wyżnicy</strong> (grzywny dla Bractwa Różańcowego i Sądu), oraz zatarg sąsiedzki <strong>Antoniego Wilgockiego</strong> z żoną przeciw <strong>Kazimierzowej Chmarowiczowej</strong>, <strong>Kazimierzowej Tokarczykowej</strong> i <strong>Jędrzejowej Synkowiczowej</strong> o obmowy i wyłamanie chlewa na szkodę <strong>Franciszka Kosidły</strong>.</p>
          <p>Na <code>pag. 3–3v</code> (#11–#12) oblatowano uniwersał ordynacki na <strong>1734 r.</strong> nakazujący dostawy słoniny, sadła i masła do magazynu (kompensowane z podatków grobelnego i parkannego, z osobnym wymiarem dla miasta i Żydów), rotacje prezydencji burmistrzowskiej (<strong>Szymon Frankiewicz</strong> → <strong>Adam Wilczyński</strong> → <strong>Szymon Marszałek</strong>), zeznanie <strong>Mikołaja Biegi</strong> w ugodzie <strong>Matyasza Frugi</strong> z <strong>Rochlą</strong> (<code>8 zł</code>) oraz przysiężoną asekurację <strong>Sebastiana Wietrzyckiego</strong> dla Rotmistrza.</p>
          <p>Wątki z <code>pag. 4–6</code> (#13–#17) zdominowała ostra protestacja i proces <strong>Grzegorza Pilaszkiewicza</strong> wraz z córką (żoną <strong>Antoniego Wilgockiego</strong>) przeciw <strong>Franciszkowi Wietrzyckiemu</strong> i <strong>Wojciechowi Rejkowi</strong> o publiczne zniesławienia rzucane w obecności administratora <strong>Jana Borzęckiego</strong>, zakończone karą <code>30</code> plag dla Rejka, tygodniem więzienia i deprekacją Wietrzyckiego. W międzyczasie (#14–#15) odnotowano spór handlowy <strong>Herszka Leybusiowicza</strong> z <strong>Moskiem Hoplikowiczem</strong>, taksę kontusza przez <strong>Leybusa Boruchowicza</strong> (<code>11 zł / 5 zł</code>), wizję studni przy winiarni z powodu wlanego dziegciu (#15) oraz skargę <strong>Pana Chodajowskiego</strong> na <strong>Antoniego Nowackiego</strong> o grabież pierzyny (<code>24 zł</code>).</p>
        </article>
        <article id="rozdzial-3" class="chapter-card">
          <h3>Rozdział III. Konflikt cechu szewskiego z mieszczanami Urzędowa i sprawa wianka cebuli (#17–#21)</h3>
          <p>Od <code>pag. 6</code> (#17–#19) toczy się proces jarmarczny mieszczanina i szewca urzędowskiego <strong>Matyasza (Macieja) Kapalskiego</strong> przeciwko młodszym cechu szewskiego w Kraśniku: <strong>Adamowi</strong> i <strong>Michałowi Sołoniakom</strong>, <strong>Antoniemu Szulcińskiemu</strong> i <strong>Szymonowi Dudkowi</strong>, którzy zażądali dodatkowych <code>6 gr</code>, zrzucili jego obuwie w błoto i pobili go (zeznania świadków <strong>Jana Jaśkowskiego</strong>, <strong>Kazimierza Ambrozka</strong> i <strong>Łukaszowej Więcorkowej</strong> na #18). Dekret (#19) skazał winnych na grzywny, <code>3</code> dni więzienia, zwrot pary trzewików i publiczną deprekację.</p>
          <p>Równolegle na <code>pag. 7–8</code> (#19–#21) rozegrała się sprawa o zarzut kradzieży wianka cebuli rzucony przez <strong>Szymona Dudkowicza (Dudka)</strong> na urzędowskiego cechmistrza <strong>Kazimierza Ambrozka</strong>. Po rękojemstwie <strong>Franciszka Kosidły</strong> i <strong>Andrzeja Synkowicza</strong> (#20) Dudek odwołał zarzut, wskazując na <strong>Kazimierza Wysockiego</strong>, a sprawę ugodzili komplanatorzy (<strong>F. Kosidło</strong>, <strong>J. Łaszkowicz</strong>, <strong>J. Morel</strong>, <strong>M. Grzymek</strong>) w obecności deputatów z Urzędowa (<strong>Tomasz Marszałek</strong>, <strong>Franciszek Ilinkowicz</strong>, <strong>Kazimierz Ambrozek</strong>, #21) na sumę <code>3 zł 15 gr</code>.</p>
        </article>
        <article id="rozdzial-4" class="chapter-card">
          <h3>Rozdział IV. Proces Piotrowczyka z Kiliankiem, kradzież chust i początek akt 1734 r. (#22–#25)</h3>
          <p>Na <code>pag. 8v–9</code> (#22–#23) rozpatrzono w dzień św. Barbary (4 XII 1733 r.) podwójny spór <strong>Augustyna Piotrowczyka</strong> ze <strong>Stanisławem Kiliankiem</strong> o rzekome zatłuczenie świni oraz pobicie pijanego aktora w sadzie; wobec kary grzywien i przeprosin przed Sądem Wójtowskim Kilianek wniósł apelację do ekonoma generalnego Ordynacji Zamoyskiej <strong>Samuela Wierzbowskiego</strong>.</p>
          <p>Następnie (#23–#24) <strong>Mikołaj Przepada</strong> ze wsi Budzynia i <strong>Adam Sołoniak</strong> odzyskali od <strong>Grzegorza Kępy</strong> <code>7</code> skradzionych chust i koszul (kwitacja własnoręcznymi krzyżykami na <code>pag. 9v</code>). Ostatnie skany Partii 1 (#24–#25, styczeń 1734 r.) przynoszą ponowną protestację <strong>Kazimierza Ambrozka</strong> przeciw <strong>Szymonowi Dudkowskiemu</strong> o sekwestr <code>3 zł 15 gr</code> do czasu oczyszczenia się <strong>Kazimierza Wysockiego</strong>, kontumację <strong>Kazimierza Barankowicza</strong> za znieważenie leśnych strzelców oraz początek procesu cechowego <strong>Mikołaja Okunia</strong> z <strong>Michałem Grymutą</strong> (#25).</p>
        </article>'''

analytics_html = '''        <div class="card">
            <div class="card-header"><span>Karta 1 • Skany #1–#8 (1733; 1959)</span><span class="tag">Kodykologia / Elekcja 1733</span></div>
            <p><strong>Zakres:</strong> metryki mikrofilmu <code>110363</code> z 1959 r., nalepka okładkowa nr 14 (1733–1750), karta ochronna z rachunkiem (<code>49 zł 25 gr / 6 zł</code>) oraz <code>pag. 1–1v</code>. Elekcja wójta W. Pilaszkiewicza, 4 konsulów, 6 ławników, cechmistrzów i 3 wójtów przedmiejskich oraz proces Sczuckich przeciw P. Kępie (<code>50</code> plag).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 2 • Skany #9–#17 (1733–1734)</span><span class="tag">Dekrety / Ordynacja / Procesy</span></div>
            <p><strong>Zakres:</strong> <code>pag. 2–6</code>. Sprawa żony J. Smeleckiego i Michoła z Wyżnicy, dyspartyment ordynacki na słoninę, sadło i masło (1734), taksa kontusza S. Grasia (<code>11 zł / 5 zł</code>), wizja studni przy winiarni (dziegieć), grabież pierzyny Chodajowskiego (<code>24 zł</code>) oraz wyrok w sporze Pilaszkiewiczów i Wilgockiego z F. Wietrzyckim i W. Rejkiem (podpis Jana Borzęckiego Adm.).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 3 • Skany #17–#21 (1733)</span><span class="tag">Cech szewski / Urzędów</span></div>
            <p><strong>Zakres:</strong> <code>pag. 6–8</code>. Proces jarmarczny szewca urzędowskiego Matyasza Kapalskiego przeciw braciom Sołoniakom, A. Szulcińskiemu i Sz. Dudkowi (3 zeznania świadków, grzywny i 3 dni więzienia) oraz komplanacja o wianek cebuli między Szymonem Dudkowiczem a Kazimierzem Ambrozkiem z Urzędowa na <code>3 zł 15 gr</code>.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 4 • Skany #22–#25 (1733–1734)</span><span class="tag">Apelacja / Kradzież / Kontumacja</span></div>
            <p><strong>Zakres:</strong> <code>pag. 8v–10</code>. Proces A. Piotrowczyka ze S. Kiliankiem z apelacją do ekonoma S. Wierzbowskiego, zwrot <code>7</code> chust M. Przepadowi z Budzynia i A. Sołoniakowi od G. Kępy, sekwestr w sprawie K. Wysockiego, kara dla K. Barankowicza za zniewagę strzelców leśnych oraz dylacja w sporze M. Okunia z M. Grymutą.</p>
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
        "AP Lublin • Zespół 35/40/0 • Sygn. 35/40/0/1/28 (dawna sygn. 12 / mikr. 110361) [1708–1768]",
        "AP Lublin • Zespół 35/40/0 • Sygn. 35/40/0/1/30 (dawna sygn. 14 / mikr. 110363) [1733–1752]"
    )
    .replace(
        "Akta Miasta Kraśnika – Liber Electionum Miasta Kraśnika (J28)",
        "Akta Miasta Kraśnika – Dekreta, Manifesta, Wizje i Regestra (J30)"
    )
    .replace(
        "Liber electionum miasta Kraśnika (1708–1768) • Partie 1–10 (100% woluminu • skany 1–237 z 237) • Sygn. 35/40/0/1/28",
        "[Księga ogólna burmistrzowsko-radziecka] / Dekreta, Manifesta, Wizje, Regestra i Symplowe (1733–1752) • Partia 1 (skany 1–25 z 176) • Sygn. 35/40/0/1/30"
    )
    .replace(
        "Rozdziały I–XL (Kompletna Monografia)",
        "Rozdziały I–IV (Partia 1)"
    )
    .replace(
        "Karty 1–40 (Pełna Synteza)",
        "Karty 1–4 (Partia 1)"
    )
    .replace(
        "Postęp Indeksacji Jednostki 27",
        "Postęp Indeksacji Jednostki 30"
    )
    .replace(
        "Partie 1–10: 237 / 237 skanów (100% woluminu: metryki, oprawa, fol. 1r–119v) • AP Lublin • AP Lublin",
        "Partia 1: 25 / 176 skanów (metryki, oprawa, pag. 1–10) • AP Lublin"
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
