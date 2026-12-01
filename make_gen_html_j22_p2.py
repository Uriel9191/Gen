# -*- coding: utf-8 -*-
with open("generate_j22_html_part1_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

src = src.replace("main_data_j22_part1.json", "main_data_j22_part2.json")
src = src.replace("gen_data_j22_part1.json", "gen_data_j22_part2.json")
src = src.replace("Partia 1 (skany 1–25 z 143)", "Partie 1–2 (skany 1–50 z 143)")
src = src.replace("Partia 1: skany 1–25 z 143 (fol. 1v–12r + metryki) • AP Lublin", "Partie 1–2: skany 1–50 z 143 (fol. 1v–24v + metryki) • AP Lublin")

new_chapters = """        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział V: Przesilenie w Magistracie — Przekazanie Prokonsulatu Stanisławowi Nawrockiemu i Protest Wójta (skany 26–28)</h2>
          <div class="chapter-content">
            <p>Dnia <strong>17 maja 1667 r.</strong> (<code>fol. 12v–13v</code>, skany <code>#26–#28</code>) doszło do gwałtownego przesilenia we władzach Kraśnika: ustępujący prokonsul <strong>Maciej Pansa [Pańsa?]</strong> złożył przedwcześnie urząd i przekazał skrzynkę miejską, pieczęć oraz przywileje <strong>Stanisławowi Nawrockiemu</strong>. Natychmiast uroczystą protestację wniósł wójt i radca przysięgły <strong>Ubald Janaszkowic</strong> z ławnikami, zarzucając Pansie brak rozliczenia ze składek i prowentów miejskich oraz naruszenie zwyczaju elekcyjnego; <strong>Nawrocki</strong> odpowiedział kontrmanifestacją, zastrzegając swoją niewinność w razie zagrożenia miasta przez nieprzyjacielskiego żołnierza.</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział VI: Proces Egzaktora Michała Dubika i Protestacje Ks. Franciszka Antoniego Grota Przeciw Żydom (skany 29–37)</h2>
          <div class="chapter-content">
            <p>W czerwcu <strong>1667 r.</strong> urząd radziecki pod kierownictwem burmistrza <strong>Stanisława Nawrockiego</strong> podjął bezwzględną egzekucję przeciwko poborcy <strong>Michałowi Dubikowi</strong> (<code>#32–#36</code>): oskarżony przez instygatora o rażące zaniedbania w poborze składek (<code>39 złp 9 gr</code> / <code>63 złp 6 gr</code>), Dubiko został skazany na więzienie na kaźni, z którego zwolniono go warunkowo za poręczeniem <strong>Sebastiana Balusika</strong>, <strong>Szymona Wiaszka [Wiązkowica?]</strong> i <strong>Wojciecha Nogaja</strong>, a burmistrz Nawrocki oprotestował go za dobycie szabli podczas osadzania w więzieniu (<code>#36</code>). Równolegle notariusz apostolski i pisarz miejski ks. <strong>Franciszek Antoni Grot</strong> wniósł przeciwko Żydom kraśnickim ostrą protestację o tumulty i oszczerstwa (<code>#30–#32</code>), a Żyd <strong>Izaak Łobodka</strong> pozywał szewców <strong>Pawła Sandomirskiego</strong> (<code>11 złp</code>) i <strong>Matyjasza Pionika [Peonika?]</strong> (<code>70 gr</code>) za skóry (<code>#37</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział VII: Bójka Wójta Ubalda Janaszkowica z Rodziną Sitarskich i Konflikt z Szafrankowiczami (skany 38–44)</h2>
          <div class="chapter-content">
            <p>Kulminacją napięć między elitami miejskimi była krwawa bójka wieczorem <strong>19 czerwca 1667 r.</strong> przed kamienicą wójtowską, udokumentowana trzema szczegółowymi obdukcjami z <strong>20 czerwca</strong> przeprowadzonymi przez rajców <strong>Macieja Pansę</strong> i <strong>Grzegorza Foxa</strong> (<code>#39–#42</code>). Dawny rajca <strong>Marcin Sitarski</strong> (wybite zęby, podbite oczy, rany głowy), jego żona <strong>Regina</strong> (obita kijem dębowym) oraz <strong>Walenty Sitarski</strong> (stłuczona lewa ręka i plecy) oskarżyli wójta <strong>Ubalda Janaszkowica</strong> o napaść, z której Sitarskich uratowała interwencja samej <strong>pani wójtowej</strong> (<em>„Chłopie zabijesz go”</em>). W odpowiedzi wójt złożył protestacje przeciwko Sitarskiemu, rajcy <strong>Grzegorzowi Onaszkowicowi</strong> oraz rajcy <strong>Wojciechowi Szafrankowiczowi</strong> i jego synom <strong>Stefanowi</strong> i <strong>Baltazarowi</strong> (<code>#38–#39, #42–#44</code>), poparte zeznaniem młynarza <strong>Wojciecha Łacińskiego</strong> o szukaniu wójta z przypasaną szablą przez Stefana Szafrankowicza.</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział VIII: Sprawa Cechmistrza Strzyżewskiego, Zastawy Ks. Grota i Wizja Zniszczeń Szwedzkich (skany 44–50)</h2>
          <div class="chapter-content">
            <p>W lipcu <strong>1667 r.</strong> (<code>#44–#50</code>) bracia cechu kowalskiego obronili swojego cechmistrza <strong>Grzegorza Strzyżewskiego</strong> przed uwięzieniem za suplement podymnego, zastrzegając jednak, że karę ma zapłacić z własnego majątku, a nie ze skrzynki cechowej (<code>#45</code>), a ks. <strong>Franciszek Antoni Grot</strong> oprotestował Żydów kraśnickich (m.in. <strong>Marka</strong> i <strong>Jakuba</strong>) o przetrzymywanie kilimu tureckiego, spódnicy materialnej i szuby zielonej (<code>#47–#48</code>). Bezcennym świadectwem skutków potopu szwedzkiego i przemarszów wojsk jest wizja opustoszałego domu po zm. <strong>Wawrzyńcu i Zofii Paczkach</strong> z <strong>12 lipca 1667 r.</strong> (<code>#47, #49–#50</code>): komisarze <strong>Marcin Starzyński</strong>, <strong>Marcin Łuczek [Łuczyk?]</strong> i <strong>Marcin Durzyr</strong> stwierdzili, że dom został <em>„przez Żołnierzow J. M. Pana Zamoyskiego i Szwedów fundus zniszczony i spalony”</em>, wyceniając pustki na <code>12 złp</code>, które zakupił mularz <strong>Jan Solecki</strong> z żoną <strong>Zofią</strong> dla ratowania sierot pod opieką rajcy <strong>Macieja Pansy</strong>.</p>
          </div>
        </article>'''"""

assert "        </article>'''\n\nanalytics_html" in src, "Nie znaleziono kotwicy monografii!"
src = src.replace("        </article>'''\n\nanalytics_html", new_chapters + "\n\nanalytics_html", 1)

new_cards = """        </article>

        <article class="analytic-card">
          <h2 class="card-title">🏛️ 5. Kryzys Ustrojowy 17 V 1667 r.: Przekazanie Prokonsulatu i Protest Wójta (skany #26–#28)</h2>
          <div class="card-content">
            <p>Przedwczesna rezygnacja prokonsula <strong>Macieja Pansy</strong> i przekazanie skrzynki miejskiej <strong>Stanisławowi Nawrockiemu</strong> wywołały natychmiastową protestację wójta <strong>Ubalda Janaszkowica</strong> i ławników oraz kontrmanifestację nowego burmistrza w cieniu zagrożenia żołnierskiego.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">⚔️ 6. Krwawa Bójka Wójta Ubalda Janaszkowica z Rodziną Sitarskich (19–20 VI 1667, skany #38–#44)</h2>
          <div class="card-content">
            <p>Trzy szczegółowe obdukcje (<strong>Marcina</strong>, <strong>Reginy</strong> i <strong>Walentego Sitarskich</strong>) odsłaniają brutalne pobicie przed kamienicą wójtowską przerwane przez <strong>panią wójtową</strong>, a także późniejsze zeznanie młynarza <strong>W. Łacińskiego</strong> o <strong>Stefanie Szafrankowiczu</strong> szukającym wójta z szablą.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🔒 7. Więzienie Egzaktora Michała Dubika i Ochrona Skrzynki Cechowej (skany #32–#36, #44–#46)</h2>
          <div class="card-content">
            <p>Za zaległości podatkowe egzaktor <strong>Michał Dubiko</strong> trafił do więzienia na kaźni (odmowa apelacji w <em>causa fisci</em>, dobycie szabli wobec burmistrza), a bracia kowalscy wyprosili ułaskawienie cechmistrza <strong>G. Strzyżewskiego</strong>, chroniąc kasę cechową przed egzekucją jego prywatnych kar.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🏚️ 8. Świadectwo Zniszczeń Szwedzkich i Zastaw Kilimu Tureckiego (12 VII 1667, skany #47–#50)</h2>
          <div class="card-content">
            <p>Wizja pustek po zm. <strong>Wawrzyńcu Paczku</strong> dokumentuje zniszczenie i spalenie zabudowań <em>„przez Żołnierzow J. M. Pana Zamoyskiego i Szwedów”</em> (sprzedaż mularzowi <strong>Janowi Soleckiemu</strong> za <code>12 złp</code>), a protestacja ks. <strong>F. A. Grota</strong> wymienia zastawiony u Żyda <strong>Marka</strong> kilim turecki.</p>
          </div>
        </article>'''"""

assert "        </article>'''\nmain_data_json" in src, "Nie znaleziono kotwicy kart analitycznych!"
src = src.replace("        </article>'''\nmain_data_json", new_cards + "\nmain_data_json", 1)

with open("generate_j22_html_part2_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Wygenerowano generate_j22_html_part2_authentic.py")
