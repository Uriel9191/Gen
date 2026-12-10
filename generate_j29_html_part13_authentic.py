#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 13 (Finalna) Jednostki 29 (skany #1-#318 z 318 = 100% woluminu) —
Generator krasnik_j29_kompendium_calosc.html w pełnej zgodności z kanonem UI/DOM J40.
"""
import json

with open('/home/ubuntu/workspace/Gen/main_data_j29_part13.json', encoding='utf-8') as f:
    main_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/gen_data_j29_part13.json', encoding='utf-8') as f:
    gen_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/generate_j28_html_part10_authentic.py', encoding='utf-8') as f:
    j28_src = f.read()

ns = {}
exec(j28_src[:j28_src.index("monograph_html = '''")].replace("main_data_j28_part10.json", "main_data_j29_part13.json").replace("gen_data_j28_part10.json", "gen_data_j29_part13.json"), ns)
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
with open('/home/ubuntu/workspace/Gen/generate_j29_html_part12_authentic.py', encoding='utf-8') as f:
    j29_p12_src = f.read()

ns_p1, ns_p2, ns_p3, ns_p4, ns_p5, ns_p6, ns_p7, ns_p8, ns_p9, ns_p10, ns_p11, ns_p12 = {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}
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
exec(j29_p12_src[j29_p12_src.index("\nmonograph_part12 = '''"):j29_p12_src.index("\nmonograph_html = monograph_prev")], ns_p12)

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
    + ns_p12['monograph_part12']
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
    + ns_p12['analytics_part12']
)

monograph_part13 = '''
        <article id="rozdzial-49" class="chapter-card">
          <h3>Rozdział XLIX. Sprzedaż placów i ławek (1746), regestr podatkowy 1722–1725 oraz akta 1747 r. (#301–#303)</h3>
          <p>Na <code>fol. 146v–147v</code> (#301–#303) dokończono sprzedaż półtora placu (<em>Kondrowskiego</em> i <em>Muszyńskiego</em>) oraz <code>2</code> ławek w bóżnicy męskiej i białogłowskiej przez <strong>Paula Berkowicza</strong>, <strong>Jakuba Moskowicza</strong> i <strong>Moszka Abramowicza</strong> na rzecz <strong>Jakuba Manuszewicza [?]</strong> i <strong>Rechny [?]</strong> za <code>700 złp</code> (#301).</p>
          <p>Niezwykle cenny dla skarbowości miejskiej jest wpisany na <code>fol. 147r–147v</code> (#302–#303) <em>Regestr Składek Uchwalonych do Elekcyey w Roku 1722 y Pogłównego</em> z lat <strong>1722–1725</strong> (za prezydencji <strong>Szymona Frankiewicza</strong>, <strong>Jakuba Giżyńskiego</strong> i <strong>Adama Wilczyńskiego</strong>; szafarze <strong>Andrzej Ignikowicz [?]</strong>, <strong>Adam Głowacki</strong>, <strong>Antoni Mrozowski</strong>), wykazujący składki po <code>1003 zł 10 gr</code>, <code>602 zł</code> i <code>501 zł 20 gr</code> oraz pogłówne marcowe i wrześniowe w granicach <code>421–482 zł</code>. Poniżej dodano sprzedaż placu przez <strong>Antoniego Zanieskiego [?]</strong> dla <strong>Mośka Irskowicza [?]</strong> za <code>35 złp</code> (1747, #303).</p>
        </article>
        <article id="rozdzial-50" class="chapter-card">
          <h3>Rozdział L. Trzydziestoletnia seria oryginalnych kwitacji wyderkafowych Konwentu Kraśnickiego (1731–1762, #304–#310)</h3>
          <p>Karty <code>fol. 148r–151r</code> (#304–#310) stanowią wyjątkowy zespół oryginalnych, własnoręcznych kwitacji przeorów i proboszczów <strong>Konwentu Kraśnickiego Kanoników Regularnych Lateraneńskich</strong> z corocznego wyderkafu od zasądzonej przez Trybunał Koronny sumy <code>1025 złp</code> (<code>71 zł 22 gr 2 szel.</code> / <code>71 zł 25 gr 1 szel.</code> rocznie na Trzech Króli, w tym <code>14 zł</code> dla <strong>Bractwa Różańcowego</strong> / Imienia Jezus).</p>
          <p>Seria obejmuje aż <strong>31 lat</strong> (<strong>1731–1762</strong>) i zachowała autografy kolejnych proboszczów oraz zakonników: <strong>ks. Stanisława Ziemowskiego</strong> (1731), <strong>ks. Romana Lednickiego</strong> (1732), <strong>ks. Wojciecha Forzuńskiego [?]</strong> (1733), <strong>ks. Marcina Kraszyńskiego</strong> (1734), <strong>ks. Józefa Pałkowskiego</strong> (1735), <strong>ks. Melaniego Kordackiego</strong> (1736–1741, z cytowanym dekretem wizytacyjnym prałata generalnego <strong>ks. Patrycyusza Procewicza</strong> z 30 VI 1736 r.), <strong>ks. Tomasza Banaszowskiego</strong> (1742–1746), <strong>ks. Melaniego Malczewskiego</strong> (1747–1757) oraz <strong>ks. Bernarda Krzykowskiego</strong> (1760–1762).</p>
        </article>
        <article id="rozdzial-51" class="chapter-card">
          <h3>Rozdział LI. Ostatnie akta z 1749 r.: testament Katarzyny Radziwiłowej, rachunek pogrzebu i atestacja z 1827 r. (#311–#318)</h3>
          <p>Ostatnie karty właściwe księgi (<code>fol. 151v–153v</code>, #311–#315) dokumentują sprawy z <strong>1749 r.</strong>: testament chorej <strong>Katarzyny z Pilaszkiewiczów Radziwiłowej</strong> (#311–#312), sprzedaż jej niwki <em>Chmarowiczowskiej</em> na Podlesiu burmistrzowi <strong>Mikołajowi Biegajowi</strong> za <code>100 zł</code> (#313–#314) oraz przekazanie domku za Bramą Krakowską pasierbicy <strong>Joannie Kępinej</strong> i <strong>Jędrzejowi Kępie</strong> (#312), a także ostatni wpis sądowy w księdze — sprzedaż niwki <strong>Maryanny Rodzenkowej</strong> na Górach <strong>Szymonowi Brzozowskiemu [?]</strong> za <code>76 złp</code> (#314).</p>
          <p>Wyjątkowym zabytkiem historii obyczajowości jest szczegółowy rachunek pogrzebu <strong>Katarzyny Radziwiłowej</strong> podpisany przez przeora <strong>ks. Józefa Szymkowskiego</strong> (#315), bilansujący dokładnie sumę <code>70 zł</code> (m.in. <code>24 zł</code> za 120 Mszy św., <code>12 zł 20 gr</code> za światło, <code>5 zł</code> za trumnę, <code>6 zł 12 gr</code> za wykup spódniczki i <code>5 zł 24 gr</code> za obiad ubogim). Wolumin zamykają: atestacja Sądu Pokoju Powiatu Kraśnickiego z <strong>14 lipca 1827 r.</strong> podpisana przez sędziego <strong>Feliksa Dolinowskiego [?]</strong> (#316), wyklejka tylna (#317) oraz metryka mikrofilmu nr <code>110362</code> z <strong>12 IX 1959 r.</strong> (#318).</p>
        </article>
        <article id="rozdzial-52" class="chapter-card">
          <h3>Rozdział LII. Aneks Badawczy i Synteza Końcowa Woluminu J29 (100% — 318/318 skanów)</h3>
          <p>Pełna transkrypcja wszystkich <strong>318</strong> skanów (<code>fol. 1r–154r</code>, wraz z metrykami, oprawą i <code>1350</code> unikalnymi profilami osobowymi przy <code>0</code> duplikatów i <code>100%</code> pokrycia podmiotów) potwierdza, że <strong>Jednostka 29</strong> (<em>Protokół Donacji i Rezygnacji / Księga wieczysta wójtowsko-ławnicza nr 13</em>) stanowi centralne źródło do dziejów Kraśnika pierwszej połowy XVIII wieku, obejmujące akta sądowe i własnościowe z lat <strong>1709–1749</strong>, sumariusz przywilejów i wyderkafów od <strong>1468 i 1611 r.</strong>, regestry podatkowe z lat <strong>1722–1725</strong> oraz dopiski kwitacyjne sięgające <strong>1762 r.</strong> i atestację z <strong>1827 r.</strong></p>
          <p><strong>Kluczowe osiągnięcia badawcze J29:</strong> (1) odczytanie wielkich procesów kryminalnych i obyczajowych (zabójstwo J. Herszkowica 1713, sprawa krucyfiksowa z ekspertyzą wiedeńskiego lekarza J. B. Engiela 1744, dekret kominowy z 1738 r.); (2) udokumentowanie katastrofalnych pożarów Kraśnika z <strong>3 VI 1734 r.</strong> (spalenie 77 domów, fary i klasztoru) i <strong>1740 r.</strong>; (3) rekonstrukcja sieci majątkowej i wyderkafowej gminy żydowskiej wraz z oryginalnymi wpisami i dekretami rabinackimi w przekładzie i języku hebrajskim (#251, #298); oraz (4) wykazanie dubletyzacji klatek mikrofilmowych (#200, #239, #243, #246) dla pełnej wierności kodykologicznej.</p>
        </article>'''

analytics_part13 = '''
        <div class="card">
            <div class="card-header"><span>Karta 49 • Skany #301–#303 (1722–1747)</span><span class="tag">Regestr Składek 1722–1725</span></div>
            <p><strong>Zakres:</strong> <code>fol. 146v–147v</code>. Sprzedaż półtora placu i 2 ławek w bóżnicy J. Manuszewiczowi za <code>700 złp</code> (#301) oraz unikatowy regestr składek elekcyjnych (<code>1003 zł 10 gr</code>, <code>602 zł</code>) i pogłównego miasta Kraśnika z lat 1722–1725 (#302–#303).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 50 • Skany #304–#310 (1731–1762)</span><span class="tag">Kwitacje Konwentu 31 lat</span></div>
            <p><strong>Zakres:</strong> <code>fol. 148r–151r</code>. Bezprecedensowa seria oryginalnych, własnoręcznych kwitacji wyderkafowych proboszczów Konwentu Kraśnickiego z sumy <code>1025 złp</code> za lata 1731–1762 (<code>71 zł 22 gr 2 szel.</code> / <code>71 zł 25 gr 1 szel.</code> rocznie, autografy 8 zakonników i dekret P. Procewicza z 1736 r.).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 51 • Skany #311–#318 (1749 / 1827 / 1959)</span><span class="tag">Testament &amp; Atestacja 1827</span></div>
            <p><strong>Zakres:</strong> <code>fol. 151v–154r</code>, wyklejka i metryka końcowa. Testament K. Radziwiłowej (#311–#312), jej rachunek pogrzebowy na dokładnie <code>70 zł</code> podpisany przez przeora J. Szymkowskiego (#315), ostatni akt z 1749 r. (#314), atestacja Sądu Pokoju z 14 VII 1827 r. (#316) i metryka mikrofilmu <code>110362</code> (#318).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 52 • Synteza 100% Woluminu (318/318 skanów)</span><span class="tag">Ukończenie Jednostki 29</span></div>
            <p><strong>Podsumowanie J29:</strong> <code>318/318</code> skanów w pełnej transkrypcji dyplomatycznej, <code>1350</code> unikalnych profili osobowych (Wariant 2: 0 duplikatów, 100% pokrycia podmiotów), <code>52</code> rozdziały monografii oraz <code>52</code> karty analityczne w pełnej zgodności ze standardem J40.</p>
        </div>'''

monograph_html = monograph_prev + monograph_part13
analytics_html = analytics_prev + analytics_part13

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
        "[Księga wieczysta wójtowsko-ławnicza] / Protokół Donacji i Rezygnacji (1709–1749) • Partie 1–13 (100% woluminu • skany 1–318 z 318) • Sygn. 35/40/0/1/29"
    )
    .replace(
        "Rozdziały I–XL (Kompletna Monografia)",
        "Rozdziały I–LII (Kompletna Monografia)"
    )
    .replace(
        "Karty 1–40 (Pełna Synteza)",
        "Karty 1–52 (Pełna Synteza)"
    )
    .replace(
        "Postęp Indeksacji Jednostki 27",
        "Postęp Indeksacji Jednostki 29"
    )
    .replace(
        "Partie 1–10: 237 / 237 skanów (100% woluminu: metryki, oprawa, fol. 1r–119v) • AP Lublin • AP Lublin",
        "Partie 1–13: 318 / 318 skanów (100% woluminu: metryki, oprawa, fol. 1r–154r) • AP Lublin"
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
