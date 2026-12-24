#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 12 Jednostki 29 (skany #1-#300 z 318) — Generator krasnik_j29_kompendium_calosc.html
w pełnej zgodności z kanonem UI/DOM J40.
"""
import json

with open('/home/ubuntu/workspace/Gen/main_data_j29_part12.json', encoding='utf-8') as f:
    main_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/gen_data_j29_part12.json', encoding='utf-8') as f:
    gen_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/generate_j28_html_part10_authentic.py', encoding='utf-8') as f:
    j28_src = f.read()

ns = {}
exec(j28_src[:j28_src.index("monograph_html = '''")].replace("main_data_j28_part10.json", "main_data_j29_part12.json").replace("gen_data_j28_part10.json", "gen_data_j29_part12.json"), ns)
head_part = ns['head_part'].replace(
    "Jednostka 28 – Liber Electionum Miasta Kraśnika (1708–1768)",
    "Jednostka 29 – Protokół Donacji i Rezygnacji Miasta Kraśnika (1709–1749)"
)

with open('/home/ubuntu/workspace/Gen/generate_j29_html_part1_authentic.py', encoding='utf-8') as f:
    j29_p1_src = f.read()
with open('/home/ubuntu/workspace/Gen/generate_j29_html_part2_authentic.py', encoding='utf-8') as f:
    j29_p2_src = f.read()
with open('/home/ubuntu/workspace/Gen/generate_j29_html_part3_authentic.py', encoding='utf-8') as f:
    j29_p3_src = f.read()
with open('/home/ubuntu/workspace/Gen/generate_j29_html_part4_authentic.py', encoding='utf-8') as f:
    j29_p4_src = f.read()
with open('/home/ubuntu/workspace/Gen/generate_j29_html_part5_authentic.py', encoding='utf-8') as f:
    j29_p5_src = f.read()
with open('/home/ubuntu/workspace/Gen/generate_j29_html_part6_authentic.py', encoding='utf-8') as f:
    j29_p6_src = f.read()
with open('/home/ubuntu/workspace/Gen/generate_j29_html_part7_authentic.py', encoding='utf-8') as f:
    j29_p7_src = f.read()
with open('/home/ubuntu/workspace/Gen/generate_j29_html_part8_authentic.py', encoding='utf-8') as f:
    j29_p8_src = f.read()
with open('/home/ubuntu/workspace/Gen/generate_j29_html_part9_authentic.py', encoding='utf-8') as f:
    j29_p9_src = f.read()
with open('/home/ubuntu/workspace/Gen/generate_j29_html_part10_authentic.py', encoding='utf-8') as f:
    j29_p10_src = f.read()
with open('/home/ubuntu/workspace/Gen/generate_j29_html_part11_authentic.py', encoding='utf-8') as f:
    j29_p11_src = f.read()

ns_p1, ns_p2, ns_p3, ns_p4, ns_p5, ns_p6, ns_p7, ns_p8, ns_p9, ns_p10, ns_p11 = {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}
exec(j29_p1_src[j29_p1_src.index("\nmonograph_html = '''"):j29_p1_src.index("\nmain_data_json = json.dumps")], ns_p1)
exec(j29_p2_src[j29_p2_src.index("\nmonograph_part2 = '''"):j29_p2_src.index("\nmonograph_html = monograph_part1")], ns_p2)
exec(j29_p3_src[j29_p3_src.index("\nmonograph_part3 = '''"):j29_p3_src.index("\nmonograph_html = monograph_prev")], ns_p3)
exec(j29_p4_src[j29_p4_src.index("\nmonograph_part4 = '''"):j29_p4_src.index("\nmonograph_html = monograph_prev")], ns_p4)
exec(j29_p5_src[j29_p5_src.index("\nmonograph_part5 = '''"):j29_p5_src.index("\nmonograph_html = monograph_prev")], ns_p5)
exec(j29_p6_src[j29_p6_src.index("\nmonograph_part6 = '''"):j29_p6_src.index("\nmonograph_html = monograph_prev")], ns_p6)
exec(j29_p7_src[j29_p7_src.index("\nmonograph_part7 = '''"):j29_p7_src.index("\nmonograph_html = monograph_prev")], ns_p7)
exec(j29_p8_src[j29_p8_src.index("\nmonograph_part8 = '''"):j29_p8_src.index("\nmonograph_html = monograph_prev")], ns_p8)
exec(j29_p9_src[j29_p9_src.index("\nmonograph_part9 = '''"):j29_p9_src.index("\nmonograph_html = monograph_prev")], ns_p9)
exec(j29_p10_src[j29_p10_src.index("\nmonograph_part10 = '''"):j29_p10_src.index("\nmonograph_html = monograph_prev")], ns_p10)
exec(j29_p11_src[j29_p11_src.index("\nmonograph_part11 = '''"):j29_p11_src.index("\nmonograph_html = monograph_prev")], ns_p11)

monograph_prev = (
    ns_p1['monograph_html']
    + ns_p2['monograph_part2']
    + ns_p3['monograph_part3']
    + ns_p4['monograph_part4']
    + ns_p5['monograph_part5']
    + ns_p6['monograph_part6']
    + ns_p7['monograph_part7']
    + ns_p8['monograph_part8']
    + ns_p9['monograph_part9']
    + ns_p10['monograph_part10']
    + ns_p11['monograph_part11']
)
analytics_prev = (
    ns_p1['analytics_html']
    + ns_p2['analytics_part2']
    + ns_p3['analytics_part3']
    + ns_p4['analytics_part4']
    + ns_p5['analytics_part5']
    + ns_p6['analytics_part6']
    + ns_p7['analytics_part7']
    + ns_p8['analytics_part8']
    + ns_p9['analytics_part9']
    + ns_p10['analytics_part10']
    + ns_p11['analytics_part11']
)

monograph_part12 = '''
        <article id="rozdzial-45" class="chapter-card">
          <h3>Rozdział XLV. Zakończenie dekretu z 3 II 1744 r., elekcja magistratu oraz fundacja Steca (#276–#281)</h3>
          <p>Na <code>fol. 134r–134v</code> (#276–#277) komisja w składzie <strong>ks. Michała Runczewskiego [?]</strong>, <strong>Jacka Hondzyńskiego</strong>, <strong>Jakuba Piotrowskiego</strong> oraz proboszcza <strong>ks. Tomasza Banaszowskiego</strong> uwolniła chorego umysłowo <strong>Herszka Ożyjowicza</strong> od kary, oddając go pod pilny dozór <strong>Kahału Kraśnickiego</strong>, oraz przekazała ordynatowi skargi proboszcza na Żydów i pretensje dziesięcinne. Wpisano też pełną elekcję magistratu z <strong>25 kwietnia 1744 r.</strong> (#278): burmistrzowie <strong>Franciszek Potokowicz</strong>, <strong>Antoni Jerzykowski</strong>, <strong>Grzegorz Pilaszkiewicz</strong> i <strong>Mikołaj Biegaj</strong>, wójt <strong>Szymon Marszałek</strong> oraz deputat <strong>Szymon Frankiewicz</strong>.</p>
          <p>Ponadto na podstawie zeznań sędziwych świadków ustalono genealogię rodu <strong>Starobratów</strong> na Zarzeczu (#279), a gumienny z Wilkołaza <strong>Wojciech Stec</strong> ufundował <code>100 zł</code> dla Bractwa Różańcowego na wieczystą Mszę św. (<code>2 zł</code> rocznie) i światło brackie (#280–#281).</p>
        </article>
        <article id="rozdzial-46" class="chapter-card">
          <h3>Rozdział XLVI. Oblaty ordynackie, kupno sukna i sprzedaż ogrodu Foxowskiego (1744, #282–#286)</h3>
          <p>Karty <code>fol. 137r–139r</code> (#282–#286) zawierają oblatę listu łowczego koronnego <strong>Michała Zamoyskiego</strong> z <strong>20 maja 1730 r.</strong> do <strong>Jana Jeziorkowskiego</strong> (aprobowanego <strong>23 VIII 1744 r.</strong> przez <strong>Tomasza Zamoyskiego</strong>), zakazującego <strong>Mośkowi Maryanczynemu</strong> zabudowy w tyle domów <em>Pinkwasowych</em> i <em>Ficowych</em> (#282), oraz ekstrakt sprzedaży placu w ul. Lubelskiej przez <strong>Nosyna Moskowicza</strong> <strong>Abramowi Moskowiczowi</strong> za <code>210 złp</code> (#282–#283).</p>
          <p>Wpisano również kwit sukienniczy <strong>Stanisława Wybranowskiego</strong> u <strong>Aronia Lewkowicza</strong> na <code>98 zł 15 gr</code> (23 IX 1743), zapis <code>60 zł</code> na chorągiew bracką przez <strong>Annę Banaszkową</strong> (#284) oraz sprzedaż chałupy i ogrodu <em>Foxowskiego</em> przez <strong>Nausela Leyzorowicza</strong> <strong>Michałowi</strong> i <strong>Zuzannie Dąbrowskim</strong> za <code>150 złp</code> (#285–#286).</p>
        </article>
        <article id="rozdzial-47" class="chapter-card">
          <h3>Rozdział XLVII. Sprawy majątkowe z 1745 r.: niwka Truskawińska, długi Strzałkowskich i Kondupowie (#286–#293)</h3>
          <p>W <strong>1745 r.</strong> (<code>fol. 139r–142v</code>, #286–#293) rozstrzygnięto spór o niwkę <em>Truskawińską</em> na Podlesiu między <strong>Maciejem</strong> i <strong>Maryanną Wilczyńskimi</strong> a <strong>Agnieszką Truskawiną</strong> i <strong>Wojciechem Busiem [?]</strong> (dopłata <code>2 zł 3 gr 2 szel.</code>, #286–#287), dzieci <strong>Strzałkowskich</strong> zrzekły się zadłużonej chałupy na rzecz Bractwa Różańcowego (#287–#288), a burmistrz <strong>Mikołaj Biegaj</strong> jako opiekun sprzedał domek po zmarłych <strong>Benedykcie</strong> i <strong>Maryannie Strzałkowskich</strong> <strong>Marcinowi Morelowi</strong> za <code>120 zł</code> (#289–#290).</p>
          <p>Odnotowano ponadto sprzedaż chałupy <strong>Marcina Ćwieki [?]</strong> na Podlesiu (#288–#289), sprzedaż ćwierci <em>Kondupowskiej</em> na Zarzeczu przez wdowę <strong>Maryannę Kondupową</strong> za <code>40 złp</code> (#291), domek przy dawnej Łaźni Żydowskiej za <code>60 złp</code> (#292), kwaterę <strong>Bartłomieja Zdyba</strong> (#292–#293) oraz oblatę karty z 1736 r. na górę <em>Polakowską [?]</em> dla <strong>Stanisława Kidacza</strong> za <code>6 zł</code> (#293).</p>
        </article>
        <article id="rozdzial-48" class="chapter-card">
          <h3>Rozdział XLVIII. Dział spadkowy Jayczyków, kompromis hebrajski z 1746 r. i akta miejskie (#294–#300)</h3>
          <p>Karty z <strong>1746 r.</strong> (<code>fol. 143r–146r</code>, #294–#300) otwiera niezwykle szczegółowy dział spadkowy braci <strong>Marcina</strong> i <strong>Jędrzeja Jayczyków</strong> po ojcu <strong>Antonim</strong> (#294–#295), obejmujący grunty (ćwierć siedziana i <em>Smokowska</em>), woły, źrebca, klacz, pług, radło, kosę sieczkową ze stalnicą, sierpy, beczki kapustne i spłatę <code>20 zł</code> dla siostry <strong>Apolonii</strong>.</p>
          <p>Ponadto <strong>Stanisław Kilianek</strong> sprzedał sznur na Rzeczycy za <code>26 złp</code> (#296), <strong>Manelis Abramowicz</strong> sprzedał zięciowi <strong>Eliaszowi Herckowiczowi</strong> chałupkę przy furtce za <code>100 złp</code> (#297–#298), a rabin <strong>Lewko z Lublina</strong>, <strong>Icko Ożyjowicz</strong> i syndyk <strong>Szymon Herszkowicz</strong> rozstrzygnęli kompromisem z <strong>9 marca 1746 r.</strong> spór <strong>Berka Markowicza</strong> z <strong>Mośkiem Lewkowiczem</strong> o <code>850 zł</code> (z podpisami hebrajskimi u dołu karty, #298). Partię zamykają sprzedaże ogrodu <em>Cząstkowiczowskiego</em> (<code>46 złp</code>, #299), ćwierci na Piasku przez pannę <strong>Jadwigę Tokarzównę</strong> (<code>60 złp</code>, #299–#300) oraz początek sprzedaży placów <em>Kondrowskiego</em> i <em>Muszyńskiego</em> (#300).</p>
        </article>'''

analytics_part12 = '''
        <div class="card">
            <div class="card-header"><span>Karta 45 • Skany #276–#281 (1744)</span><span class="tag">Elekcja &amp; Fundacja Steca</span></div>
            <p><strong>Zakres:</strong> <code>fol. 134r–136v</code>. Uwolnienie H. Ożyjowicza pod dozór Kahału (#276–#277), pełna elekcja magistratu z 25 IV 1744 r. (#278), genealogia Starobratów (#279) oraz fundacja <code>100 zł</code> gumiennego W. Steca z Wilkołaza (#280–#281).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 46 • Skany #282–#286 (1730–1744)</span><span class="tag">Oblaty &amp; Sukno</span></div>
            <p><strong>Zakres:</strong> <code>fol. 137r–139r</code>. Zakaz zabudowy M. Zamoyskiego (1730/1744, #282), plac w ul. Lubelskiej za <code>210 złp</code> (#283), kwit sukienniczy S. Wybranowskiego (<code>98 zł 15 gr</code>) i zapis A. Banaszkowej (<code>60 zł</code>, #284) oraz ogród <em>Foxowski</em> za <code>150 złp</code> (#285).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 47 • Skany #286–#293 (1745)</span><span class="tag">Akta opiekuńcze 1745</span></div>
            <p><strong>Zakres:</strong> <code>fol. 139r–142v</code>. Sprawa niwki <em>Truskawińskiej</em> (#286–#287), cesja chałupy Strzałkowskich Bractwu (#287–#288), sprzedaż opiekuńcza M. Biegaja za <code>120 zł</code> (#289–#290), ćwierć <em>Kondupowska</em> (<code>40 złp</code>, #291) i domek przy Łaźni Żydowskiej (<code>60 złp</code>, #292).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 48 • Skany #294–#300 (1746)</span><span class="tag">Dział Jayczyków &amp; Kompromis</span></div>
            <p><strong>Zakres:</strong> <code>fol. 143r–146r</code>. Dział spadkowy braci Jayczyków (#294–#295), kompromis hebrajski z 9 III 1746 r. na <code>850 zł</code> z podpisami hebrajskimi (#298), ogród <em>Cząstkowiczowski</em> (<code>46 złp</code>, #299) i ćwierć na Piasku za <code>60 złp</code> (#300).</p>
        </div>'''

monograph_html = monograph_prev + monograph_part12
analytics_html = analytics_prev + analytics_part12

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
        "[Księga wieczysta wójtowsko-ławnicza] / Protokół Donacji i Rezygnacji (1709–1749) • Partie 1–12 (skany 1–300 z 318) • Sygn. 35/40/0/1/29"
    )
    .replace(
        "Rozdziały I–XL (Kompletna Monografia)",
        "Rozdziały I–XLVIII (Partie 1–12)"
    )
    .replace(
        "Karty 1–40 (Pełna Synteza)",
        "Karty 1–48 (Partie 1–12)"
    )
    .replace(
        "Postęp Indeksacji Jednostki 27",
        "Postęp Indeksacji Jednostki 29"
    )
    .replace(
        "Partie 1–10: 237 / 237 skanów (100% woluminu: metryki, oprawa, fol. 1r–119v) • AP Lublin • AP Lublin",
        "Partie 1–12: 300 / 318 skanów (metryki, oprawa, fol. 1r–146r) • AP Lublin"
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
