#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 3 Jednostki 30 (skany #1-#75 z 176) — Generator krasnik_j30_kompendium_calosc.html
w pełnej zgodności z kanonem UI/DOM J40.
"""
import json

with open('/home/ubuntu/workspace/Gen/main_data_j30_part3.json', encoding='utf-8') as f:
    main_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/gen_data_j30_part3.json', encoding='utf-8') as f:
    gen_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/generate_j30_html_part2_authentic.py', encoding='utf-8') as f:
    j30_p2_src = f.read()

with open('/home/ubuntu/workspace/Gen/generate_j30_html_part1_authentic.py', encoding='utf-8') as f:
    j30_p1_src = f.read()

with open('/home/ubuntu/workspace/Gen/generate_j28_html_part10_authentic.py', encoding='utf-8') as f:
    j28_src = f.read()

ns = {}
exec(
    j28_src[:j28_src.index("monograph_html = '''")]
    .replace("main_data_j28_part10.json", "main_data_j30_part3.json")
    .replace("gen_data_j28_part10.json", "gen_data_j30_part3.json"),
    ns
)
head_part = ns['head_part'].replace(
    "Jednostka 28 – Liber Electionum Miasta Kraśnika (1708–1768)",
    "Jednostka 30 – Dekreta, Manifesta, Wizje i Regestra Miasta Kraśnika (1733–1752)"
)

mono_p1 = j30_p1_src[j30_p1_src.index("monograph_html = '''") + len("monograph_html = '''"):j30_p1_src.index("'''\n\nanalytics_html")]
anal_p1 = j30_p1_src[j30_p1_src.index("analytics_html = '''") + len("analytics_html = '''"):j30_p1_src.index("'''\n\nmain_data_json")]

mono_p2 = j30_p2_src[j30_p2_src.index("monograph_p2 = '''") + len("monograph_p2 = '''"):j30_p2_src.index("'''\n\nanalytics_p2")]
anal_p2 = j30_p2_src[j30_p2_src.index("analytics_p2 = '''") + len("analytics_p2 = '''"):j30_p2_src.index("'''\n\nmonograph_html")]

monograph_p3 = '''
        <article id="rozdzial-9" class="chapter-card">
          <h3>Rozdział IX. Sprawa Bartoszka z Chodejowską oraz Kopia Punktów Komisji Klasztornej z 1734 r. (#51–#58)</h3>
          <p>Na <code>pag. 22v–25</code> (#51–#56) rozpatrzono głośny konflikt podczas szarwarku drogowego z sierpnia <strong>1734 r.</strong> między wójtem przedmiejskim <strong>Sebastianem Bartoszkiem</strong> i szafarzami a <strong>Janową (Barbarą) Chodejowską (Hordyjowską)</strong>, która rzucała kamieniami w robotników kopiących ziemię pod jej gruntem, a wyciągnięta za nogę przez płot zraniła się sierpem w prawą rękę (#51–#53). Mimo prywatnej ugody na <code>6 zł</code> i ćwierć mąki chlebowej (#51) sąd zasądził od Bartoszka <code>14 zł</code> dla cyrulika oraz grzywny od szafarzy (#55–#56).</p>
          <p>Niezwykłą wartość ustrojowo-kościelną ma wpisana na <code>pag. 24–24v</code> (#54–#55) <em>Kopia Punktów</em> po komisji ks. <strong>Józefa Chmieleckiego</strong> w konwencie kraśnickim Kanoników Regularnych Lateraneńskich: zakazano wychodzenia ludzi klasztornych na miasto i wszczynania burd oraz wymuszania od synagogi nieuprawnionych podarunków, korzeni i miodów (poza proboszczem, przeorem i kaznodzieją), pod surową karą <code>120</code> grzywien i <code>6</code> niedziel kordegardy w zamku zamojskim. Na <code>pag. 25–26</code> (#56–#58) zapisano ponadto uchwałę <code>7</code> sympli po <code>46 zł 21 gr</code> (30 VIII 1734), kwitację <strong>Mośka Eliaszowicza</strong> na <code>173 zł 15 gr</code> po spaleniu karty w pożarze miasta, sprawę o krowę z ks. <strong>Mikołajem Tergulowiczem</strong> (#58) oraz wyrok na <strong>Matyasza Furmana</strong> za pijackie zakłócenie Mszy św. u Św. Ducha (#58).</p>
        </article>
        <article id="rozdzial-10" class="chapter-card">
          <h3>Rozdział X. Przełom roku 1734/1735: proces o koryto garbarskie i rabunek na drodze (#59–#62)</h3>
          <p>Na <code>pag. 26v–28</code> (#59–#62) dominują sprawy z końca <strong>1734 r.</strong> i wiosny <strong>1735 r.</strong>: zeznania w sporze <strong>Matyasza Frugi</strong> z <strong>Janem</strong> i <strong>Janową Chodejowskimi</strong> (#59), libertacja budowlana dla <strong>Stanisława Myśliwca</strong> na ogrodzie <em>Foxowskim</em> (#60), sprzedaż chałupki i sadku za Bramą Lubelską przez Chodejowskich dla <strong>Mośka Jakubowicza</strong> i <strong>Rywki Jankowiczówny</strong> za <code>65 zł</code> (#60) oraz pustego placu <em>Synkowiczowskiego</em> przez braci <strong>Gorajskich</strong> za <code>20 zł</code> (#61).</p>
          <p>Na <code>pag. 27v</code> (#61) <strong>Kisiel Lewkowicz</strong> złożył protestację przeciw <strong>Dawidowi Boruchowiczowi</strong> i <strong>Szmelowi</strong> za napad na drodze i zrabowanie konia, <code>10</code> serów i masła wiezionych dla Komisarza Pułku Nowotroieckiego. Z kolei na <code>pag. 27v–28</code> (#61–#62) sąd rozstrzygnął spór <strong>Michała Grymuty</strong> z <strong>Piotrem Potokowiczem</strong> o koryto garbarskie kupione od żony Grymuty za <code>14 zł</code> i parę trzewików, zabezpieczając warsztat dla dwójki nieletnich dzieci.</p>
        </article>
        <article id="rozdzial-11" class="chapter-card">
          <h3>Rozdział XI. Obrót nieruchomościami i ławkami w bóżnicy w 1735 r. (podpisy hebrajskie) (#63–#68)</h3>
          <p>Na <code>pag. 28v–31</code> (#63–#68) księga rejestruje intensywny obrót gruntami, placami pogorzeliskowymi i ławkami synagogalnymi w <strong>1735 r.</strong>: intromisję ogrodu <em>Borosiowskiego</em> dla <strong>Stanisława Sidackiego</strong> za <code>25 zł</code> (#63), ugodę i intromisję placu w Rynku (<code>6 × 17</code> łokci) między <strong>Jakubową Słomowiczową</strong> a zięciem <strong>Zaimwelem Lewkowiczem</strong> (<code>200 zł</code> i <code>35 zł</code>, z podpisem hebrajskim, #63–#64), a także sprawę <strong>Andrzeja Grzymałowskiego</strong> z Janowa z <strong>Mateuszem Koszykowiczem</strong> (#64–#65).</p>
          <p>Wyjątkową dokumentację kahału z własnoręcznymi podpisami hebrajskimi stanowią zapisy z października–grudnia 1735 r.: dług <code>340 zł</code> <strong>Mośka Rubinka</strong> u zięcia <strong>Leybusia Zymbłowicza</strong> na placu i sklepie murowanym (#66), sprzedaż dwóch ławek w męskiej i białogłowskiej szkole oraz połowy winiarni przez <strong>Szimela Keplowicza</strong> dla <strong>Zindla Zaimwelowicza</strong> (#67), odsprzedaż placu <code>8 × 24</code> łokci bratu <strong>Leybusiowi</strong> (#67), manifestacja syndyka <strong>Maiera Moskowicza</strong> przeciw <strong>Chai Pinkwasównie</strong> o kontrakt na plac w szkole (sztraf <code>100 zł</code>, #68) oraz sprzedaż placu <strong>Maryanny Boruchowej</strong> przy Bramie Lubelskiej za <code>800 zł</code> (#68).</p>
        </article>
        <article id="rozdzial-12" class="chapter-card">
          <h3>Rozdział XII. Pomiar placu z 1736 r. oraz wielki Regestr Sympli Miasta, Piasku i Zarzecza (#69–#75)</h3>
          <p>Na <code>pag. 31v</code> (#69) w lipcu <strong>1736 r.</strong> ekonom generalny Ordynacji Zamoyskiej <strong>Samuel Wierzbowski</strong>, miecznik żytomierski, nakazał i osobiście nadzorował urzędowy pomiar placu <em>Czopkowskiego</em> przy ul. Lubelskiej (<code>16 × 42 × 11</code> łokci), zakazując zacieśniania drogi zajazdowej.</p>
          <p>Następne karty <code>pag. 32–34v</code> (#70–#75) zajmuje kompletny, trójdzielny <strong>Regestr Składki Uchwalonej na Sympel</strong> (jedna sympla miejska wyliczona na <code>76 zł 27 gr</code>): kolejno dla <strong>Miasta Kraśnika z Podwalem</strong> (#70–#71, <code>55</code> podatników, suma zapisana <code>90 zł 18 gr</code>), <strong>Przedmieścia Piasek</strong> (#72–#73, <code>37</code> pozycji, suma dokładnie zbilansowana na <code>149 zł 12 gr</code>) oraz <strong>Przedmieścia Zarzecze</strong> (#74–#75, <code>40</code> podatników, suma zapisana <code>163 zł 12 gr</code>).</p>
        </article>'''

analytics_p3 = '''
        <div class="card">
            <div class="card-header"><span>Karta 9 • Skany #51–#58 (1734)</span><span class="tag">Komisja klasztorna / Szarwark</span></div>
            <p><strong>Zakres:</strong> <code>pag. 22v–26</code>. Śledztwo w sprawie skaleczenia J. Chodejowskiej przez S. Bartoszka (<code>14 zł</code> cyrulikowi), <strong>Kopia Punktów komisji ks. J. Chmieleckiego</strong> (zakaz podarunków od synagogi pod winą <code>120</code> grzywien), uchwała <code>7</code> sympli (<code>46 zł 21 gr</code>), kwitacja M. Eliaszowicza (<code>173 zł 15 gr</code>) i wyrok na M. Furmana.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 10 • Skany #59–#62 (1734–1735)</span><span class="tag">Pułk Nowotroiecki / Garbarnia</span></div>
            <p><strong>Zakres:</strong> <code>pag. 26v–28</code>. Libertacja S. Myśliwca, sprzedaż chałupki i placu za Bramą Lubelską (<code>65 zł</code> i <code>20 zł</code>) Mośkowi Jakubowiczowi, skarga Kisiela Lewkowicza na rabunek konia, <code>10</code> serów i masła dla Komisarza Pułku Nowotroieckiego oraz spór o koryto garbarskie M. Grymuty z P. Potokowiczem (<code>14 zł</code>).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 11 • Skany #63–#68 (1735)</span><span class="tag">Podpisy hebrajskie / Bóżnica</span></div>
            <p><strong>Zakres:</strong> <code>pag. 28v–31</code>. Ogród <em>Borosiowski</em> (<code>25 zł</code>), plac w Rynku Słomowiczów (<code>200 zł + 35 zł</code>), dług M. Rubinka (<code>340 zł</code> na sklepie murowanym), sprzedaż 2 ławek w bóżnicy i winiarni przez Sz. Keplowicza, manifest syndyka M. Moskowicza (<code>100 zł</code> sztrafu) oraz plac M. Boruchowej za <code>800 zł</code>.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 12 • Skany #69–#75 (1736)</span><span class="tag">Regestry Sympli (Miasto/Piasek/Zarzecze)</span></div>
            <p><strong>Zakres:</strong> <code>pag. 31v–34v</code>. Pomiar placu <em>Czopkowskiego</em> przez S. Wierzbowskiego oraz wielki <strong>Regestr Sympli</strong>: Miasto i Podwale (<code>90 zł 18 gr</code>), Przedmieście Piasek (<code>149 zł 12 gr</code> — bilans 100% zgodny) i Przedmieście Zarzecze (<code>163 zł 12 gr</code>).</p>
        </div>'''

monograph_html = mono_p1 + mono_p2 + monograph_p3
analytics_html = anal_p1 + anal_p2 + analytics_p3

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
        "[Księga ogólna burmistrzowsko-radziecka] / Dekreta, Manifesta, Wizje, Regestra i Symplowe (1733–1752) • Partie 1–3 (skany 1–75 z 176) • Sygn. 35/40/0/1/30"
    )
    .replace(
        "Rozdziały I–XL (Kompletna Monografia)",
        "Rozdziały I–XII (Partie 1–3)"
    )
    .replace(
        "Karty 1–40 (Pełna Synteza)",
        "Karty 1–12 (Partie 1–3)"
    )
    .replace(
        "Postęp Indeksacji Jednostki 27",
        "Postęp Indeksacji Jednostki 30"
    )
    .replace(
        "Partie 1–10: 237 / 237 skanów (100% woluminu: metryki, oprawa, fol. 1r–119v) • AP Lublin • AP Lublin",
        "Partie 1–3: 75 / 176 skanów (metryki, oprawa, pag. 1–34v) • AP Lublin"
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
