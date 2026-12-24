#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 3 Jednostki 29 (skany #1-#75 z 318) — Generator krasnik_j29_kompendium_calosc.html
w pełnej zgodności z kanonem UI/DOM J40.
"""
import json

with open('/home/ubuntu/workspace/Gen/main_data_j29_part3.json', encoding='utf-8') as f:
    main_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/gen_data_j29_part3.json', encoding='utf-8') as f:
    gen_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/generate_j28_html_part10_authentic.py', encoding='utf-8') as f:
    j28_src = f.read()

ns = {}
exec(j28_src[:j28_src.index("monograph_html = '''")].replace("main_data_j28_part10.json", "main_data_j29_part3.json").replace("gen_data_j28_part10.json", "gen_data_j29_part3.json"), ns)
head_part = ns['head_part'].replace(
    "Jednostka 28 – Liber Electionum Miasta Kraśnika (1708–1768)",
    "Jednostka 29 – Protokół Donacji i Rezygnacji Miasta Kraśnika (1709–1749)"
)

with open('/home/ubuntu/workspace/Gen/generate_j29_html_part2_authentic.py', encoding='utf-8') as f:
    j29_p2_src = f.read()

ns_p2 = {}
# Zdobądź monograph_part1 i analytics_part1 z part1 oraz part2
with open('/home/ubuntu/workspace/Gen/generate_j29_html_part1_authentic.py', encoding='utf-8') as f:
    j29_p1_src = f.read()
ns_p1 = {}
exec(j29_p1_src[j29_p1_src.index("\nmonograph_html = '''"):j29_p1_src.index("\nmain_data_json = json.dumps")], ns_p1)
exec(j29_p2_src[j29_p2_src.index("\nmonograph_part2 = '''"):j29_p2_src.index("\nmonograph_html = monograph_part1")], ns_p2)

monograph_prev = ns_p1['monograph_html'] + ns_p2['monograph_part2']
analytics_prev = ns_p1['analytics_html'] + ns_p2['analytics_part2']

monograph_part3 = '''
        <article id="rozdzial-9" class="chapter-card">
          <h3>Rozdział IX. Spory o fanty i składki, cennik 1718 r. oraz fundacja Jana Kozaka (#51–#56)</h3>
          <p>Na <code>fol. 23v–26r</code> (#51–#56) zapisano serię spraw z lat <strong>1717–1718</strong> przeciwko burmistrzowi <strong>Maciejowi Kolęskiemu</strong> o zwrot fantów (kożuszków, siekier, sukman i poduszek) pobranych na składki miejskie (#51–#52), a także <em>Dispartyment pieniędzy szaflarskich</em> z klucza kraśnickiego na sumę <code>800 zł</code> (Kraśnik <code>240 zł</code>, Stróża <code>200 zł</code>, Wilkołaz <code>200 zł</code>, Sulinów <code>160 zł</code>, Wyżnica <code>120 zł</code>, Ponikwy <code>60 zł</code>) i cennik zbóż z niedzieli śródpostnej <strong>1718 r.</strong> (#53).</p>
          <p>Szczególną wartość źródłową ma fundacja wyderkafowa sławetnego <strong>Jana Kozaka</strong> i jego żony <strong>Jadwigi</strong> na rzecz Bractwa Różańcowego przy Kościele Farnym Kraśnickim z <code>fol. 25r</code> (#54) o kapitale <code>90 zł</code> zabezpieczonym na domu Żyda <strong>Icka Moszkowica</strong> (z oryginalnym podpisem w języku hebrajskim u dołu karty). Na <code>fol. 25v</code> (#55) <strong>Jan Sędzik</strong> został skazany za napad na drodze na <strong>Stanisława Żółtowskiego</strong> (<code>96 zł 20 gr</code> do zwrotu oraz 2 tygodnie więzienia).</p>
        </article>
        <article id="rozdzial-10" class="chapter-card">
          <h3>Rozdział X. Waga kotłów gorzałczanych arendy wilkołaskiej, taksy i komplanacje z 1718 r. (#57–#63)</h3>
          <p>Na <code>fol. 26v–29v</code> (#57–#63) odnotowano sprzedaż winiarni przez <strong>Michała Żmiendzę</strong> Żydowi <strong>Ickowi Dawidowicowi</strong> za <code>130 zł</code> (#58–#59), a następnie unikatowy inwentarz techniczny z <strong>24 sierpnia 1718 r.</strong> w Ratuszu Kraśnickim: urzędowe ważenie czterech kotłów gorzałczanych z pokrywami i rurami oraz kotła piwnego z arendy wilkołaskiej, wykazujące łącznie <code>236 [lub 296]</code> funtów czystej miedzi i <code>19</code> funtów ołowiu (#59–#60).</p>
          <p>W dalszych wpisach z końca 1718 r. (#60–#63) znajdują się obdukcje ciężkich ran <strong>Marcina</strong> i <strong>Mikołaja Błaszczyków</strong> ze Stróży (#60–#61), taksa trzech wieprzów wdowy <strong>Matyjaszowej Kolakowej</strong> (<code>45 zł</code>, #61), komplanacja <strong>Icka Herszkowica</strong> z <strong>Janem Pietką</strong> i <strong>Marcinem Białym</strong> (#61–#62) oraz wpis kopii uniwersału <strong>Tomasza Józefa Zamoyskiego</strong> z 16 II 1716 r. (#62–#63).</p>
        </article>
        <article id="rozdzial-11" class="chapter-card">
          <h3>Rozdział XI. Procesy kryminalne z 13 I 1719 r.: sprawa Agnieszki Zarzeckiej i Macieja Rutkowskiego (#64–#67)</h3>
          <p>Początek roku <strong>1719</strong> (<code>fol. 30r–31v</code>, #64–#67) przyniósł dwa wstrząsające procesy kryminalne przed Sądem Komisarskim. W sprawie z <strong>13 stycznia 1719 r.</strong> (#64–#65) oskarżono zbiegłą z więzienia mężatkę <strong>Agnieszkę Zarzecką</strong> o zajście w ciążę z Żydem <strong>Felixem Berkiem</strong> i pochowanie dziecka na mogiłkach żydowskich. Za niedbalstwo i brak straży wójt <strong>Adam Potokowicz</strong> i burmistrz <strong>Matyjasz Rożyński</strong> zostali skazani na <code>12</code> niedziel wieży i wysokie grzywny, majątek zbiegłych skonfiskowano, a sługę miejskiego skazano na <code>50</code> plag w Rynku.</p>
          <p>W drugim procesie (#65–#66) wuj małoletnich Pilaszkiewiczów <strong>Kazimierz Jaśmiński</strong> oskarżył <strong>Macieja Rutkowskiego</strong> o śmiertelne postrzelenie żony <strong>Anny</strong> z fuzji (gdy szykował broń na zająca/wilki) i romans z kucharką. Po przysiędze oczyszczającej o braku złego zamiaru sąd złagodził karę do tygodnia wieży, <code>15</code> grzywien dla Bractwa i <code>50</code> grzywien na naprawę murów miejskich (#66). Serię uzupełniają dekrety komisarzy <strong>Samuela Wierzbowskiego</strong> i <strong>Jana Żochowskiego</strong> (#67–#68).</p>
        </article>
        <article id="rozdzial-12" class="chapter-card">
          <h3>Rozdział XII. Sprawy obyczajowe, protestacje i spory gospodarcze z początku 1719 r. (#68–#75)</h3>
          <p>Na <code>fol. 32r–35v</code> (#68–#75) po sprzedaży chałupy za Bramą Lubelską przez <strong>Stanisława Kaczanowskiego</strong> dla <strong>Szymona Jankowica</strong> za <code>70 zł</code> (#68–#69) rozpatrywano sprawę obyczajową czeladnika winiarskiego <strong>Stanisława Gałasy</strong> przeciwko służącej <strong>Teresie Polakównie</strong> u Pana <strong>Kazimierza Pikuły</strong> (<code>30</code> grzywien wianego i <code>10</code> dni wieży, poręczone przez <strong>Tomasza Śmigielskiego</strong> i <strong>Jana Dudzika</strong>, #69–#71).</p>
          <p>Ostatnie karty Partii 3 dokumentują manifestacje odbywania kary wieży przez wójta Potokowicza i burmistrza Kolęskiego (#70), zeznania w sporze <strong>Stanisława Biegaja</strong> z <strong>Stanisławem Wiatrakiem</strong> o okrzyczenie złodziejem soli (#72–#73), wykaz długów pośmiertnych po <strong>Janie Smoku</strong> spłaconych przez zięcia <strong>Tomasza Tokarza</strong> (#74) oraz wyrok sądu radzieckiego w sporze burmistrza <strong>Kazimierza Soleckiego</strong> z <strong>Janem Piechą</strong> o nakłady na zasiew pszenicy i tatarki (#74–#75).</p>
        </article>'''

analytics_part3 = '''
        <div class="card">
            <div class="card-header"><span>Karta 9 • Skany #51–#56 (1717–1718)</span><span class="tag">Szaflarskie / Fundacja</span></div>
            <p><strong>Zakres:</strong> <code>fol. 23v–26r</code>. Sześć dekretów przeciw burmistrzowi M. Kolęskiemu, dyspartyment pieniędzy szaflarskich (<code>800 zł</code>), cennik zbóż 1718 r., fundacja wyderkafowa <code>90 zł</code> Jana Kozaka z podpisem hebrajskim Icka Moszkowica (#54) oraz wyrok za rabunek przeciw Janowi Sędzikowi (<code>96 zł 20 gr</code>).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 10 • Skany #57–#63 (1716–1718)</span><span class="tag">Waga kotłów / Rany</span></div>
            <p><strong>Zakres:</strong> <code>fol. 26v–29v</code>. Sprzedaż winiarni Żmiendzów za <code>130 zł</code> (#58–#59), unikatowe ważenie 4 kotłów gorzałczanych i kotła piwnego arendy wilkołaskiej (<code>236/296</code> funtów miedzi, #59–#60), obdukcje ran Błaszczyków ze Stróży oraz taksa wieprzów wdowy Kolakowej.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 11 • Skany #64–#68 (1719)</span><span class="tag">Procesy kryminalne</span></div>
            <p><strong>Zakres:</strong> <code>fol. 30r–32r</code>. Sprawa kryminalna zbiegłej Agnieszki Zarzeckiej i Żyda Felixa Berka (12 niedziel wieży dla wójta A. Potokowicza i burmistrza M. Rożyńskiego, 50 plag dla sługi miejskiego, #64–#65) oraz proces Macieja Rutkowskiego o śmiertelne postrzelenie żony z fuzji (#65–#66).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 12 • Skany #69–#75 (1719)</span><span class="tag">Sprawa Gałasy / Zasiew</span></div>
            <p><strong>Zakres:</strong> <code>fol. 32v–35v</code>. Sprawa obyczajowa Stanisława Gałasy i Teresy Polakówny (#69–#71), komplanacja Biegaja z Wiatrakiem o sól (#72–#73), rozliczenie kontrybucji saskiej i długów po Janie Smoku (#74) oraz spór burmistrza K. Soleckiego z Janem Piechą o zasiew roli (#74–#75).</p>
        </div>'''

monograph_html = monograph_prev + monograph_part3
analytics_html = analytics_prev + analytics_part3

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
        "AP Lublin • Zespół 35/40/0 • Sygn. 35/40/0/1/29 (dawna sygn. 13 / mikr. 110362) [1709–1749]"
    )
    .replace(
        "Akta Miasta Kraśnika – Liber Electionum Miasta Kraśnika (J28)",
        "Akta Miasta Kraśnika – Protokół Donacji i Rezygnacji (J29)"
    )
    .replace(
        "Liber electionum miasta Kraśnika (1708–1768) • Partie 1–10 (100% woluminu • skany 1–237 z 237) • Sygn. 35/40/0/1/28",
        "[Księga wieczysta wójtowsko-ławnicza] / Protokół Donacji i Rezygnacji (1709–1749) • Partie 1–3 (skany 1–75 z 318) • Sygn. 35/40/0/1/29"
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
        "Postęp Indeksacji Jednostki 29"
    )
    .replace(
        "Partie 1–10: 237 / 237 skanów (100% woluminu: metryki, oprawa, fol. 1r–119v) • AP Lublin • AP Lublin",
        "Partie 1–3: 75 / 318 skanów (metryki, oprawa, fol. 1r–35v) • AP Lublin"
    )
    .replace(
        "krasnik_j28_slownik_genealogiczny.csv",
        "krasnik_j29_slownik_genealogiczny.csv"
    )
    .replace(
        "Jednostki 28",
        "Jednostki 29"
    )
    .replace(
        "jednostka/6990228",
        "jednostka/6990239"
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

output_path = '/home/ubuntu/workspace/Gen/krasnik_j29_kompendium_calosc.html'
with open(output_path, 'w', encoding='utf-8') as f:
    f.write(html_out)

print(f"Generated {output_path} successfully ({len(html_out)} bytes).")
