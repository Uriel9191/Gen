#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 2 Jednostki 29 (skany #1-#50 z 318) — Generator krasnik_j29_kompendium_calosc.html
w pełnej zgodności z kanonem UI/DOM J40.
"""
import json

with open('/home/ubuntu/workspace/Gen/main_data_j29_part2.json', encoding='utf-8') as f:
    main_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/gen_data_j29_part2.json', encoding='utf-8') as f:
    gen_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/generate_j28_html_part10_authentic.py', encoding='utf-8') as f:
    j28_src = f.read()

ns = {}
exec(j28_src[:j28_src.index("monograph_html = '''")].replace("main_data_j28_part10.json", "main_data_j29_part2.json").replace("gen_data_j28_part10.json", "gen_data_j29_part2.json"), ns)
head_part = ns['head_part'].replace(
    "Jednostka 28 – Liber Electionum Miasta Kraśnika (1708–1768)",
    "Jednostka 29 – Protokół Donacji i Rezygnacji Miasta Kraśnika (1709–1749)"
)

with open('/home/ubuntu/workspace/Gen/generate_j29_html_part1_authentic.py', encoding='utf-8') as f:
    j29_p1_src = f.read()

ns_p1 = {}
exec(j29_p1_src[j29_p1_src.index("\nmonograph_html = '''"):j29_p1_src.index("\nmain_data_json = json.dumps")], ns_p1)

monograph_part1 = ns_p1['monograph_html']
analytics_part1 = ns_p1['analytics_html']

monograph_part2 = '''
        <article id="rozdzial-5" class="chapter-card">
          <h3>Rozdział V. Zbycia gruntów i cenniki zbóż z lat 1712–1716 oraz przysięga żydowska (#26–#30)</h3>
          <p>Na <code>fol. 11r–13r</code> (#26–#30) zapisano transakcje z lat <strong>1712–1716</strong>: sprzedaż ogrodu <em>Gawrzyłowska</em> na Podlesiu przez <strong>Józefa Macałę</strong> starszym Bractwa Żydowskiego <strong>Pinkusowi Dawidowicowi</strong> i <strong>Lejzorowi Markowicowi</strong> (1712, #26), zbycie chałupy na Targowisku przez wdowę <strong>Agnieszkę</strong> dla <strong>Stanisława Kędzierskiego</strong> za <code>44 zł</code> (#26–#27), sprzedaż chałupy na Podlesiu przez <strong>Katarzynę Bogutową</strong> dla <strong>Jędrzeja Boguty</strong> za <code>20 zł</code> (#27) oraz pół kwatery roli <em>Gębczanowskiej</em> na Piaskach przez <strong>Mariannę Rzędzikowską</strong> dla <strong>Jakuba Zyski</strong> za <code>50 zł</code> (#28).</p>
          <p>Unikatową wartość gospodarczą mają dwa cenniki targowe zbóż z niedzieli <em>Laetare</em> z <strong>1715 i 1716 r.</strong> (#27), dokumentujące gwałtowny spadek cen (pszenica ozima spadła z <code>20 zł</code> do <code>13 zł</code> za korzec miary lubelskiej, żyto z <code>18 zł</code> do <code>10 zł</code>). Na <code>fol. 12v–13r</code> (#29–#30) wpisano taksę zrujnowanej chałupy po burmistrzu <strong>Soleckim</strong> na Górach oraz pełną, dramatyczną rotę przysięgi żydowskiej złożoną w Bóżnicy Kraśnickiej przez <strong>Abrama Zelowica</strong> w sprawie kupna wołu (1715).</p>
        </article>
        <article id="rozdzial-6" class="chapter-card">
          <h3>Rozdział VI. Testamenty Katarzyny Rotermantowej i Ignacego Śmigielskiego z 1716 r. (#31–#35)</h3>
          <p>Po głośnym procesie <strong>Wawrzyńca Brzostowskiego</strong> przeciwko <strong>Katarzynie Rotermantowej</strong>, <strong>Wojciechowi Grzymałowskiemu</strong> i <strong>Antoniemu Mrozowskiemu</strong> o wyrugowanie z domu (#31–#32) na <code>fol. 14r–15r</code> (#32–#34) wpisano dwa rozbudowane testamenty zmarłej w styczniu <strong>1716 r.</strong> szlachetnej <strong>Katarzyny Rotermantowej</strong>. Dokumenty te ujawniają imponujący majątek patrycjuszki (dom w Rynku, browar, folwark na Górach, łany roli <em>Horakowskiej</em> warte <code>1500 zł</code> zapisane na Konwent Kraśnicki, liczne klejnoty, perły, pierścionki diamentowe i srebrne łyżki) oraz gęstą sieć wierzytelności mieszczańsko-szlacheckich (#32–#34).</p>
          <p>Na <code>fol. 15v</code> (#35) widnieje testament sławetnego <strong>Ignacego Śmigielskiego</strong> z <strong>25 kwietnia 1716 r.</strong>, obejmujący dom w Rynku pod Ratuszem, ogrody <em>Twardowski</em> i <em>Kuźmiński</em> dla małoletniej córki <strong>Katarzyny</strong>, wykaz drobnych długów (m.in. <code>12 zł 18 gr</code> dla arendarza Pinkusa) oraz dokładny inwentarz ruchomości gospodarskich i domowych.</p>
        </article>
        <article id="rozdzial-7" class="chapter-card">
          <h3>Rozdział VII. Rezygnacje z 1716 r., sprawa Piaseckich i śledztwo o pożar stodoły (#36–#43)</h3>
          <p>Na <code>fol. 16r–18r</code> (#36–#40) odnotowano m.in. sprzedaż izby w Rynku przez wdowę <strong>Mendlę Moszkowiczową</strong> dla <strong>Bereka Joskowica</strong> za <code>230 zł</code> (przekazane na dług dzierżawczyni <strong>Pani Orłowskiej</strong>, #36–#37), komplanację <strong>Andrzeja Scionka</strong> i <strong>Jakuba Twojczaka</strong> o dwie ćwierci roli na Górach i <code>50 zł</code> wyderkafu dla Bractwa Różańcowego (#37) oraz wieloetapowy proces spadkowy <strong>Marianny Piaseckiej</strong> przeciwko <strong>Jadwidze Kłopotkowej</strong> zakończony sprzedażą chałupy na Piaskach <strong>Tomaszowi Tokarzowi</strong> za <code>100 zł</code> (#38–#40).</p>
          <p>Na <code>fol. 18v–19v</code> (#41–#43) wpisano uniwersał ordynata <strong>Tomasza Józefa Zamoyskiego</strong> z <strong>16 lutego 1716 r.</strong> o równym rozkładzie kontrybucji, cennik zbóż z 1717 r. (żyto po <code>8 zł</code>) oraz wzajemne dochodzenia (<em>inquisitio</em>) <strong>Jana Soponiaka</strong> i <strong>Jana Piechy</strong> w sprawie nocnego pożaru stodoły (#41–#43), a także zeznania o pobiciu przy kupnie wołów na sumę <code>97 zł 20 gr</code> (#43).</p>
        </article>
        <article id="rozdzial-8" class="chapter-card">
          <h3>Rozdział VIII. Uniwersał o powrocie zbiegów, dekret komisarski 1717 r. i taksa domu (#44–#50)</h3>
          <p>Karty <code>fol. 20r–23r</code> (#44–#50) otwierają akta z <strong>1717 r.</strong>: oddanie placu szpitalnego przy kościele św. Ducha za rektoratu ks. <strong>Macieja Zabłockiego</strong> (#44), sprzedaż roli na Zarzeczu przez <strong>Michała Piotrowczyka</strong> (#44–#45) oraz kluczowy uniwersał ordynata <strong>Tomasza Józefa Zamoyskiego</strong> z <strong>22 maja 1717 r.</strong> wzywający zbiegłych podczas wojen mieszczan i poddanych do powrotu w ciągu 8 niedziel pod groźbą konfiskaty gruntów (#45).</p>
          <p>Na <code>fol. 21r–22r</code> (#46–#48) komisarz <strong>Samuel Wierzbowski</strong> wydał dwa zasadnicze dekrety z lipca <strong>1717 r.</strong>: pierwszy zobowiązywał Żydów do płacenia podatków na równi z katolikami, naprawy Bramy Krakowskiej i przestrzegania zakazu trzymania młodych służących chrześcijańskich poniżej 40 lat; drugi rozliczył wieloletnią arendę prowentu ratusznego przez <strong>Ejzyka Herszkowica</strong> (<code>993 zł 8 gr</code> kapitału, asygnacja <code>300 zł</code> dla <strong>Pana Szanskiego</strong>, reszta <code>374 zł 8 gr</code>). Partię 2 zamyka taksa zdesolowanego domu po <strong>Józefie Eliaszowicu</strong> w Rynku (<code>360 zł</code>, #49) i śledztwo <strong>Józefa Wilka</strong> o kontrybucję z 1716 r. (#50).</p>
        </article>'''

analytics_part2 = '''
        <div class="card">
            <div class="card-header"><span>Karta 5 • Skany #26–#30 (1712–1716)</span><span class="tag">Cenniki / Przysięga</span></div>
            <p><strong>Zakres:</strong> <code>fol. 11r–13r</code>. Sprzedaż ogrodu Bractwu Żydowskiemu (1712), cenniki zbóż z 1715 i 1716 r. (spadek pszenicy z <code>20 zł</code> do <code>13 zł</code>), taksa domu po burmistrzu Soleckim (<code>280 zł / 60 zł</code>) oraz pełna rota przysięgi żydowskiej Abrama Zelowica w Bóżnicy Kraśnickiej.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 6 • Skany #31–#35 (1715–1716)</span><span class="tag">Testamenty patrycjatu</span></div>
            <p><strong>Zakres:</strong> <code>fol. 13v–15v</code>. Proces W. Brzostowskiego z K. Rotermantową oraz dwa testamenty Katarzyny Rotermantowej ze stycznia 1716 r. (legat <code>1500 zł</code> dla Konwentu, klejnoty, perły, srebra) i testament Ignacego Śmigielskiego z 25 IV 1716 r. z inwentarzem.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 7 • Skany #36–#43 (1715–1717)</span><span class="tag">Piaseccy / Pożar stodoły</span></div>
            <p><strong>Zakres:</strong> <code>fol. 16r–19v</code>. Sprzedaż izby M. Moszkowiczowej (<code>230 zł</code>), sprawa spadkowa i sprzedaż chałupy Marianny Piaseckiej (<code>100 zł</code>), uniwersał T. J. Zamoyskiego z 16 II 1716 r. o kontrybucjach oraz śledztwo J. Soponiaka i J. Piechy o spalenie stodoły.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 8 • Skany #44–#50 (1717)</span><span class="tag">Dekrety Wierzbowskiego</span></div>
            <p><strong>Zakres:</strong> <code>fol. 20r–23r</code>. Uniwersał T. J. Zamoyskiego z 22 V 1717 r. o powrocie zbiegów, dwa dekrety komisarza Samuela Wierzbowskiego (szarwarki przy Bramie Krakowskiej, zakaz służących &lt;40 lat u Żydów, rozliczenie Ejzyka Herszkowica na <code>374 zł 8 gr</code>) i taksa domu w Rynku (<code>360 zł</code>).</p>
        </div>'''

monograph_html = monograph_part1 + monograph_part2
analytics_html = analytics_part1 + analytics_part2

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
        "[Księga wieczysta wójtowsko-ławnicza] / Protokół Donacji i Rezygnacji (1709–1749) • Partie 1–2 (skany 1–50 z 318) • Sygn. 35/40/0/1/29"
    )
    .replace(
        "Rozdziały I–XL (Kompletna Monografia)",
        "Rozdziały I–VIII (Partie 1–2)"
    )
    .replace(
        "Karty 1–40 (Pełna Synteza)",
        "Karty 1–8 (Partie 1–2)"
    )
    .replace(
        "Postęp Indeksacji Jednostki 27",
        "Postęp Indeksacji Jednostki 29"
    )
    .replace(
        "Partie 1–10: 237 / 237 skanów (100% woluminu: metryki, oprawa, fol. 1r–119v) • AP Lublin • AP Lublin",
        "Partie 1–2: 50 / 318 skanów (metryki, oprawa, fol. 1r–23r) • AP Lublin"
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
