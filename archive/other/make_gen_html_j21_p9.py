# -*- coding: utf-8 -*-
with open("generate_j21_html_part8_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

src = src.replace("main_data_j21_part8.json", "main_data_j21_part9.json")
src = src.replace("gen_data_j21_part8.json", "gen_data_j21_part9.json")
src = src.replace("Partie 1–8 (skany 1–200 z 606)", "Partie 1–9 (skany 1–225 z 606)")
src = src.replace("Partie 1–8: skany 1–200 z 606 (fol. 1r–98v) • AP Lublin", "Partie 1–9: skany 1–225 z 606 (fol. 1r–111v) • AP Lublin")

new_chapters = """        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXXIII: Otwarcie Akt Wójtowskich 1679 r., Pożar u Żyda Mośka i Obdukcje w Szpitalu Farnym (skany 201–209)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 99r–103v</code> zamykają rok 1678 protestacją <strong>Zofii Płazowej</strong> o kradzież rzeczy w noc pożaru oraz rozprawami przed św. Katarzyną (<code>#201–#202</code>), a od skanu <code>#203</code> (<code>fol. 100v</code>, brak w mikrofilmie klatki <code>100r</code>) otwierają księgę roku <strong>1679</strong> formułą <em>Incipit Novus Annus 1679</em>. Pięciu świadków (<strong>J. Niedźwionek</strong>, <strong>M. Skrzypek</strong>, <strong>J. Paluchowa</strong>, <strong>Sz. Jagiełło</strong>, <strong>W. Łatka</strong>) złożyło szczegółowe zeznania o ratowaniu kramnicy i kożuchów podczas pożaru u Żyda <strong>Mośka</strong> (<code>#204–#205</code>). Z kolei na <code>#208–#209</code> zapisano dwie drastyczne obdukcje ran: młodzieńca <strong>Szymona Klekowica</strong> porąbanego szablą oraz <strong>Doroty Pąskowskiej</strong>, leżącej w szpitalu kościoła farnego po ciężkim pobiciu przez męża Pawła.</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXXIV: Suplika o Dział Ojcowizny (fol. 104v/104r) i Zbezczeszczenie Cmentarza Farnego przez W. Kudrelika (skany 210–217)</h2>
          <div class="chapter-content">
            <p>Na karcie <code>fol. 104</code> (zmikrofilmowanej odwrotnie: <code>104v</code> na <code>#210</code> przed <code>104r</code> na <code>#211</code>) wklejono unikatową suplikę syna do sądu wójtowskiego wyliczającą wieloletnie nakłady na utrzymanie ojca (pożyczki u <strong>p. Kamockiego</strong> i <strong>Marcina Starego</strong>, zakup wozu w Turobinie za <code>30 złp</code>) oraz szczegółowy inwentarz pośmiertny. Na skanie <code>#212</code> wpisano przyjazną ugodę <strong>Stanisława Szymona Szygowskiego</strong> z bratem <strong>Wojciechem Bzurkowskim</strong> o odbudowę domu po pożarze miasta za <code>200 złp</code>. Centralne miejsce zajmuje jednak proces karny przeciwko <strong>Wojciechowi Kudrelikowi</strong> o napaść z gołą szablą na <strong>Szymona Klekowica</strong> w bramie cmentarza farnego (<em>violatio coemeterii</em>, <code>#214–#217</code>), zakończony wyrokiem 2 niedziel wieży pańskiej, <code>6 grzywien</code> wosku do zakrystii, <code>10 grzywien</code> odszkodowania, zapłaty balwierza i <code>6 grzywien</code> sądowi.</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXXV: Zajście w Domu Berka Krawca, Obrót Nieruchomościami Wójta W. Janaszkowica i Furtka Klasztorna (skany 218–222)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 108r–110r</code> łączą zeznania świadków (m.in. wdowy <strong>Małgorzaty Krawcowej</strong>) o gwałtownym starciu <strong>Sardsika</strong> z <strong>Miedzionkiem</strong> i Żydami w domu <strong>Berka Krawca</strong> oraz groźbach przed domem <strong>Dawida</strong> (<code>#218–#220</code>) z dwiema ważnymi transakcjami majątkowymi. Na skanach <code>#220–#221</code> wójt i sędzia kraśnicki <strong>Wojciech Janaszkowic</strong> wraz z żoną <strong>Różą</strong> sprzedali grunt na <strong>Podlesiu</strong> (po śp. słodowniku <strong>Pawle Janaszkowicu</strong>) <strong>Grzegorzowi Guckiemu</strong> za <code>600 złp</code>, natomiast wdowa <strong>Ewa Starzyńska</strong> w asyście ławnika <strong>Sobestiana Polusiewicza</strong> sprzedała zrujnowany domek przy <strong>Furcie Klasztornej</strong> <strong>Janowi Frankowi</strong> za <code>90 złp</code> z prawem dożywocia w izbie (<code>#221–#222</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXXVI: Kradzież Śledzi w Drodze na Jarmark w Turobinie i Spory Kredytowe przed Zwiastowaniem 1679 r. (skany 223–225)</h2>
          <div class="chapter-content">
            <p>Końcowe skany Partii 9 (<code>fol. 110v–111v</code>) dokumentują protestację Żyda <strong>Grocha Kozłowica</strong> przeciw <strong>Wawrzyńcowi Żytkowicowi</strong> o wyzwanie od „złodzieja pogańskiego” na ustępie sądowym oraz wyrok przeciw <strong>Kawrockiej</strong> o <code>4 złp</code> za słoninę (<code>#223</code>). Na skanie <code>#224</code> kupiec żydowski z Lublina <strong>Marek Chaimowicz</strong> wniósł protestację przeciwko furmanowi lubelskiemu <strong>Niewierowskiemu</strong> o wykradzenie śledzi z beczki w drodze na jarmark do <strong>Turobina</strong>, co potwierdzili urzędowi rewizorzy <strong>S. Szebesowski</strong> i <strong>P. Norkowski</strong> oraz furman <strong>Andrzej Pączek</strong> z <strong>Olbięcina</strong>. Na <code>#225</code> Żyd <strong>Grocho Moskowic</strong> uzyskał nakaz egzekucji <code>40 złp</code> na dobrach <strong>Wojciecha Kogaya</strong>.</p>
          </div>
        </article>'''"""

assert "        </article>'''\n\nanalytics_html" in src, "Nie znaleziono kotwicy monografii!"
src = src.replace("        </article>'''\n\nanalytics_html", new_chapters + "\n\nanalytics_html", 1)

new_cards = """        </article>

        <article class="analytic-card">
          <h2 class="card-title">⛪ 33. Zbezczeszczenie Cmentarza Farnego (Violatio Coemeterii) i Wyrok na W. Kudrelika (skany #207–#208, #214–#217)</h2>
          <div class="card-content">
            <p>Proces o napaść z gołą szablą na <strong>Szymona Klekowica</strong> w bramie cmentarza kościoła farnego ukazuje rygorystyczną ochronę miru kościelnego: obok obdukcji ran i zeznań ławnika <strong>Sobestiana Babińskiego</strong>, sąd wymierzył <strong>Wojciechowi Kudrelikowi</strong> karę <code>2 niedziel</code> wieży pańskiej, <code>6 grzywien wosku</code> dla zakrystii, <code>10 grzywien</code> dla poszkodowanego oraz koszty balwierza.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🏥 34. Szpital Farny i Ochrona Kobiet przed Przemocą Domową: Sprawa Doroty Pąskowskiej (skany #208–#209)</h2>
          <div class="card-content">
            <p>Delegowani ławnicy <strong>Sobestian Polusiewicz</strong> i <strong>Stanisław Grymuszka</strong> przeprowadzili w szpitalu kościoła farnego szczegółową obdukcję <strong>Doroty Pąskowskiej</strong> skatowanej przez męża Pawła (rany głowy, podbite oko, ślady kopania podkówkami), co poświadcza funkcjonowanie szpitala parafialnego jako miejsca schronienia dla ofiar przemocy.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">📜 35. Suplika Rodzinna i Inwentarz Chłopsko-Mieszczański (skany #210–#211) oraz Transakcja na Podlesiu (600 złp, #220–#221)</h2>
          <div class="card-content">
            <p>Odwrotnie zmikrofilmowana karta <code>fol. 104v/104r</code> zawiera bezcenny wykaz cen i majątku ruchomego (wóz okowany <code>30 złp</code>, koń <code>60 złp</code>, krowa <code>15 złp</code>, sukmana biała, kożuch, pług z żelazami), natomiast na <code>#220–#221</code> wójt <strong>Wojciech Janaszkowic</strong> sprzedał grunt na Podlesiu <strong>Grzegorzowi Guckiemu</strong> za <code>600 złp</code>.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🐟 36. Handel Dalekosiężny i Transport na Jarmark w Turobinie: Kradzież Śledzi (skany #224–#225)</h2>
          <div class="card-content">
            <p>Protestacja lubelskiego kupca <strong>Marka Chaimowicza</strong> przeciw furmanowi <strong>Niewierowskiemu</strong> z udziałem świadka <strong>Andrzeja Pączka</strong> z <strong>Olbięcina</strong> dokumentuje szlak handlowy Lublin–Kraśnik–Turobin, procedurę urzędowej wizji uszkodzonej beczki śledzi oraz współpracę furmanów wiejskich z kupcami żydowskimi.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">📌 Aneks Badawczy Partii 9 (skany #201–#225, fol. 99r–111v)</h2>
          <div class="card-content">
            <p><strong>Zakres:</strong> <code>25</code> skanów (łącznie <code>225 / 606</code> skanów jednostki; odnotowano brak klatki <code>fol. 100r</code> w mikrofilmie oraz odwrotne zmikrofilmowanie karty <code>fol. 104v/104r</code> na <code>#210–#211</code>), <code>762</code> unikalnych profili genealogicznych (<code>1547</code> wzmianek), <code>0</code> duplikatów tożsamości, <code>100%</code> synchronizacji wariantów onomastycznych. Wyróżniono warianty paleograficzne (m.in. <em>Płazowa [Płaszkowa?]</em>, <em>Łątkowski [Rzątkowski?]</em>, <em>Łazowic [Łazowicki?]</em>, <em>Wąsowicz [Wąsiewicz?]</em>, <em>Siopel [Sopel?]</em>, <em>Klekowic [Klekocki?]</em>, <em>Szadzik [Kładzik?]</em>, <em>Rynek [Dynek?]</em>, <em>Kiełbaska [Kucharek?]</em>, <em>Bzurkowski [Bzurowski?]</em>, <em>Gucki [Łucki?]</em>, <em>Starzyńska [Strasyńska?]</em>, <em>Sadzioszek [Sadzioski?]</em>).</p>
          </div>
        </article>'''"""

assert "        </article>'''\nmain_data_json" in src, "Nie znaleziono kotwicy kart analitycznych!"
src = src.replace("        </article>'''\nmain_data_json", new_cards + "\nmain_data_json", 1)

with open("generate_j21_html_part9_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Zapisano generate_j21_html_part9_authentic.py")
