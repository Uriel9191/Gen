with open("generate_j23_html_part5_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

replacements = [
    ("main_data_j23_part5.json", "main_data_j23_part6.json"),
    ("gen_data_j23_part5.json", "gen_data_j23_part6.json"),
    ("Partie 1–5 (skany 1–125 z 360)", "Partie 1–6 (skany 1–150 z 360)"),
    ("Partie 1–5: skany 1–125 z 360 (fol. 1r–61r + metryki) • AP Lublin", "Partie 1–6: skany 1–150 z 360 (fol. 1r–73v + metryki) • AP Lublin"),
    ("Rozdziały I–XX", "Rozdziały I–XXIV"),
    ("Karty 1–20", "Karty 1–24"),
    ("20 kart analitycznych • 20 rozdziałów syntezy", "24 karty analityczne • 24 rozdziały syntezy"),
]

for old, new in replacements:
    assert old in src, f"Nie znaleziono ciągu: {old}"
    src = src.replace(old, new)

new_chapters = """        </article>
        <article class="synteza-card">
          <h3>XXI. Wyrok w sprawie wygonu na Górach i spory mieszczan (VII–VIII 1682)</h3>
          <p>Skany #126–#132 zamykają letnią serię akt z 1682 r.: wyrok skazujący Wojciecha Grzymka i Tomasza Jaszka na 10 grzywien i przywrócenie 80-łokciowego wygonu na Górach (#126), oddalenie pretensji tkacza Kazimierza Rosyńskiego do ogrodu Elżbiety Krubewicowej (#126–#127), wyrok na Wojciecha Boczkowica w bójce z Kmiegą i Studzickim (#128–#130), obdukcję Zofii Skrzypkowej przeciwko rajcy Marcinowi Sitarskiemu (#130–#131) oraz świadectwo podróży furmana Marka Żyda na jarmark do Szczebrzeszyna za 5 złp (#132).</p>
        </article>
        <article class="synteza-card">
          <h3>XXII. Kwitacja opiekunów Rogalewskich i protestacja cechu szewskiego (1681)</h3>
          <p>Skany #133–#138 oraz #140 dokumentują rozliczenia jesienią 1681 r.: formalną kwitację Jana Rogalewskiego i jego siostry Agnieszki (żony szewca Grzegorza Strzyżowskiego) dla czterech opiekunów z wydania roli ku wsi Budzyń (#134–#135) oraz kwitację kuśnierza Józefa Grotha z 80 złp za ogród na Podlesiu (#138). Skany #137 i #140 ukazują życie cechowe i kościelne: protestację cechu szewskiego (cechmistrzowie Stanisław Sołecki i Wojciech Zaziębkowicz?) przeciwko mularzowi Jakubowi z Opola (#137) oraz skazanie organisty Grzegorza Zagórskiego na 10 grzywien za nieposłuszeństwo proboszczowi (#140).</p>
        </article>
        <article class="synteza-card">
          <h3>XXIII. Tumulty miejskie i sprawy obyczajowe z początku 1680 r.</h3>
          <p>Od fol. 69r (#141–#148) księga cofa się do zimy 1680 r. Na plan pierwszy wysuwają się pięciokrotna protestacja mieszczan i rajcy Jana Barankowica przeciwko Stanisławowi Różyckiemu o tumult i pobicia w izbie radzieckiej (#145–#147), skarga Piotra Tokarza przeciwko Pawłowi Kłopotkowi o ujęcie panieństwa Mariny Tokarzówny (10 grzywien za wianek, #142–#143), spór Sebastiana Dubaja o 50 złp w domu Zelmana Żyda (#143–#144) oraz brutalne pobicie rodziny Łetyków przez Józefa Rabaka (#148–#149).</p>
        </article>
        <article class="synteza-card">
          <h3>XXIV. Włamanie do klasztoru Kanoników Regularnych i kradzież alembika (IV 1680)</h3>
          <p>Skany #149–#150 przynoszą zapis głośnego procesu kryminalnego z 5 kwietnia 1680 r., w którym Proboszcz i Konwent Kraśnicki oskarżyli Stanisława Wojcika Kowalczyka oraz zbiegłego Perdziaka o nocne włamanie do klasztoru przy użyciu skradzionych kluczy i zabranie siekier, żelaza od kół, piwa, gorzałki oraz alembika klasztornego (ukrytego w stajni). Kowalczyk przyznał się do winy i został zatrzymany w więzieniu (#150).</p>
        </article>'''"""

old_chapters_end = "        </article>'''\n\nanalytics_html"
assert old_chapters_end in src, "Nie znaleziono końca rozdziałów syntezy"
src = src.replace(old_chapters_end, new_chapters + "\n\nanalytics_html", 1)

new_cards = """        </article>
        <article class="analytics-card">
          <h3>21. Życie cechowe Kraśnika: szewcy, kuśnierze i winiarze</h3>
          <p>Akta z lat 1680–1681 utrwalają strukturę i obyczaje rzemieślnicze: cech szewski z cechmistrzami Stanisławem Sołeckim i Wojciechem Zaziębkowiczem? broniący swojej godności przed przybyszem z Opola (#137), kuśnierza Józefa Grotha (#137–#138) oraz winiarza Wojciecha Chudzika (#141).</p>
        </article>
        <article class="analytics-card">
          <h3>22. Powiązania handlowe ze Szczebrzeszynem i winiarnia szpitalna</h3>
          <p>Zeznanie Sebastiana Paluchowica (#132) poświadcza wyjazdy furmańskie kraśnickich Żydów na jarmarki do Szczebrzeszyna (koszt najmu furmana 5 złp), a proces organisty Grzegorza Zagórskiego (#140) informuje o funkcjonowaniu winiarni szpitalnej przy konwencie.</p>
        </article>
        <article class="analytics-card">
          <h3>23. Kradzież klasztornego alembika i siekier (1680)</h3>
          <p>Proces Stanisława Wojcika Kowalczyka i zbiegłego Perdziaka (#149–#150) odsłania wyposażenie gospodarcze klasztoru Kanoników Regularnych (alembik gorzelniany, zapasy piwa, żelazo kołodziejskie) oraz lokalne paserstwo (sprzedaż siekiery za 2 złp).</p>
        </article>
        <article class="analytics-card">
          <h3>24. Ewolucja rodzinna Rogalewskich, Tokarzów i Różyckich</h3>
          <p>Zestawienie akt z lat 1680–1682 pozwala odtworzyć losy Agnieszki Rogalewskiej (żony szewca Grzegorza Strzyżowskiego, #134, #138, #144), Mariny Tokarzówny (#142–#143) oraz strukturę władzy starościńskiej (wzmianka starosty Jakuba Sobieszowskiego na #149).</p>
        </article>'''"""

old_cards_end = "        </article>'''\nmain_data_json"
assert old_cards_end in src, "Nie znaleziono końca kart analitycznych"
src = src.replace(old_cards_end, new_cards + "\nmain_data_json", 1)

with open("generate_j23_html_part6_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Utworzono generate_j23_html_part6_authentic.py")
