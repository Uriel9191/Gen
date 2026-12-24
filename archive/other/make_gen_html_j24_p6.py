with open("generate_j24_html_part5_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

replacements = [
    ("main_data_j24_part5.json", "main_data_j24_part6.json"),
    ("gen_data_j24_part5.json", "gen_data_j24_part6.json"),
    ("Partie 1–5 (skany 1–125 z 339)", "Partie 1–6 (skany 1–150 z 339)"),
    ("Partie 1–5: skany 1–125 z 339 (fol. 1r–60r + metryki) • AP Lublin", "Partie 1–6: skany 1–150 z 339 (fol. 1r–72r + metryki) • AP Lublin"),
    ("Rozdziały I–XX", "Rozdziały I–XXIV"),
    ("Karty 1–20", "Karty 1–24"),
    ("20 kart analitycznych • 20 rozdziałów syntezy", "24 karty analityczne • 24 rozdziały syntezy"),
]

for old, new in replacements:
    assert old in src, f"Nie znaleziono ciągu: {old}"
    src = src.replace(old, new)

new_chapters = """        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXI: Testament Słomkowskich i spór o sznur po wójcie Marszałkowskim (skany 126–130)</h2>
          <div class="chapter-content">
            <p>Otwarcie Partii 6 (<code>fol. 60v–62v</code>, #126–#130) przynosi dokończenie sprawy spadkowej Chmarowiczowej i inkwizycję <strong>Marcina Budzyńskiego</strong> przeciw <strong>Tomaszowi Kawce</strong> (#126), a przede wszystkim wielowątkowy spór testamentowy z <strong>7 czerwca 1757 r.</strong> między wdową <strong>Teresą Słomkowską</strong> (wspieraną przez opiekuna ławnika <strong>Antoniego Pilaszkiewicza</strong>) a <strong>Antonim Petrykowskim</strong> i jego bratem przyrodnim <strong>Jędrzejem Marowiczem</strong> o testament niegdyś zmarłego <strong>Pawła</strong> i <strong>Kazimierza Słomkowskich</strong> oraz rozliczenia pogrzebowe (<code>50 złp</code>, <code>40 złp</code>, <code>20 złp 18 gr</code>, #127–#130). Na tych samych kartach burmistrz <strong>Łukasz Krzeszowski</strong> i ławnik <strong>Jan Szubartowski</strong> toczyli spór o areszt niwki i „pierwszy sznur na pogrzeb” po zmarłym wójcie <strong>Szymonie Marszałkowskim</strong> (#129–#130).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXII: Pieniądze Leśniowskiej, pobicie Kilianka i sprawa szlachcica Kosteckiego (skany 131–137)</h2>
          <div class="chapter-content">
            <p>Skany #131–#137 (<code>fol. 63r–65v</code>, styczeń–grudzień <strong>1757 r.</strong>) zawierają bogate inkwizycje obyczajowe i majątkowe: sprawę <strong>Macieja Leśniowskiego</strong> przeciw <strong>Tomaszowi Mazurowi</strong> o zniknięcie <code>3 złp 15 gr</code> z chustki <strong>Katarzyny Leśniowskiej</strong> (#131–#132), zeznania w sprawie wieprza <strong>Jana Lubartowskiego</strong> (#132) i nocnego pobicia <strong>Bartłomieja Kilianka</strong> przez <strong>Jędrzeja Jasiona</strong> i <strong>Wojciecha Ćwieka</strong> (#132–#133), upadek <strong>Adama Posuniaka</strong> na saniach (#134), a także gorszącą sprawę szlachcica <strong>Samuela Kosteckiego</strong> w domu <strong>Macieja Frugi</strong> wobec panny <strong>Katarzyny Leśniowskiej</strong> (wraz z dubletem mikrofilmowym karty <code>fol. 65v</code> na #136–#137).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXIII: Dług u Wechny Aronowiczowej, Mendel Turowicz i „worek papierów” Ćwików (skany 138–144)</h2>
          <div class="chapter-content">
            <p>Na kartach <code>fol. 66r–69r</code> (#138–#144) zapisano rozliczenie <code>8 złp</code> długu u Żydówki <strong>Wechny Aronowiczowej</strong> (#138), bójkę w gospodzie u <strong>Stouskiej</strong> między <strong>Wojciechem Marszałkowskim</strong> a <strong>Antonim Okoniem</strong> (#138–#139), świadectwo starozakonnego <strong>Mendla Turowicza</strong> w zatargu żon <strong>Stanisława Bryszkiewicza</strong> i <strong>Jana Szubartowskiego</strong> (#139), manifestację braci <strong>Antoniego i Matyasza Wilczyńskich</strong> na opieszałość kancelarii pisarza Bryszkiewicza (#140), przysięgę <strong>Antoniego Kottona</strong> o <code>15 złp</code> (#141), humanitarne rozłożenie długu <code>6 złp</code> wdowie <strong>Adamowej</strong> „jako sierocie” na rzecz <strong>Szymona Berusia</strong> (#142) oraz proces <strong>Jana Pyszki</strong> przeciw <strong>Marcinowej Ćwikowej</strong> i <strong>Wojciechowi Ćwiekowi</strong> o porwany worek dokumentów ze stodoły (#143–#144).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXIV: Ćwierć Luszkowska, kramnica Herszka za 16 dukatów i kahał Leyzorowicza (skany 145–150)</h2>
          <div class="chapter-content">
            <p>Ostatnia sekwencja Partii 6 (#145–#150, <code>fol. 69v–72r</code>) obejmuje sprawę <strong>Mikołaja Nowaka</strong> przeciw <strong>Wojciechowi Pałce</strong> o groźbę podpalenia (#145), kupno ćwierci roli <em>Luszkowskiej</em> przez <strong>Wawrzyńca Starobrata</strong> od <strong>Antoniego Trypraka</strong> (#146), ostry list protestacyjny do Magistratu przeciw pisarzowi <strong>Stanisławowi Bryszkiewiczowi</strong> (#147), manifestację przeciw żydowskiemu mistrzowi ciesielskiemu <strong>Haimowi</strong> oraz intromisję Żyda <strong>Herszka</strong> z żoną <strong>Chawą</strong> w kramnicę na rynku nabytą od wdowy <strong>Haymkowej</strong> za <code>16 czerwonych złotych</code> (#148–#149), odesłanie sporu o <code>35 złp</code> przez starszego kahalnego <strong>Leyzorowicza</strong> do sądu wójtowskiego (#149), a także obdukcję <strong>Wojciecha Ćwieka</strong> pobitego przez <strong>Pełków</strong> i areszt synów <strong>Tomasza i Wawrzyńca Pilaszkiewiczów</strong> przeciw ojcu <strong>Grzegorzowi</strong> (#150).</p>
          </div>
        </article>'''"""

old_chapters_end = "        </article>'''\n\nanalytics_html"
assert old_chapters_end in src, "Nie znaleziono końca rozdziałów syntezy"
src = src.replace(old_chapters_end, new_chapters + "\n\nanalytics_html", 1)

new_cards = """        </article>
        <article class="analytic-card">
          <h2 class="card-title">📜 21. Testament Słomkowskich i spadek po wójcie Marszałkowskim (#127–#130)</h2>
          <div class="card-content">
            <p>Wieloletni spór <strong>Teresy Słomkowskiej</strong> i opiekuna <strong>Antoniego Pilaszkiewicza</strong> z <strong>Antonim Petrykowskim</strong> (#127–#130) oraz sprawa „pierwszego sznura na pogrzeb” po śmierci wójta <strong>Szymona Marszałkowskiego</strong> (#129–#130) ukazują procedury opiekuńcze i testamentowe w Kraśniku.</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">⚖️ 22. Konflikt stanowy Macieja Frugi ze szlachcicem Kosteckim i dublet fol. 65v (#135–#137)</h2>
          <div class="card-content">
            <p>Zeznania <strong>Grzegorza Boczkowskiego</strong> o wyproszeniu szlachcica <strong>Samuela Kosteckiego</strong> z domu mieszczanina <strong>Macieja Frugi</strong> (#135–#137, dublet mikrofilmowy karty <code>fol. 65v</code> na #136–#137) dokumentują napięcia obyczajowe między szlachtą a mieszczaństwem.</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">📂 23. Folga dla „sieroty” Adamowej i worek papierów ze stodoły (#142–#144)</h2>
          <div class="card-content">
            <p>Sąd miejski rozłożył wdowie <strong>Adamowej</strong> dług <code>6 złp</code> na raty po <code>2 złp</code> rocznie wobec <strong>Szymona Berusia</strong> „jako sierocie” (#142), zaś <strong>Jan Pyszka</strong> dochodził od <strong>Ćwików</strong> zwrotu całego worka dokumentów porwanych ze stodoły (#143–#144).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">✡️ 24. Żydowski mistrz ciesielski Haim, kramnica za 16 dukatów i kahał Leyzorowicza (#148–#150)</h2>
          <div class="card-content">
            <p>Źródła z 1759 r. potwierdzają istnienie żydowskiego magistra ciesielskiego <strong>Haima</strong> (#148), rynek nieruchomości żydowskich (kramnica <strong>Herszka</strong> za <code>16 dukatów</code>, #148–#149) oraz współpracę starszego kahalnego <strong>Leyzorowicza</strong> z sądem wójtowskim (#149).</p>
          </div>
        </article>'''"""

old_cards_end = "        </article>'''\nmain_data_json"
assert old_cards_end in src, "Nie znaleziono końca kart analitycznych"
src = src.replace(old_cards_end, new_cards + "\nmain_data_json", 1)

with open("generate_j24_html_part6_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Utworzono generate_j24_html_part6_authentic.py")
