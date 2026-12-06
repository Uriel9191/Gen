from pathlib import Path

src_path = Path("/home/ubuntu/workspace/Gen/generate_j26_html_part27_authentic.py")
dst_path = Path("/home/ubuntu/workspace/Gen/generate_j26_html_part28_authentic.py")

text = src_path.read_text(encoding="utf-8")

replacements = [
    ("main_data_j26_part27.json", "main_data_j26_part28.json"),
    ("gen_data_j26_part27.json", "gen_data_j26_part28.json"),
    ("Partie 1–27 (skany 1–675 z 835)", "Partie 1–28 (skany 1–700 z 835)"),
    (
        "Partie 1–27: skany 1–675 z 835 (metryki, okładka, fol. 1r–330v) • AP Lublin",
        "Partie 1–28: skany 1–700 z 835 (metryki, okładka, fol. 1r–343r) • AP Lublin",
    ),
    ("Rozdziały I–CVIII", "Rozdziały I–CXII"),
    ("Karty 1–108", "Karty 1–112"),
    (
        "108 kart analitycznych • 108 rozdziałów syntezy",
        "112 kart analitycznych • 112 rozdziałów syntezy",
    ),
]

for old, new in replacements:
    assert old in text, f"Brak kotwicy: {old}"
    text = text.replace(old, new)

new_chapters = """        </article>
        <article id="rozdzial-109" class="chapter-card">
          <h3>Rozdział CIX. Przemieszana składka 1733/1736 i jesienne procesy wójtowsko-radzieckie (#676–#681)</h3>
          <p>Otwarcie Partii 28 (<code>fol. 331r–333v</code>) ujawnia zaburzenie porządku chronologicznego składek księgi: po dokończeniu dekretu z września 1736 r. (#678–#679, spór Wawrzyńca Jarząbka z Janem Cwieką i Wojciechem Żbikowskim o proso oraz wizja szkody w owsie na Sławisku), karty <code>fol. 331r–331v</code> (#676–#677) pochodzą z października–listopada 1733 r., a od <code>fol. 333r</code> (#680) aż do końca partii (#700) następują zwarte akta z maja–czerwca 1733 roku.</p>
          <p>W aktach z jesieni i wiosny 1733 r. (#676–#681) odnotowano poręczenia za uwięzionego Marcina Kozę (przy udziale administratora klucza kraśnickiego Jana Borzęckiego i wójta Wawrzyńca Pilaszkiewicza), protestację Piotra Wolaka przeciw Bartoszowi Zdybowi o kradzież żyta ze stodoły, intromisję chlewka i ogródka Katarzyny Boroniówny pod Górą Lipską za 20 zł (#680–#681) oraz taksę żupana soledynowego i cyny u wdowy Łukaszewiczowej (#681).</p>
        </article>
        <article id="rozdzial-110" class="chapter-card">
          <h3>Rozdział CX. Bójka młynarza podmiejskiego z winiarzem w Bramie Kraśnickiej oraz spory sąsiedzkie (#682–#688)</h3>
          <p>Majowe sesje 1733 r. (<code>fol. 334r–337r</code>) przynoszą rozbudowany proces między młynarzem podmiejskim Stanisławem Wilczkiem a winiarzem Marcinem Latoszowiczem oraz Piotrową Poskowiczową o krwawą bójkę w Bramie Kraśnickiej i pod winiarnią (#682–#685). Obdukcje i zeznania sześciu świadków (m.in. Grzegorza Rycerza, Wojciecha Żakowskiego i Maryasza Frugi) doprowadziły do skazania Latoszowicza na 3 grzywny aktorowi, 3 grzywny sądowi i 3 dni więzienia, choć pijany skazany odmówił przeprosin przy świadkach (#685).</p>
          <p>Równolegle na #686–#688 wpisano dekret o najem stajka między Wojciechem Wilczyńskim a Janem Jazdzykiem, kłótnię o 2 grosze między Mikołajową Okuniową a Jędrzejową Jankowiczową, intromisję ogródka przy starym pastwisku dla Maryasza Frugi oraz obdukcję ciężko pobitego Pawła Postruchego (22 sińce po biciu kijem przez Bartosza Rzadkowskiego).</p>
        </article>
        <article id="rozdzial-111" class="chapter-card">
          <h3>Rozdział CXI. Jurysdykcja dworska nad stawami, spadek po Błażeju Kopycie i ślad wojsk moskiewskich (#689–#695)</h3>
          <p>Na kartach <code>fol. 337v–340v</code> (#689–#695) wyrok dworski surowo ukarał winiarza Szymona Rzeczyckiego (60 plag na rynku) oraz młynarza i pasierbów za nielegalny połów ryb w stawie dworskim pod miastem, grożąc recydywistom ciężkim więzieniem w Zamościu (#690–#691). W sprawach spadkowych zabezpieczono 10 zł z testamentu zmarłego Błażeja Kopyty dla małoletniego Jacka na stajku roli w niwce Kłopotowskiej (#689, #693).</p>
          <p>W dylacji Marcina Ruchalskiego (#692) Maryasz Kidacz zeznał o 20 zł ukrytych w szafie <em>«podczas Moskwy»</em>. Natomiast w sprawie obyczajowej sąd skazał młodziana Antoniego Petrykowskiego za trzyletnie życie z dziewką «na wiarę» bez ślubu na 5 grzywien i areszt, z którego poręczyli go m.in. cechmistrz Michał Grymuza i Franciszek Wietrzycki (#694–#695).</p>
        </article>
        <article id="rozdzial-112" class="chapter-card">
          <h3>Rozdział CXII. Proces syna syndyka Majera Sendyka, sprawa modliborska Jana Jazdzyka i łąki konwenckie (#695–#700)</h3>
          <p>Zamknięcie Partii 28 (<code>fol. 340v–343r</code>, czerwiec 1733 r.) zawiera dwa szczególnie głośne wyroki. Pierwszy (#695–#697) dotyczył pobicia katolika Piotra Wolaka w jego własnym sadzie przez syna syndyka żydowskiego Majera Sendyka: w obecności i za podpisem administratora klucza kraśnickiego Jana Borzęckiego sąd nałożył wysokie kary (6 grzywien do kaplicy Różańcowej, 10 stronie, po 5 zamkowi i sądowi oraz 3 dni więzienia).</p>
          <p>Drugi proces (#688–#689, #694–#695, #698–#699) toczył się między podskarbim brackim Stanisławem Kiliankiem a Janem Jazdzykiem o zniesławienie podczas jarmarku w Modliborzycach. Na mocy zaświadczenia klasztornego z Modliborzyc i pisemnego świadectwa szlachcica Jana Franciszka Lubego (towarzysza chorągwi wojewody lubelskiego) Jazdzyk został skazany na odwołanie słów pod ławą i 24 grzywny kary, podczas gdy ostatnie wpisy (#697–#700) rejestrują spór o łąkę księży kanoników regularnych za groblą grzebienną oraz zwrot znalezionych czerwonych złotych.</p>
        </article>'''

analytics_html"""

anchor_chapters = "        </article>'''\n\nanalytics_html"
assert anchor_chapters in text, "Brak kotwicy rozdziałów"
text = text.replace(anchor_chapters, new_chapters, 1)

new_cards = """        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 109. Przemieszana składka 1733/1736 w strukturze woluminu (#676–#700)</h3>
            <span class="badge">Kodykologia</span>
          </div>
          <p>Karty <code>fol. 331r–343r</code> wykazują nietypowe przemieszanie chronologiczne: skany #676–#677 (<code>fol. 331</code>) zawierają akta z października–listopada 1733 r., #678–#679 (<code>fol. 332</code>) wracają do września 1736 r., natomiast od #680 (<code>fol. 333r</code>) do #700 (<code>fol. 343r</code>) wpisano ciągły blok aktów z maja–czerwca 1733 roku.</p>
          <p><strong>Znaczenie badawcze:</strong> Obserwacja dowodzi, że podczas oprawy księgi luźne lub starsze składki z 1733 r. zostały zszyte za aktami z 1736 roku.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 110. Pobicie Piotra Wolaka przez syna Majera Sendyka i podpis administratora (#695–#697)</h3>
            <span class="badge">Prawo i administracja</span>
          </div>
          <p>W czerwcu 1733 r. sąd złożony w obecności administratora klucza kraśnickiego Jana Borzęckiego rozstrzygnął sprawę pobicia katolika Piotra Wolaka przez syna syndyka żydowskiego Majera Sendyka. Wyrok nałożył łączną grzywnę 26 grzywien (6 dla kaplicy Matki Bożej Różańcowej, 10 stronie, 5 zamkowi stróskiemu i 5 sądowi) oraz 3 dni więzienia, co Borzęcki potwierdził własnoręcznym podpisem.</p>
          <p><strong>Wartość źródłowa:</strong> Zapis ilustruje bezpośredni nadzór administracji ordynackiej nad wyrokami w sprawach między mieszczanami chrześcijańskimi a ludnością żydowską.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 111. Sprawa modliborska, odwołanie słów pod ławą i atestacja szlachecka (#694, #698–#699)</h3>
            <span class="badge">Sądownictwo i obyczaje</span>
          </div>
          <p>W procesie Stanisława Kilianka przeciw Janowi Jazdzykowi o publiczne zarzucanie kradzieży z ołtarza na jarmarku w Modliborzycach aktor przedstawił zarówno pisemne świadectwo spod pieczęci klasztoru modliborskiego, jak i własnoręczną atestację szlachcica Jana Franciszka Lubego, towarzysza chorągwi wojewody lubelskiego. Sąd skazał Jazdzyka na symboliczną karę «odszczekania» słów pod ławą (<em>«po podławiu po trzy razy mówić»</em>).</p>
          <p><strong>Znaczenie badawcze:</strong> Akt dokumentuje powiązania jarmarczne Kraśnika z Modliborzycami oraz przetrwanie tradycyjnej kary hańbiącej odwołania oszczerstwa pod ławą.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 112. Ochrona stawów dworskich, śluby «na wiarę» i ślad wojsk moskiewskich (#690–#695)</h3>
            <span class="badge">Dwór i obyczajowość</span>
          </div>
          <p>Dekret dworski z 1733 r. (#690–#691) zakazał winiarzom i młynarzom połowu ryb w stawie dworskim pod karą 60 plag na rynku i groźbą odesłania do więzienia w Zamościu. Z kolei skazanie Antoniego Petrykowskiego za trzyletnie życie z kobietą bez ślubu kościelnego (#694–#695) ukazuje kontrolę obyczajową sądu miejskiego, a wzmianka o 20 zł schowanych w szafie <em>«podczas Moskwy»</em> (#692) potwierdza lokalny ślad przemarszu wojsk w 1733 roku.</p>
          <p><strong>Wartość źródłowa:</strong> Wpisy ukazują szeroki zakres kompetencji karnych sądu miejsko-dworskiego od ekologii gospodarczej po prawo małżeńskie.</p>
        </article>'''
main_data_json"""

anchor_cards = "        </article>'''\nmain_data_json"
assert anchor_cards in text, "Brak kotwicy kart analitycznych"
text = text.replace(anchor_cards, new_cards, 1)

dst_path.write_text(text, encoding="utf-8")
print("Wygenerowano generate_j26_html_part28_authentic.py")
