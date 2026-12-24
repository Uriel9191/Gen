#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 1 Jednostki 29 (skany #1-#25 z 318) — Generator krasnik_j29_kompendium_calosc.html
w pełnej zgodności z kanonem UI/DOM J40.
"""
import json

with open('/home/ubuntu/workspace/Gen/main_data_j29_part1.json', encoding='utf-8') as f:
    main_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/gen_data_j29_part1.json', encoding='utf-8') as f:
    gen_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/generate_j28_html_part10_authentic.py', encoding='utf-8') as f:
    j28_src = f.read()

# Pobranie kanonicznego head_part i html_template z J28
head_marker_start = "head_part = '"
head_marker_end = "monograph_html = '''"
idx_hs = j28_src.index(head_marker_start) + len(head_marker_start)
idx_he = j28_src.index(head_marker_end)
head_part_raw = j28_src[idx_hs:idx_he].rstrip()
if head_part_raw.endswith("'"):
    head_part_raw = head_part_raw[:-1]
head_part = (
    head_part_raw.encode('utf-8')
    .decode('unicode_escape')
    .encode('latin1')
    .decode('utf-8')
    if '\\n' in head_part_raw[:120]
    else head_part_raw
)

# Bezpieczniejsze bezpośrednie wydobycie przez exec na wycinku samego head_part i szablonu:
ns = {}
exec(j28_src[:j28_src.index("monograph_html = '''")].replace("main_data_j28_part10.json", "main_data_j29_part1.json").replace("gen_data_j28_part10.json", "gen_data_j29_part1.json"), ns)
head_part = ns['head_part'].replace(
    "Jednostka 28 – Liber Electionum Miasta Kraśnika (1708–1768)",
    "Jednostka 29 – Protokół Donacji i Rezygnacji Miasta Kraśnika (1709–1749)"
)

monograph_html = '''        <article id="rozdzial-1" class="chapter-card">
          <h3>Rozdział I. Kodykologia Księgi Nr 13 i sprawa zabicia arendarza Jakuba Herszkowica (#1–#8, 1713)</h3>
          <p>Jednostka archiwalna <strong>35/40/0/1/29</strong> (dawna sygnatura <strong>13</strong>, mikrofilm AP Lublin nr <code>110362</code> z <code>12 IX 1959 r.</code>, przygotowana <code>2 IV 1959 r.</code>, wymiary <code>31 × 20 cm</code>, <code>318</code> skanów wobec <code>307</code> zadeklarowanych zdjęć) nosi w Szukaj w Archiwach tytuł <em>[Księga wieczysta wójtowsko-ławnicza]</em> (<code>1709–1713, 1746–1749</code>), a w metrykach i na okładce: <em>Księga m. Kraśnika Protokół Donacji i Rezygnacji</em> (#1–#5). Karta informacyjna (#3) odnotowuje stronę pustą niefilmowaną <code>154v</code>.</p>
          <p>Księgę otwiera na <code>fol. 1r–1v</code> (#6–#7) głośny proces kryminalny przed Sądem Komisarskim z <strong>1713 r.</strong> (poniedziałek po <em>Oculi</em>) z oskarżenia <strong>Ejtli Lewkowiczówny</strong>, wdowy po zabitym arendarzu olbięckim <strong>Jakubie Herszkowicu</strong>, w obecności administratora <strong>Piotra Aleksandra Lubieńskiego</strong> z ramienia łowczego łukowskiego <strong>Mikołaja Węgorowskiego</strong>. Poddanych ze wsi Kotara: <strong>Pawła Greymka</strong> skazano na <code>40</code> plag, a <strong>Jakuba Jarołka</strong> — powołując się na precedens Trybunału Koronnego w Jarosławiu z 1711 r. — na <code>1 rok i 6 niedziel</code> pracy w kajdanach we dworze olbięckim (podpis komisarza <strong>Pawła Jana Cichowskiego</strong>, starosty szczebrzeskiego).</p>
          <p>Na <code>fol. 2r</code> (#8) wpisano komplanację z <strong>17 II 1713 r.</strong> między Żydem <strong>Lewkiem Biechawskim</strong> a <strong>Bartłomiejem Młynarczykiem</strong> z Iżbicy o pobicie i szkody w towarach szacowane na <code>295 zł 15 gr</code>, ugodzoną przez rozjemców (<strong>Adam Krolowicz</strong>, <strong>Samuel Moszkowicz</strong>, <strong>Kacper Frankiewicz</strong>, <strong>Grzegorz Markowicz</strong>) na <code>93 zł 15 gr</code> w 4 ratach.</p>
        </article>
        <article id="rozdzial-2" class="chapter-card">
          <h3>Rozdział II. Najstarsze akta wójtowskie z lat 1709–1713: działy rodzinne i zbycia (#9–#13)</h3>
          <p>Od <code>fol. 2v</code> (#9) wklejono lub przepisano starszą warstwę wpisów przed Urzędem Wójtowskim Kraśnickim z lat <strong>1709–1713</strong>. W 1709 r. rozstrzygnięto spór spadkowy <strong>Grzegorza</strong> i <strong>Kazimierza Bogutów</strong> o grunty po matce i koszty pogrzebu (z zachowaniem części dla nieobecnego brata <strong>Piotra Boguty</strong>, #9) oraz wielowątkowy spór <strong>Franciszka Sędzika</strong> ze szwagrem <strong>Janem Soponiakiem</strong> o sukcesję po <strong>Tomaszu Sędziku</strong> (bydło, stodoła, <code>7</code> zagonów w Sulanku, vadium <code>10</code> i <code>20</code> grzywien, #9–#11).</p>
          <p>W czerwcu 1709 r. (#11) bracia <strong>Kazimierz</strong>, <strong>Stanisław</strong> i <strong>Bartłomiej Zieliankowie</strong> podzielili sukcesję po <strong>Wawrzyńcu Zielianku</strong> (spłata <code>50 zł</code> dla Kazimierza, kwitowana w 1711 r. na <code>25 zł</code>, oraz <code>37 zł</code> dla nieobecnego <strong>Łukasza</strong>). Na <code>fol. 4r–4v</code> (#12–#13) zapisano m.in. sprzedaż chałupy po <strong>Adamie</strong> i <strong>Zofii Żelechach</strong> Żydowi <strong>Jakubowi Rzeźnikowi</strong> za <code>40 zł</code> (1711), sprzedaż gruntu przez <strong>Agnieszkę Kędzierską</strong> dla <strong>Mateusza Nagórnego</strong> za <code>12 zł</code> (1713) oraz zapis <code>60 zł</code> długu chorego <strong>Szymona Piotrowczyka</strong> na roli <em>Piotrowszczyzna</em> dla <strong>Mateusza</strong> i <strong>Barbary Kotarów</strong> (1714).</p>
        </article>
        <article id="rozdzial-3" class="chapter-card">
          <h3>Rozdział III. Rok 1714: dział Madejczyków, śledztwo o pożar u Ejzyka Moszkowica i sprawy cechowe (#14–#19)</h3>
          <p>Na <code>fol. 5r–7v</code> (#14–#19) dominują akta z <strong>1714 r.</strong>: dział majątku po <strong>Józefie Madejczyku</strong> między <strong>Sebastianem</strong>, <strong>Szymonem</strong>, <strong>Jadwigą</strong> i <strong>Marianną Madejczykami</strong> (#14) oraz obszerne śledztwo w sprawie pożaru w domu <strong>Ejzyka Moszkowica</strong> (#14–#16), w którym zaprzysiężone zeznania złożyli kolejno: <strong>Andrzej Petrykowski</strong>, <strong>Szymon Solski</strong>, <strong>Stanisław Kacperek</strong>, <strong>Tomasz Jaworek</strong>, służebnica żydowska <strong>Hana Baranowiczówna</strong> i <strong>Jan Kowalski</strong>.</p>
          <p>W dalszych wpisach (#16–#19) odnotowano sprzedaż chałupy <strong>Pawła Krowickiego</strong> i <strong>Elżbiety Madejówny</strong> dla <strong>Jana Szyszkowicza</strong> za <code>30 zł</code> (#16), zastaw chałupy <strong>Szymona Gałki</strong> u arendarza <strong>Pinkusa Dawidowicza</strong> na <code>150 zł</code> (#17), spory o długi z udziałem proboszcza <strong>Antoniego Skotnickiego</strong>, <strong>Józefa Wilka</strong> i <strong>Walentego Budzisławskiego</strong> (#17–#18) oraz proces <strong>Fabiana Gąsiorka</strong> przeciwko cechmistrzowi <strong>Jędrzejowi Petrykowskiemu</strong> o zarekwirowane skóry warte <code>14 zł</code> (#18–#19).</p>
        </article>
        <article id="rozdzial-4" class="chapter-card">
          <h3>Rozdział IV. Konsens na pusty dom burmistrza Żmiendzy, rezygnacje i spory z lat 1714–1715 (#19–#25)</h3>
          <p>Na <code>fol. 7v–8r</code> (#19–#20) Urząd Wójtowski oraz komisarze <strong>Samuel Cieńkowski</strong> i <strong>Świętosław Szukowski</strong> (28 VI 1714 r.) udzielili burmistrzowi <strong>Janowi Żmiendzy</strong> konsensu na odbudowę opuszczonego domu po <strong>Szymonie Kocińskim</strong> i <strong>Janie Majewskim</strong>. Następnie <strong>Paweł</strong> i <strong>Agnieszka z Hadzików Łejkowie</strong> sprzedali połowę roli <em>Kopielińska</em> na Przedmieściu Zatyłu <strong>Kazimierzowi</strong> i <strong>Katarzynie Łejkom</strong> za <code>76 zł</code> (#20–#21).</p>
          <p>Na <code>fol. 9r–10v</code> (#22–#25) zapisano oględziny ran szynkarza <strong>Józefa Wilka</strong> i ciała zabitego Żyda za figurą murowaną na drodze do Stróży (#22), liczne protestacje i kontumacje z jesieni 1714 r. (#23–#24), zeznania w sprawie pobicia <strong>Katarzyny Dąbrowskiej</strong> przez <strong>Macieja Tkaczyka</strong> (#24) oraz głośny spór <strong>Jana Grymuzy</strong> przeciwko <strong>Marcinowi Piechowi</strong> o kradzież <code>18</code> korcy żyta ozimego (#24–#25). Ostatni skan Partii 1 (#25, <code>fol. 10v</code>) otwiera akt z <strong>1715 r.</strong> o sprzedaży części roli <em>Piaskowej</em> przez <strong>Matyjasza Kowackiego</strong> dla <strong>Jana Brodowicza</strong>.</p>
        </article>'''

analytics_html = '''        <div class="card">
            <div class="card-header"><span>Karta 1 • Skany #1–#8 (1713; 1959)</span><span class="tag">Kodykologia / Proces kryminalny</span></div>
            <p><strong>Zakres:</strong> metryki mikrofilmu <code>110362</code> z 1959 r., okładka <em>Protokołu Donacji i Rezygnacji</em> (1713–1749) oraz <code>fol. 1r–2r</code>. Dekret Sądu Komisarskiego w sprawie zabicia arendarza olbięckiego Jakuba Herszkowica (40 plag dla P. Greymka; rok i 6 niedziel w kajdanach dla J. Jarołka; podpis P. J. Cichowskiego) oraz komplanacja L. Biechawskiego z B. Młynarczykiem (<code>93 zł 15 gr</code>).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 2 • Skany #9–#13 (1709–1714)</span><span class="tag">Działy spadkowe / Zbycia</span></div>
            <p><strong>Zakres:</strong> <code>fol. 2v–4v</code>. Spory spadkowe Bogutów i Sędzików z 1709 r., dział braci Zielianków (<code>50 zł</code> i <code>37 zł</code>, kwitacja 1711), sprzedaż chałupy Żelechów Żydowi Jakubowi Rzeźnikowi (<code>40 zł</code>), gruntu Kędzierskiej (<code>12 zł</code>), sukcesji Wojciecha Radomskiego (<code>20 zł</code> i <code>25 zł</code>) oraz zapis <code>60 zł</code> długu Piotrowczyków na roli <em>Piotrowszczyzna</em>.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 3 • Skany #14–#19 (1714)</span><span class="tag">Pożar / Cech / Zastaw</span></div>
            <p><strong>Zakres:</strong> <code>fol. 5r–7v</code>. Dział Madejczyków po ojcu Józefie, 6 zaprzysiężonych zeznań o pożarze u Ejzyka Moszkowica (w tym służebnicy Hany Baranowiczówny), sprzedaż chałupy Krowickich (<code>30 zł</code>), zastaw chałupy Sz. Gałki na <code>150 zł</code> u Pinkusa Dawidowicza oraz spór cechowy F. Gąsiorka z J. Petrykowskim o skóry (<code>14 zł</code>).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 4 • Skany #20–#25 (1714–1715)</span><span class="tag">Konsens / Kradzież żyta</span></div>
            <p><strong>Zakres:</strong> <code>fol. 8r–10v</code>. Konsens komisarski dla burmistrza Jana Żmiendzy na pusty dom po Kocińskim (28 VI 1714), sprzedaż połowy roli <em>Kopielińskiej</em> przez Łejków (<code>76 zł</code>), oględziny ran J. Wilka i ciała Żyda przy drodze do Stróży, proces J. Grymuzy z M. Piechem o <code>18</code> korcy żyta oraz sprzedaż roli <em>Piaskowej</em> w 1715 r.</p>
        </div>'''

main_data_json = json.dumps(main_data, ensure_ascii=False)
gen_data_json = json.dumps(gen_data, ensure_ascii=False)
total_mentions = sum(p.get('liczba_wystapien', len(p.get('wystapienia', []))) for p in gen_data)

tmpl_start = j28_src.index('html_template = ("""__HEAD_PART__') + len('html_template = ("""')
tmpl_end = j28_src.index('"""\n    .replace("__HEAD_PART__"')
raw_tmpl = j28_src[tmpl_start:tmpl_end]

# Zamiany specyficzne dla J29 Partia 1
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
        "[Księga wieczysta wójtowsko-ławnicza] / Protokół Donacji i Rezygnacji (1709–1749) • Partia 1 (skany 1–25 z 318) • Sygn. 35/40/0/1/29"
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
        "Postęp Indeksacji Jednostki 29"
    )
    .replace(
        "Partie 1–10: 237 / 237 skanów (100% woluminu: metryki, oprawa, fol. 1r–119v) • AP Lublin • AP Lublin",
        "Partia 1: 25 / 318 skanów (metryki, oprawa, fol. 1r–10v) • AP Lublin"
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
