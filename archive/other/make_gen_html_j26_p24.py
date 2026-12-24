from pathlib import Path

src_path = Path("/home/ubuntu/workspace/Gen/generate_j26_html_part23_authentic.py")
dst_path = Path("/home/ubuntu/workspace/Gen/generate_j26_html_part24_authentic.py")

text = src_path.read_text(encoding="utf-8")

replacements = [
    ("main_data_j26_part23.json", "main_data_j26_part24.json"),
    ("gen_data_j26_part23.json", "gen_data_j26_part24.json"),
    ("Partie 1–23 (skany 1–575 z 835)", "Partie 1–24 (skany 1–600 z 835)"),
    (
        "Partie 1–23: skany 1–575 z 835 (metryki, okładka, fol. 1r–282r) • AP Lublin",
        "Partie 1–24: skany 1–600 z 835 (metryki, okładka, fol. 1r–294r) • AP Lublin",
    ),
    ("Rozdziały I–XCII", "Rozdziały I–XCVI"),
    ("Karty 1–92", "Karty 1–96"),
    (
        "92 karty analityczne • 92 rozdziały syntezy",
        "96 kart analitycznych • 96 rozdziałów syntezy",
    ),
]

for old, new in replacements:
    assert old in text, f"Brak kotwicy: {old}"
    text = text.replace(old, new)

new_chapters = """        </article>
        <article id="rozdzial-93" class="chapter-card">
          <h3>Rozdział XCIII. Spory o ławki w synagodze, pokuta kościelna Tomasza Tyrawskiego i zalana piwnica (koniec 1731 r., #576–#582)</h3>
          <p>Otwarcie Partii 24 (<code>fol. 282v–285v</code>) ukazuje gęstą mozaikę spraw obyczajowych, wyznaniowych i dyscyplinarnych z grudnia 1731 r. Na #576–#577 Rochla Ayzykowiczowa spierała się z Sarą Wigdorowiczową oraz jej zięciem arendarzem Herszynem Bryniowiczem o dwie ławki w synagodze męskiej i białogłowskiej (wcześniej sprzedane za 180 zł Lewkowi Białemu). Wpis #578 przynosi rzadki wyrok o charakterze pokutno-kościelnym: Tomasz Tyrawski za bicie żony i znieważenie obrazu Bożego został skazany na oddanie pół kamienia łoju przed Wielki Ołtarz, leżenie w kapie przez pięć niedziel, 6 zł grzywny i 3 dni więzienia; na tej samej karcie Wojciech Piotrowczyk, Szymon Młynarczyk i Bartosz Rzadkowski poręczyli krzyżykami za Wawrzyńca Kozę o 20 tynfów.</p>
          <p>Na #579–#580 Piotr Potokowicz zaskarżył Adama Posoniackiego o rzucenie szklanką w rycerskiej izbie u Maryanki, na #581 Błażej Kamieński ze Strusiewicz dochodził krowy przy udziale świadectwa od Księdza Prałata Kanonika Zamoyskiego, a na #582 wdowa Niewierna Łochowa wniosła wizję o zalanie nowo wymurowanej piwnicy przez zaniedbaną chałupę Balcerowej Kaźmierskiej.</p>
        </article>
        <article id="rozdzial-94" class="chapter-card">
          <h3>Rozdział XCIV. Początek 1732 r.: zatarg rabina z syndykiem, zerwane zaręczyny Słomkowskiego i Towarzystwo Skarbowe (#583–#588)</h3>
          <p>Od <code>fol. 286r</code> (#583) księga przechodzi w rok 1732 (przy czym dolna część #583 zawiera jeszcze wpisy z końca 1731 r., w tym egzekucję na Wawrzyńcu Kozie 126 zł 20 gr za kotły skradzione przez syna w Janowie, spłaconą 16 zł gotówką i 6 sztukami bydła za 110 zł na #584). Na #585 starszy rabin Wigdor Leybusiowicz wniósł protestację przeciw starszemu syndykowi synagogi kraśnickiej Majerowi o napaść na rynku i utratę 8 talarów bitych.</p>
          <p>Szczegółowy wgląd w obyczajowość przedślubną daje sprawa Kazimierza Słomkowskiego przeciw Janowi Zdybowi i jego zięciowi Wojciechowi Wilczyńskiemu o zerwanie słowa małżeńskiego z Anną Zdybówną, zakończona ugodą na 24 zł i podpisem z krzyżykiem Słomkowskiego (#584–#586). Na #587–#588 sąd skazał Wawrzyńca i Krzysztofa Nowaczków za bójkę z Towarzystwem Skarbu Solnego J.K.M., a Mosiek Chomiowicz i Chaja Nachymowiczówna sprzedali dom Mośkowi Eliaszowiczowi i Sianie Nachymowiczównie za 450 zł.</p>
        </article>
        <article id="rozdzial-95" class="chapter-card">
          <h3>Rozdział XCV. Dublet fol. 289r, surowy wyrok za zniewagę sądu i apelacje żydowskie (#589–#594)</h3>
          <p>Karty <code>fol. 289r–291r</code> (przy czym #590 stanowi dublet mikrofilmowy karty <code>fol. 289r</code> ze skanu #589) przynoszą jeden z najsurowszych wyroków dyscyplinarnych w woluminie. W sporze Jana Małborskiego przeciw wdowie Janowej Chudzikowej sąd uznał, że Chudzikowa i jej siostra Zofia bezprawnie pozywały do Lublina i publicznie znieważyły urząd miejski słowami <em>«Chłopi skurwysyny będą Sędziami»</em> — za co skazano Chudzikową na 3 dni więzienia i 100 plag rózgami (#591).</p>
          <p>Równocześnie odnotowano konflikt Leszka Abramowicza z Mendlem Abramowiczem o pobicie na rynku i wyrwanie pejsa (#593), zlecenie pisarzowi Andrzejowi Sadowskiemu z rozkazu Pana Administratora o wstrzymanie pisma starszych synagogi dla Zelmana Żyda lubelskiego aż do rozprawy komisarskiej (#593–#594), oraz proces Leybusia Ayzykowicza przeciw Matyjaszowi Strudze o żyto i owies (#592, #594).</p>
        </article>
        <article id="rozdzial-96" class="chapter-card">
          <h3>Rozdział XCVI. Bójka pisarza Sadowskiego z Gołantem, winiarnia Ozyjasza i spór o dziedziczenie ławek (#595–#600)</h3>
          <p>Zamykające Partię 24 karty <code>fol. 291v–294r</code> ukazują napięcia personalne wewnątrz kancelarii i w środowisku kupieckim w lutym 1732 r. Wojciech Gołant wniósł obdukcję rany głowy zadanej laską przez pisarza przysięgłego Andrzeja Sadowskiego (#595), podczas gdy świadek Stanisław Dębek zeznał, że to Gołant wyzwał Sadowskiego od złodziei w domu Wojciecha Jasiewicza i rzucił nim o podłogę (#598); sąd nakazał Sadowskiemu opatrzyć i przeprosić Gołanta, zostawiając sprawę o zniewagę na drodze prawa (#599).</p>
          <p>Ponadto Maryasz Struga zeznał w inkwizycji Tomasza Tyrawskiego o zakupie winiarni od Ozyjasza i Rochli wraz z 55 korcami żyta i 6 korcami słodu (#597), Juda Berkowicz protestował przeciw rodzicom i szwagrowi o dwie ławki w synagodze i ochronę przed długami ojcowskimi (#599), a Balcerowa Kaźmierska i Kazimierzowa Solicka uzyskały wyrok skazujący pijaną Kazimierzową Pilaszkiewiczową za rzucanie garncem i ćwiercią (#600).</p>
        </article>'''

analytics_html"""

anchor_chapters = "        </article>'''\n\nanalytics_html"
assert anchor_chapters in text, "Brak kotwicy rozdziałów"
text = text.replace(anchor_chapters, new_chapters, 1)

new_cards = """        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 93. Pokuta kościelna Tomasza Tyrawskiego i obrona autorytetu sądu (#578, #591)</h3>
            <span class="badge">Dyscyplina i prawo</span>
          </div>
          <p>Partia 24 zawiera dwa wyjątkowo wyraziste dekrety dyscyplinarne: w grudniu 1731 r. (#578) Tomasz Tyrawski za znęcanie się nad żoną otrzymał pokutę kościelną (pół kamienia łoju przed Wielki Ołtarz, 5 niedziel leżenia w kapie, 6 zł i 3 dni więzienia), a w styczniu 1732 r. (#591) Janowa Chudzikowa za publiczną zniewagę urzędu została skazana na 3 dni więzienia i 100 plag rózgami.</p>
          <p><strong>Znaczenie badawcze:</strong> Zestawienie obu wyroków pokazuje zarówno symbiozę sądownictwa miejskiego z dyscypliną parafialną, jak i bezwzględną ochronę autorytetu ławy kraśnickiej przed apelacjami i zniewagami.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 94. Rynek ławek synagogalnych i spory wewnątrzgminne (#576–#577, #583, #585, #593, #599)</h3>
            <span class="badge">Gmina żydowska</span>
          </div>
          <p>Aż sześć aktów Partii 24 dotyczy życia gminy żydowskiej: obrotu dwoma ławkami w szkole męskiej i białogłowskiej (180 zł w sporze Rochli z Sarą Wigdorowiczową, #576–#577; zastrzeżenie Judy Berkowicza, #599), zatargu starszego rabina Wigdora Leybusiowicza z syndykiem Majerem o 8 talarów (#585) oraz interwencji urzędu w sprawie pisma dla Zelmana z Lublina (#593).</p>
          <p><strong>Wartość źródłowa:</strong> Dokumenty potwierdzają traktowanie miejsc w obu salach synagogi jako pełnoprawnego, dziedzicznego i zastawnego kapitału majątkowego.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 95. Kontraktacja przedślubna i znaki krzyżyka (#578, #584–#586)</h3>
            <span class="badge">Obyczajowość i dyplomatyka</span>
          </div>
          <p>Proces Kazimierza Słomkowskiego przeciw Janowi Zdybowi i jego zięciowi Wojciechowi Wilczyńskiemu o zerwanie zaręczyn z Anną Zdybówną (#584–#586) dokumentuje wycenę kosztów przedmałżeńskich na 46 zł i ugodę na 24 zł (z czego 10 zł na poczęstunek u Leybusia Boruchowicza).</p>
          <p><strong>Znaki autentyczności:</strong> Zarówno Słomkowski na ugodzie (#586), jak i Wojciech Piotrowczyk, Szymon Młynarczyk oraz Bartosz Rzadkowski na poręczeniu za Wawrzyńca Kozę (#578) złożyli własnoręczne znaki krzyżyka.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 96. Dublet mikrofilmowy fol. 289r oraz spór pisarza Andrzeja Sadowskiego (#589–#590, #595, #598–#599)</h3>
            <span class="badge">Kodykologia i kancelaria</span>
          </div>
          <p>Na skanach <code>#589</code> i <code>#590</code> mikrofilm 110405 zawiera dwukrotne sfotografowanie tej samej strony <code>fol. 289r</code> (obdukcja Pawła Czaplińskiego, dekret Bartosza Trojczaka z Pawłem Biegajem i sprawa Jana Małborskiego).</p>
          <p><strong>Kryzys w kancelarii:</strong> Na #595 i #598–#599 pisarz przysięgły Andrzej Sadowski sam stanął przed sądem jako pozwany przez Wojciecha Gołanta o uderzenie laską w głowę po wcześniejszej wzajemnej bójce u Wojciecha Jasiewicza.</p>
        </article>'''
main_data_json"""

anchor_cards = "        </article>'''\nmain_data_json"
assert anchor_cards in text, "Brak kotwicy kart analitycznych"
text = text.replace(anchor_cards, new_cards, 1)

dst_path.write_text(text, encoding="utf-8")
print("Wygenerowano generate_j26_html_part24_authentic.py")
