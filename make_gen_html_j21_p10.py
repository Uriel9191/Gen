# -*- coding: utf-8 -*-
with open("generate_j21_html_part9_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

src = src.replace("main_data_j21_part9.json", "main_data_j21_part10.json")
src = src.replace("gen_data_j21_part9.json", "gen_data_j21_part10.json")
src = src.replace("Partie 1–9 (skany 1–225 z 606)", "Partie 1–10 (skany 1–250 z 606)")
src = src.replace("Partie 1–9: skany 1–225 z 606 (fol. 1r–111v) • AP Lublin", "Partie 1–10: skany 1–250 z 606 (fol. 1r–123v) • AP Lublin")

new_chapters = """        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXXVII: Kompromis o Garce Gorzałczane, Kontrakty za Bramą Lubelską i Sprawy Poświąteczne 1679 r. (skany 226–230)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 112r–114r</code> rozpoczynają się wklejoną mniejszą kartką z relacją kompromisu między Żydem <strong>Markiem Chają</strong> a <strong>Piotrem Kołodziejem</strong> o zwrot spalonego garca gorzałczanego (<code>32 złp</code> / <code>22 złp</code> do odkupienia u kotlarza, <code>#226–#227</code>). Po Wielkanocy <strong>1679 r.</strong> (<code>#228</code>) otwarto sesje sądu wójtowsko-ławniczego, gdzie <strong>ks. Augustyn Pomoracki</strong> jako dyrektor bractwa różańcowego dochodził należności od <strong>Wawrzyńca Duzika</strong> i <strong>Pawła Szubki</strong>. Z kolei na <code>#229</code> wpisano dwie oblaty kontraktów sprzedaży chałupy za <strong>Bramą Lubelską</strong> przy gościńcu lubelskim naprzeciw szpitala św. Ducha przez <strong>Piotra Bzurka alias Kołodzieja</strong> i żonę <strong>Annę</strong> na rzecz Żyda <strong>Marka Chai</strong> za <code>150 złp</code> (z <code>15 złp</code> czynszu dla kościoła św. Ducha).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXXVIII: Konflikt A. Malickiego z Synagogą Kraśnicką o Przysięgę w Bóżnicy (skany 231–235)</h2>
          <div class="chapter-content">
            <p>Wiosną <strong>1679 r.</strong> (<code>fol. 114v–116r</code>) doszło do głośnego sporu o <code>27 złp</code> między szlachetnym <strong>Andrzejem Malickim</strong> a Żydami kraśnickimi (<strong>Moszko</strong> i starsi synagogi). Po manifestacji Malickiego przeciwko ławnikom (<code>#231–#232</code>), Żydzi w asyście <strong>Szkolnika</strong> wnieśli protestację i kontraprotestację (<code>#232–#233</code>, przy czym skan <code>#234</code> stanowi dublet mikrofilmu skanu <code>#233</code>), opisując jak Malicki wywołał tumult w szkole żydowskiej i nie dopuścił do odebrania przysięgi przez delegowanych ławników <strong>Sobestiana Polusiewicza</strong> i <strong>Stanisława Grymuszkę</strong>. Spór zakończył się ugodową kwitacją starszych synagogi dla Malickiego na skanie <code>#235</code> (<code>fol. 116r</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXXIX: Dział Braci Wardęgów, Wklejona Replika o Pustkę Grzebieniewskiego i Koligacje z Izbicy (skany 236–244)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 116v–120v</code> obfitują w bogaty materiał majątkowy i genealogiczny: spór braci <strong>Jakuba i Wojciecha Wardęgów</strong> o podział ojcowizny (<code>#236–#237</code>), proces wdowy <strong>Zofii Dzierzbowej</strong> z <strong>Pawłem Stankowskim</strong> o 3-letnią dzierżawę ogródka (<code>#237–#238</code>) oraz wklejona mniejsza karta (<code>fol. 118r–118v</code>, <code>#239–#240</code>) z repliką sądową o pustkę po <strong>Grzebieniewskim</strong> i wykazem długów (m.in. za bakałarza <code>80 złp</code>). Po obdukcji ran <strong>Katarzyny Chudzikowej</strong> pobitej kijem przez szwagra Wojciecha (<code>#241</code>), na <code>#242–#244</code> zapisano szczegółowe zeznania starego <strong>Jana Kuśnierza</strong> i wdowy <strong>Doroty Kowalowej</strong> odtwarzające trzy pokolenia migracji między <strong>Izbicą</strong> a <strong>Kraśnikiem</strong> (rodziny <strong>Jana Furmana</strong>, <strong>Róży Rybakowej</strong>, <strong>Stanisława Kowala</strong> i <strong>Maryny Cieszkowiczowej</strong>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XL: Kradzież Koni z Wyżnicy do Turobina i Bójka na Jarmarku w św. Stanisława (skany 245–250)</h2>
          <div class="chapter-content">
            <p>Ostatnia grupa skanów Partii 10 (<code>fol. 121r–123v</code>) dokumentuje sprawę oczyszczenia z zarzutu kradzieży konia służącego <strong>Jana Grudzienia</strong> przez czterech świadków (w tym ławników S. Polusiewicza i S. Grymuszkę, <code>#245–#246</code>) oraz skargę <strong>Walentego Dąbickiego</strong> z <strong>Wyżnicy</strong>, który na jarmarku w Kraśniku rozpoznał swoje skradzione konie (białego i karego z gwiazdką) u mieszczki turobińskiej <strong>Reginy Maśkowskiej</strong> (<code>#246–#247</code>). Na <code>#248–#250</code> zachowały się zeznania świadków (m.in. kramarza <strong>Szymona Dąbrowskiego</strong> z <strong>Osieka</strong>) o bójce <strong>Benedykta Kowala</strong> z <strong>Maciejem Pielaszkiewiczem</strong> na jarmarku w dzień św. Stanisława oraz protestacje <strong>Macieja Stryjowskiego</strong> i <strong>Grzegorza Sokołowskiego</strong> przeciwko <strong>Pawłowi Stankowskiemu</strong>.</p>
          </div>
        </article>'''"""

assert "        </article>'''\n\nanalytics_html" in src, "Nie znaleziono kotwicy monografii!"
src = src.replace("        </article>'''\n\nanalytics_html", new_chapters + "\n\nanalytics_html", 1)

new_cards = """        </article>

        <article class="analytic-card">
          <h2 class="card-title">🕍 37. Procedura Przysięgi w Bóżnicy i Tumult A. Malickiego (skany #231–#235)</h2>
          <div class="card-content">
            <p>Akta z kwietnia 1679 r. szczegółowo opisują delegowanie dwóch ławników przysięgłych (<strong>S. Polusiewicza</strong> i <strong>S. Grymuszki</strong>) do kraśnickiej bóżnicy dla odebrania przysięgi od Żyda <strong>Moszka</strong> w obecności <strong>Szkolnika</strong>, przerwanie ceremonii przez tumult szlachetnego <strong>Andrzeja Malickiego</strong> oraz finalną ugodę i kwitację starszych synagogi.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🏠 38. Topografia Nieruchomości: Chałupa za Bramą Lubelską naprzeciw Szpitala św. Ducha (skan #229)</h2>
          <div class="card-content">
            <p>Kontrakt sprzedaży chałupy przez <strong>Piotra Bzurka alias Kołodzieja</strong> i żonę <strong>Annę</strong> Żydowi <strong>Markowi Chai</strong> za <code>150 złp</code> precyzyjnie lokalizuje zabudowę przedmiejską <em>za Bramą Lubelską nad gościńcem lubelskim przeciwko szpitalowi kościoła św. Ducha</em> oraz poświadcza stały czynsz <code>15 złp</code> na rzecz tego szpitala.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🌳 39. Migracja Rodzinna Izbica–Kraśnik w Zeznaniach J. Kuśnierza i D. Kowalowej (skany #242–#244)</h2>
          <div class="card-content">
            <p>Unikatowe trzykartkowe zeznania w sprawie spadku wdowy <strong>Maryny Borzkowskiej</strong> rekonstruują powiązania rodzinne między <strong>Izbicą</strong> a <strong>Kraśnikiem</strong> (<strong>Jan Furman</strong>, <strong>Róża primo voto Rybakowa</strong>, <strong>Stanisław Kowal</strong> z żoną <strong>Dorotą</strong> oraz <strong>Maryna Cieszkowiczowa</strong>) wraz z obrotem sum <code>50 złp</code> i <code>60 złp</code>.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🐴 40. Sieć Jarmarczna Kraśnik–Turobin–Osiek i Kradzież Koni z Wyżnicy (skany #246–#248)</h2>
          <div class="card-content">
            <p>Proces <strong>Walentego Dąbickiego</strong> z <strong>Wyżnicy</strong> przeciw <strong>Reginie Maśkowskiej</strong> z <strong>Turobina</strong> (odesłany do sądu turobińskiego) oraz zeznanie kramarza <strong>Szymona Dąbrowskiego</strong> z <strong>Osieka</strong> z jarmarku na św. Stanisława dokumentują ponadlokalny zasięg handlu jarmarcznego w Kraśniku w 1679 r.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">📌 Aneks Badawczy Partii 10 (skany #226–#250, fol. 112r–123v)</h2>
          <div class="card-content">
            <p><strong>Zakres:</strong> <code>25</code> skanów (łącznie <code>250 / 606</code> skanów jednostki; w tym dwie wklejone mniejsze karty <code>fol. 112r–112v</code> na <code>#226–#227</code> i <code>fol. 118r–118v</code> na <code>#239–#240</code> oraz dublet mikrofilmu na <code>#234</code> = <code>fol. 115v bis</code>), <code>813</code> unikalnych profili genealogicznych (<code>1661</code> wzmianek), <code>0</code> duplikatów tożsamości, <code>100%</code> synchronizacji wariantów onomastycznych. Wyróżniono warianty paleograficzne (m.in. <em>Kołodziej [Kołodziejski?]</em>, <em>Sokołowski [Sokołowic?]</em>, <em>Duzik [Duzia?]</em>, <em>Szubka [Szubek?]</em>, <em>Chomątowska [Chmielowska?]</em>, <em>Kobyłecki [Kobyłkowski?]</em>, <em>Bączykowa [Bączkiewiczowa?]</em>, <em>Paluchówna [Paluszkówna?]</em>, <em>Kachorowski [Kaczorowski?]</em>, <em>Dzierzbowa [Dzierżkowa?]</em>, <em>Borzkowska [Borkowska?]</em>, <em>Dąbicki [Dubicki?]</em>, <em>Gąsiorowski [Gąsior?]</em>, <em>Stryjowski [Strzyżowski?]</em>).</p>
          </div>
        </article>'''"""

assert "        </article>'''\nmain_data_json" in src, "Nie znaleziono kotwicy kart analitycznych!"
src = src.replace("        </article>'''\nmain_data_json", new_cards + "\nmain_data_json", 1)

with open("generate_j21_html_part10_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Zapisano generate_j21_html_part10_authentic.py")
