# -*- coding: utf-8 -*-
with open("generate_j21_html_part21_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

src = src.replace("main_data_j21_part21.json", "main_data_j21_part22.json")
src = src.replace("gen_data_j21_part21.json", "gen_data_j21_part22.json")
src = src.replace("Partie 1–21 (skany 1–525 z 606)", "Partie 1–22 (skany 1–550 z 606)")
src = src.replace("Partie 1–21: skany 1–525 z 606 (fol. 1r–265r) • AP Lublin", "Partie 1–22: skany 1–550 z 606 (fol. 1r–278r) • AP Lublin")

new_chapters = """        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LXXXV: Akta Października 1684 r., Dyspozycja Spadkowa Katarzyny Zdebikowej i Kodykologiczny Przeskok do Roku 1662 (skany 526–530)</h2>
          <div class="chapter-content">
            <p>Początek Partii 22 (<code>fol. 265v–267v</code>) zamyka jesienne wpisy <strong>1684 r.</strong>: obdukcje wzajemnych ran <strong>Stanisława Pochwaty</strong> i <strong>Adama Foxa</strong> z udziałem <strong>Stanisława Rożeńskiego</strong> (<code>#526–#527</code>), spór <strong>Wojciecha Dziewanowskiego</strong> z <strong>Błażejem i Marianną Kobieszowskimi</strong> o kontusz wartości <code>30 złp</code> zatrzymany przed sześciu laty w Lublinie (<code>#527–#528</code>) oraz wpisaną na <code>fol. 267r–267v</code> dyspozycję spadkową z 21 kwietnia <strong>1684 r.</strong>, w której chora <strong>Katarzyna Zdebikowa</strong> przekazała synowi <strong>Tomaszowi Zdebikowi</strong> ćwierć roli obciążoną <code>50 złp</code> wyderkaufu dla <strong>Bractwa Różańca Świętego</strong>, dzieląc wartość gruntu na <code>6</code> części między siebie i dzieci (<strong>Tomasza</strong>, <strong>Katarzynę Chudzikową</strong>, <strong>Annę</strong>, <strong>Jana</strong> i <strong>Szymona</strong>, <code>#529–#530</code>). Bezpośrednio po tej karcie księga cofa się o 22 lata wstecz — karty <code>fol. 268r–277v</code> (<code>#531–#549</code>) to zwarta, zachowana składka z okresu styczeń–marzec <strong>1662 r.</strong></p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LXXXVI: Wielka Elekcja Władz Miejskich i Cechów Kraśnika z 10 Stycznia 1662 r. (skan 531)</h2>
          <div class="chapter-content">
            <p>Karta <code>fol. 268r</code> (<code>#531</code>) zawiera kompletny protokół uroczystej elekcji magistratu i starszyzny cechowej z 10 stycznia <strong>1662 r.</strong> odbytej w domu wójta <strong>Wojciecha Janaszkowica</strong> z ramienia wojewody sandomierskiego <strong>Jana Zamoyskiego</strong> i tenutariusza <strong>Bartłomieja Sarmułtowskiego</strong>. Na rajców rezydentów powołano <strong>Wojciecha Szafrankowica</strong>, <strong>Walentego Thazkę [Tharzkę?]</strong>, <strong>Błażeja Kołodziejczyka</strong> i <strong>Marcina Sitarskiego</strong> (który objął burmistrzostwo wraz z <strong>Janem Reikiettem [Reichetem?]</strong>). Skład ławy utworzyli: <strong>Marcin Starzyński</strong>, <strong>Stanisław Szczurkowic</strong>, <strong>Jan Chudzikowic</strong>, <strong>Grzegorz Fox</strong> (także asesor trybunalski w Zamościu i egzaktor dochodów miejskich), <strong>Stanisław Cichoń</strong> i <strong>Stanisław Nawrocki</strong>. Odnotowano ponadto pięciu cechmistrzów (kuśnierzy <strong>W. Thazkę</strong>, szewców <strong>B. Kołodziejczyka</strong>, krawców <strong>Lentę [Pentę?]</strong>, kowali <strong>B. Dąbrowskiego</strong>, tkaczy <strong>S. Balusika [Batusika]</strong>) oraz egzaktorów publicznych (<strong>W. Zarębka</strong> i <strong>Ł. Baczana</strong>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LXXXVII: Pobicie Sług Miejskich przez Żydów przy Poborze Podatków i Spory Sąsiedzkie 1662 r. (skany 532–544, 548–549)</h2>
          <div class="chapter-content">
            <p>Akta ze stycznia–marca <strong>1662 r.</strong> rzucają jaskrawe światło na trudności skarbowe i porządkowe w Kraśniku tuż po wojnach połowy XVII w. Dnia 1 lutego burmistrz <strong>Marcin Sitarski</strong> oprotestował pobicie trzech sług miejskich (<strong>Stanisława Jastrzębskiego</strong>, <strong>Łukasza Rzepki</strong> i <strong>Jakuba Łokcia</strong>) przez <strong>Icka Łobodę</strong> i <strong>Dawida Rzeźnika</strong> podczas egzekucji podatków prowadzonej przez <strong>Grzegorza Foxa</strong> (<code>#534–#535</code>), a 15 marca zeznawali świadkowie (<strong>Maciej Konieca</strong> i <strong>Jan Zacharski</strong>) w sprawie podobnego zajścia u <strong>Żyda Lejby</strong> (<code>#549</code>). W tym samym okresie rajca <strong>Maciej Tharzka</strong> i prepozyt szpitala św. Ducha ks. <strong>Grzegorz Cichoprawic</strong> egzekwowali wyderkaufy szpitalne od <strong>Stanisława Ćwieczki</strong> (<code>#532, #534</code>), rajcowie <strong>Tharzka i Wojciech Kurzowic</strong> uzyskali intromisję trybunalską z Zamościa w dobra <strong>Pawła Kozyckiego</strong> na ul. Lubelskiej na <code>55 złp</code> (<code>#538, #540, #543–#544</code>), a <strong>Wojciech Szafrankowic</strong> procesował się z wdową <strong>Maryną Kwaszowicą</strong> o <code>61 złp</code> długu na niwce <em>Foxowskiej</em> (<code>#540–#543</code>). Na <code>fol. 272v–273r</code> wpisano także obdukcję pobitego w karczmie u Żydówki w <strong>Budzyniu</strong> poddanego <strong>Stanisława Bańki</strong>, z cytacją <em>Speculum Saxonum</em> (<code>#539–#540</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LXXXVIII: Sprawa Zaginionej 5-letniej Maryny Szynglówny, Sprzedaż Domu na ul. Kościelnej i Powrót do Roku 1683 (skany 545–550)</h2>
          <div class="chapter-content">
            <p>Jednym z najbardziej poruszających wpisów składki z <strong>1662 r.</strong> jest proces z 3 marca wytoczony przez ciotkę <strong>Zofię Orłową [Ortową?]</strong> i jej opiekuna <strong>Pawła Jurka</strong> przeciwko <strong>Szymonowi Szynglowi</strong> o zaginięcie 5-letniej sieroty <strong>Maryny Szynglówny</strong> i przejęcie majątku po jej zmarłych rodzicach <strong>Stanisławie i Elżbiecie Szynglach</strong>; sąd nakazał pozwanemu poszukiwać dziecka i przywozić atestacje z odwiedzonych wsi i miast oraz zdać rachunek z dóbr sierocych (<code>#545–#546</code>). Dnia 13 marca <strong>Andrzej i Anna Miedziankowie</strong> sprzedali szl. <strong>Grzegorzowi i Marice Onaszkowicom</strong> dom na ulicy Kościelnej za <code>130 złp</code> (<code>#546–#547</code>). Na ostatnim skanie partii (<code>fol. 278r</code>, <code>#550</code>) księga opuszcza składkę z 1662 r. i powraca do roku <strong>1683</strong> (areszt <strong>Wojciecha Chudzika</strong> i jego żony <strong>Katarzyny Zdebikówny</strong> na ćwierci roli Zdebiowskiej przeciw <strong>Tomaszowi Zdebikowi</strong>).</p>
          </div>
        </article>'''"""

assert "        </article>'''\n\nanalytics_html" in src, "Nie znaleziono kotwicy monografii!"
src = src.replace("        </article>'''\n\nanalytics_html", new_chapters + "\n\nanalytics_html", 1)

new_cards = """        </article>

        <article class="analytic-card">
          <h2 class="card-title">🕰️ 85. Odkrycie Kodykologiczne: Zachowana Składka z Roku 1662 (fol. 268r–277v, skany #531–#550)</h2>
          <div class="card-content">
            <p>Między wpisami z <strong>1684 r.</strong> (<code>#530</code>) a powrotem do roku <strong>1683</strong> (<code>#550</code>) w księdze J21 zachowała się 19-kartowa składka ze stycznia–marca <strong>1662 r.</strong> (<code>#531–#549</code>), dokumentująca ustrój Kraśnika i jego mieszkańców o ponad dwie dekady wcześniej niż główny zrąb woluminu.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🏛️ 86. Kompletny Skład Władz Miejskich i Pięciu Cechów Kraśnika w 1662 r. (skan #531)</h2>
          <div class="card-content">
            <p>Protokół elekcji z 10 I <strong>1662 r.</strong> z ramienia wojewody <strong>Jana Zamoyskiego</strong> i tenutariusza <strong>B. Sarmułtowskiego</strong> wymienia pełną obsadę rady (<strong>W. Szafrankowic</strong>, <strong>W. Thazka</strong>, <strong>B. Kołodziejczyk</strong>, <strong>M. Sitarski</strong>), wójta (<strong>W. Janaszkowic</strong>), ławy (m.in. <strong>St. Nawrocki</strong> i <strong>G. Fox</strong>) oraz starszyzny pięciu cechów (kuśnierze, szewcy, krawcy, kowale, tkacze).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">👧 87. Sprawa Zaginionej 5-letniej Sieroty Maryny Szynglówny (3 III 1662, skany #545–#546)</h2>
          <div class="card-content">
            <p>Wyjątkowy dekret opiekuńczy w sporze <strong>Zofii Orłowej [Ortowej?]</strong> przeciw <strong>Szymonowi Szynglowi</strong> o zaginięcie 5-letniej bratanicy po przejęciu jej majątku: sąd zobowiązał pozwanego do czynnego poszukiwania dziecka po wsiach i miastach z obowiązkiem przynoszenia pisemnych atestacji oraz ścisłego rozliczenia dóbr sierocych.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">⚔️ 88. Konflikty Podatkowe ze Społecznością Żydowską i Cytacja Speculum Saxonum (skany #534–#535, #539–#540, #549)</h2>
          <div class="card-content">
            <p>Składka z <strong>1662 r.</strong> przynosi obdukcję trzech sług miejskich pobitych przy egzekucji podatków u Żydów <strong>Icka Łobody</strong> i <strong>Dawida Rzeźnika</strong> (<code>#535</code>), zajście przy poborze u <strong>Żyda Lejby</strong> (<code>#549</code>) oraz sprawę pobicia w karczmie żydowskiej w <strong>Budzyniu</strong> z bezpośrednim powołaniem na <em>Speculum Saxonum Lib. 2 Artic. 13</em> (<code>#539–#540</code>).</p>
          </div>
        </article>'''"""

assert "        </article>'''\nmain_data_json" in src, "Nie znaleziono kotwicy kart analitycznych!"
src = src.replace("        </article>'''\nmain_data_json", new_cards + "\nmain_data_json", 1)

with open("generate_j21_html_part22_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Wygenerowano generate_j21_html_part22_authentic.py")