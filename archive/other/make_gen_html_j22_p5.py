with open('generate_j22_html_part4_authentic.py', 'r', encoding='utf-8') as f:
    src = f.read()

src = src.replace("main_data_j22_part4.json", "main_data_j22_part5.json")
src = src.replace("gen_data_j22_part4.json", "gen_data_j22_part5.json")
src = src.replace("Partie 1–4 (skany 1–100 z 143)", "Partie 1–5 (skany 1–125 z 143)")
src = src.replace(
    "Partie 1–4: skany 1–100 z 143 (fol. 1v–68r + metryki) • AP Lublin",
    "Partie 1–5: skany 1–125 z 143 (fol. 1v–84r + metryki) • AP Lublin"
)

monografia_p5 = """        </article>
        <article class="card" style="padding: 1.5rem;">
          <h3>XVII. Proces z lat 1792–1793, taksy przysięgłych rzemieślników i licytacja majątku Szubartowskich</h3>
          <p>Skany <strong>#101–#107</strong> i <strong>#117</strong> dokumentują pierwotną fazę postępowania po zgonie wójta <strong>Sebastiana Szubartowskiego</strong> (16 VI 1792 r.) oraz powtórnym małżeństwie wdowy <strong>Barbary z Busiów</strong> z <strong>Janem Frankiewiczem</strong>. Zespół 8 przysięgłych taksatorów miejskich (malarz <strong>Jakób Bożek</strong>, ślusarz <strong>Jakób Wiśniewski</strong>, kowal <strong>Andrzej Baraniewicz</strong>, stolarz <strong>Michał Tokarski</strong>, cieśla <strong>Antoni Gąska</strong> i in.) wycenił domostwo w rynku na 3956 złp, które w licytacji podbito do 4000 złp (<strong>Jakób Gąska</strong>) i 4050 złp (<strong>Rabin Kraśnicki</strong>).</p>
        </article>
        <article class="card" style="padding: 1.5rem;">
          <h3>XVIII. Inwentarze ruchomości, zastawy żydowskie i klauzula delegata J. Przyłuskiego (9 VI 1793)</h3>
          <p>Skany <strong>#104, #108–#114, #118–#122</strong> zawierają szczegółowe inwentarze ruchomości (odzież, miedź, cyna, pszczoły, 22 obrazy, narzędzia) u <strong>Wojciecha Nowaka</strong>, <strong>Wojciecha Kępy</strong>, <strong>Wojciecha Busia</strong> (brata Barbary) i <strong>Jakóba Gąski</strong> oraz taksę fantów u wierzycieli żydowskich (392 złp 5 gr). Klauzula delegata <strong>J. Przyłuskiego</strong> (#114) jednoznacznie rozstrzyga pochodzenie Barbary z rodziny Busiów.</p>
        </article>
        <article class="card" style="padding: 1.5rem;">
          <h3>XIX. Dekret sądowy wierzytelności z 1793 r. i kompensaty licytacyjne</h3>
          <p>Dekret na skanach <strong>#115–#116</strong> weryfikuje roszczenia kilkudziesięciu wierzycieli: redukuje m.in. skrypt <strong>Abrama Herszkowicza</strong> z 720 złp do 263 złp 15 gr, potwierdza kartę dłużną <strong>Wojciecha i Agnieszki Nowaków</strong> z 14 VII 1791 r. na 769 złp oraz zasądza należności parobkom <strong>Franciszkowi Dymkowi</strong> i <strong>Tomaszowi Dziadziakowi</strong>. Skany <strong>#123–#124</strong> rozliczają kompensaty za wylicytowane niwki i winiarnię oraz wpłaty do kasy miejskiej z 26 IX 1793 r.</p>
        </article>
        <article class="card" style="padding: 1.5rem;">
          <h3>XX. Podział siedmiu sched sukcesorskich po Szubartowskim (1793)</h3>
          <p>Skan <strong>#125</strong> (<em>fol. 84r</em>) zamyka etap likwidacji majątku wykazem siedmiu działów spadkowych (<em>Sukcessorom Sched</em>) na łączną kwotę 3643 złp 2 gr 12: dla <strong>Franciszka Załaszowskiego [?]</strong> (640 złp 17 gr), <strong>Maryanny</strong> (640 złp 29 gr), <strong>Agnieszki</strong> (427 złp 5 gr), <strong>Sebastiana</strong> (427 złp 5 gr), <strong>Macieja</strong> (427 złp 5 gr), <strong>Józefa</strong> (640 złp 17 gr) i <strong>Apolonii Bańczynej [Bańkowej?]</strong> (640 złp 17 gr).</p>
        </article>'''"""

analytics_p5 = """        </article>
        <article class="card" style="padding: 1.5rem;">
          <h3>17. Skład społeczno-zawodowy taksatorów miejskich Kraśnika (1793)</h3>
          <p>Akta taksacji z 9 VI 1793 r. (#107, #117) wymieniają imiennie 8 przysięgłych biegłych różnych specjalności (malarza, ślusarza, kowala, stolarza, cieślę), stanowiąc rzadkie źródło do historii rzemiosła i wyceny budownictwa mieszczańskiego końca XVIII w.</p>
        </article>
        <article class="card" style="padding: 1.5rem;">
          <h3>18. Topografia i rynek nieruchomości wokół rynku kraśnickiego</h3>
          <p>Szczegółowe opisy murowanego domostwa w rynku (piwnice, izba murowana, drewniana izdebka z alkierzem), winiarni ze szlachtuzem i studnią oraz pięciu niwek (Słomkowska, Bańkowska, Wolakowska, Madejska, Marszałkowska) obrazują skalę majątku wójtowskiego (#105, #107, #110).</p>
        </article>
        <article class="card" style="padding: 1.5rem;">
          <h3>19. Mechanizm sądowej redukcji długów i kompensat licytacyjnych</h3>
          <p>Porównanie roszczeń wierzycieli z dekretem sądowym (#115–#116) i rozliczeniem kompensat (#123–#124) pokazuje, jak urząd miejski redukował nieudokumentowane skrypty i potrącał wierzytelności z ceny nabytych na licytacji gruntów.</p>
        </article>
        <article class="card" style="padding: 1.5rem;">
          <h3>20. Rozwikłanie genealogii Barbary z Busiów i 7 sched spadkowych</h3>
          <p>Klauzula z 9 VI 1793 r. (#114) i obecność brata <strong>Wojciecha Busia</strong> (#109) rozstrzygają panieńskie nazwisko żony wójta Sebastiana Szubartowskiego i Jana Frankiewicza (z Busiów), a tabela sched (#125) ujawnia krąg 7 sukcesorów.</p>
        </article>'''"""

assert "        </article>'''\n\nanalytics_html" in src, "Brak markera monografii!"
src = src.replace("        </article>'''\n\nanalytics_html", monografia_p5 + "\n\nanalytics_html", 1)

assert "        </article>'''\nmain_data_json" in src, "Brak markera analytics!"
src = src.replace("        </article>'''\nmain_data_json", analytics_p5 + "\nmain_data_json", 1)

with open('generate_j22_html_part5_authentic.py', 'w', encoding='utf-8') as f:
    f.write(src)

print("Utworzono generate_j22_html_part5_authentic.py.")
