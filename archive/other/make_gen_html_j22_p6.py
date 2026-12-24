with open('generate_j22_html_part5_authentic.py', 'r', encoding='utf-8') as f:
    src = f.read()

src = src.replace("main_data_j22_part5.json", "main_data_j22_part6.json")
src = src.replace("gen_data_j22_part5.json", "gen_data_j22_part6.json")
src = src.replace("Partie 1–5 (skany 1–125 z 143)", "Partie 1–6 (100% woluminu: skany 1–143)")
src = src.replace(
    "Partie 1–5: skany 1–125 z 143 (fol. 1v–84r + metryki) • AP Lublin",
    "Partie 1–6 (100% woluminu): skany 1–143 z 143 (fol. 1v–93r + metryki) • AP Lublin"
)

monografia_p6 = """        </article>
        <article class="card" style="padding: 1.5rem;">
          <h3>XXI. Ekstrakt z protokołu 1771 r. (chałupa Franciszki Zającowej) i transakcja na Podlesiu z 1790 r.</h3>
          <p>Skany <strong>#127–#129</strong> zawierają wszyty ekstrakt z protokołu miejskiego z lipca 1771 r. dotyczący spustoszałej chałupy na podwalu blisko starego kierkutu po zmarłej <strong>Franciszce Zającowej</strong>, nabytej przez <strong>Łukasza i Teresę z Młynarczyków Zdybielów</strong> za 36 złp na koszty pogrzebu (z udziałem cechu kuśnierskiego). Skan <strong>#130</strong> dokumentuje sprzedaż chałupki z zapłóciem na przedmieściu Podlesiu z 15 IV 1790 r. przez <strong>Grzegorza i Katarzynę Żybów</strong> na rzecz <strong>Agnieszki Wilkowej</strong> za 210 złp, z pełną intromisją woźnego <strong>Wojciecha Lublińskiego</strong>.</p>
        </article>
        <article class="card" style="padding: 1.5rem;">
          <h3>XXII. Finalne rozliczenia masy Szubartowskich i Frankiewiczów z lat 1793–1806</h3>
          <p>Skany <strong>#131–#139</strong> zamykają wieloletnie postępowanie spadkowe: percepta 8087 złp z listopada 1793 r. dzieli się na 3843 złp 12 gr dla sukcesorów wójta <strong>Sebastiana Szubartowskiego</strong> oraz 4244 złp dla wierzycieli i sukcesorów <strong>Jana i Barbary z Busiów Frankiewiczów</strong>. Szczegółowa eksplikacja <strong>Jakóba Gąski</strong> (#135) utrwala wypłaty z lat 1794–1805 (w tym pogrzeb <strong>Janowej Szubartowskiej</strong> w 1805 r. i wesele <strong>Agnieszki Drążanówny</strong> w 1799 r.), a <strong>Franciszek Franowski</strong> (#136–#139) rozlicza kwotę 1792 złp i dopłaty dla córek <strong>Drążana</strong>, <strong>Antoniego Kozy</strong> oraz dzieci <strong>Sebastiana Majewskiego</strong> (Jana i Tekli).</p>
        </article>
        <article class="card" style="padding: 1.5rem;">
          <h3>XXIII. Ważenie kotła gorzałczanego (24 V 1793) i zamknięcie księgi w 1827 r.</h3>
          <p>Na skanie <strong>#140</strong> (oraz dublecie #141) odważono 24 V 1793 r. kocioł gorzałczany (93,5 funta czystej miedzi po 4 złp 15 gr) w obecności ławników <strong>Pawła Pielaszkiewicza</strong> i <strong>Andrzeja Zdybiela</strong>. Skan <strong>#142</strong> przynosi końcową klauzulę sędziego pokoju <strong>Fr. Dolińskiego</strong> z 14 VII 1827 r. (Nr 3076), wyjaśniającą, że tom Nr 43 (strony 1–178) zszyto z luźnych akt różnych ksiąg z lat 1664–1807. Skan <strong>#143</strong> to metryka końcowa mikrofilmu AP Lublin nr 110392 z 11 X 1959 r.</p>
        </article>
        <article class="card" style="padding: 1.5rem;">
          <h3>XXIV. Synteza końcowa Jednostki 22 (1664–1807, 100% woluminu)</h3>
          <p>Pełne opracowanie wszystkich 143 skanów (292 unikalne profile genealogiczne, 1014 wystąpień) potwierdza heterogeniczny charakter tego tomu-klocka: od protokołów wójtowskich z lat 1664–1667 (#6–#57) i akt z lat 1771, 1790, 1795–1806 (#58–#75, #127–#130), aż po wielką dokumentację spadkową rodzin <strong>Szubartowskich</strong>, <strong>Bańków</strong>, <strong>Busiów</strong> i <strong>Frankiewiczów</strong> (#76–#126, #131–#141).</p>
        </article>'''"""

analytics_p6 = """        </article>
        <article class="card" style="padding: 1.5rem;">
          <h3>21. Składy sądów miejskich Kraśnika w latach 1771, 1790 i 1793</h3>
          <p>Akta wszyte na końcu poszytu (#127–#130, #140) pozwalają odtworzyć pełne kolegia wójtowsko-radzieckie i ławnicze z lat 1771 (wójt <strong>Sebastian Szubartowski</strong>, prezydent <strong>Józef Paszkiewicz</strong>, burmistrzowie <strong>Piotr Potokiewicz</strong> i <strong>Sebastian Sienkiewicz</strong>) oraz 1790 (wójt <strong>Błażej Chruścielewski</strong>, prezydent <strong>Walenty Pielaszkiewicz</strong>).</p>
        </article>
        <article class="card" style="padding: 1.5rem;">
          <h3>22. Chronologia życia rodzinnego w aktach spadkowych (1787–1807)</h3>
          <p>Zestawienie wypłat Jakóba Gąski (#135) i procesów (#100–#101, #114) wyznacza precyzyjne daty rodzinne: ślub Sebastiana Szubartowskiego z Barbarą z Busiów (1787), zgon Sebastiana (16 VI 1792), pogrzeb Barbary Frankiewiczowej (17 III 1798), wesele Agnieszki Drążanówny (1799) i pogrzeb Janowej Szubartowskiej (1805).</p>
        </article>
        <article class="card" style="padding: 1.5rem;">
          <h3>23. Kodykologia tomu Nr 43 w świetle klauzuli S.P.P. z 1827 r.</h3>
          <p>Klauzula sędziego <strong>Fr. Dolińskiego</strong> (#142) tłumaczy skoki chronologiczne i podwójną numerację kart: księgę złożono w 1827 r. z ocalałych luźnych składek (strony 1–178) z różnych lat (1664–1807), co wyjaśnia m.in. obecność aktu z 1771 r. pomiędzy rozliczeniami z 1793 i 1806 r.</p>
        </article>
        <article class="card" style="padding: 1.5rem;">
          <h3>24. Bilans końcowy Jednostki 22: 143 skany i 292 profile genealogiczne</h3>
          <p>Ukończenie 100% woluminu (Partie 1–6) przyniosło pełną transkrypcję dyplomatyczną 143 skanów (z oznaczeniem dubletów mikrofilmowych #137 i #141), 292 zdeduplikowane profile osobowe (Wariant 2) oraz 1014 poświadczonych źródłowo wystąpień.</p>
        </article>'''"""

assert "        </article>'''\n\nanalytics_html" in src, "Brak markera monografii!"
src = src.replace("        </article>'''\n\nanalytics_html", monografia_p6 + "\n\nanalytics_html", 1)

assert "        </article>'''\nmain_data_json" in src, "Brak markera analytics!"
src = src.replace("        </article>'''\nmain_data_json", analytics_p6 + "\nmain_data_json", 1)

with open('generate_j22_html_part6_authentic.py', 'w', encoding='utf-8') as f:
    f.write(src)

print("Utworzono generate_j22_html_part6_authentic.py.")
