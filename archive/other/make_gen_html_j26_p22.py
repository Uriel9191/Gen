from pathlib import Path

src_path = Path("/home/ubuntu/workspace/Gen/generate_j26_html_part21_authentic.py")
dst_path = Path("/home/ubuntu/workspace/Gen/generate_j26_html_part22_authentic.py")

text = src_path.read_text(encoding="utf-8")

replacements = [
    ("main_data_j26_part21.json", "main_data_j26_part22.json"),
    ("gen_data_j26_part21.json", "gen_data_j26_part22.json"),
    ("Partie 1–21 (skany 1–525 z 835)", "Partie 1–22 (skany 1–550 z 835)"),
    (
        "Partie 1–21: skany 1–525 z 835 (metryki, okładka, fol. 1r–257v) • AP Lublin",
        "Partie 1–22: skany 1–550 z 835 (metryki, okładka, fol. 1r–270r) • AP Lublin",
    ),
    ("Rozdziały I–LXXXIV", "Rozdziały I–LXXXVIII"),
    ("Karty 1–84", "Karty 1–88"),
    (
        "84 karty analityczne • 84 rozdziały syntezy",
        "88 kart analitycznych • 88 rozdziałów syntezy",
    ),
]

for old, new in replacements:
    assert old in text, f"Brak kotwicy: {old}"
    text = text.replace(old, new)

new_chapters = """        </article>
        <article id="rozdzial-85" class="chapter-card">
          <h3>Rozdział LXXXV. Waga browarna na ratuszu, majątek i konflikty w cechu szewskim pod koniec 1727 r. (#526–#532)</h3>
          <p>Otwarcie Partii 22 (<code>fol. 258r–261r</code>) zamyka rok 1727 bogatym zestawem źródeł materialnych i cechowych. Na #526 zapisano dokładną wagę naczyń browarnych i kotłów piwnych na Ratuszu (bania stara 32½ funta, nowa 98 funtów, kocioł stary 139 funtów, odgorzony bez obręczy 96 funtów, nowy 64½ funta) oraz manifestację Ozyjasza Moszkowicza przeciw Tomaszowi Tyrawskiemu o 166 zł z dekretu i intromisję chałupy przy Babie dla Szymona Dudkowicza i Zofii Laszkowskiej za 95 zł.</p>
          <p>Na #527–#530 dominują sprawy majątkowe (intromisja niwki Kraskiej dla Benedykta i Maryanny Świątkowskich za 90 zł, ogrodu Berauskiego dla Andrzeja i Łucji Pełków za 40 zł) oraz ostry konflikt wewnątrz cechu szewskiego. Mikołaj Okuń (ławnik i starszy cechmistrz) wraz z podcechmistrzem Janem Potokowiczem pobili braci cechowych Wawrzyńca Lisowskiego, Jana Bogurę, Piotra Potokowicza, Stanisława Kidacza i Michała Posoniaka, co zakończyło się komplanacją (#529–#530: 6 zł na świecę i oliwę, tydzień więzienia dla cechmistrzów, wadium 20 grzywien). Sekwencję zamykają zeznania Pawła Rymarczyka i Marcina Zdyba o napadzie pocztowego Grześka z szablą na Wawrzyńca Rymarczyka (#531–#532).</p>
        </article>
        <article id="rozdzial-86" class="chapter-card">
          <h3>Rozdział LXXXVI. Rok 1728: spór Szymona Frankiewicza ze Stanisławem Reliankiem i przekazanie prezydencji Adamowi Wilczyńskiemu (#533–#538)</h3>
          <p>Od <code>fol. 261v</code> (#533, po Trzech Królach 1728 r.) księga wchodzi w rok 1728, otwarty gwałtownym starciem w gospodzie u Żyda Jakuba Łyski między prezydentem Szymonem Frankiewiczem a Stanisławem Reliankiem. Obie strony wniosły protestacje, repliki i obdukcje ran (#533, #535–#536), a Jakub Łysko pomówił dodatkowo ojca Relianka o podbieranie worków i palenie ze świecami w młynie oraz stodole — od czego sąd oczyścił Relianka przysięgą, skazując Łyskę na 12 grzywien, 4 zł dla Bractwa Różańcowego i tydzień więzienia (#538–#539).</p>
          <p>Kluczową cezurą ustrojową początku roku jest zapiska na dole <code>fol. 263r</code> (#536): <em>«Dnia 24 Stycznia 1728 Odebrał Prezydencyą Sław. Adam Wilczyński od Sław. Szymona Frankiewicza»</em>. Obok spraw dyscyplinarnych (dekret podstarościego Jana Iwaśnickiego przeciw Jakubowi Trojczakowi o las grabowy, #534) na kartach #537–#538 odnotowano szereg ugod i dylacji majątkowych (Jan Rodzonek, Maryanka, Juda Lejmanowicz, Kazimierz Tokarczyk).</p>
        </article>
        <article id="rozdzial-87" class="chapter-card">
          <h3>Rozdział LXXXVII. Bójka na stypie u Maryanki, sprawa przeciw starszym cechu szewskiego i cennik śródpostny (#539–#546)</h3>
          <p>Karty <code>fol. 264v–268r</code> (częściowo ukruszone przy dolnym grzbiecie na #539–#541) przynoszą obszerną dokumentację zeznań świadków (Jan Jaconiak z Suchyni, Jan Gołos, Andrzej Rzepka, Wawrzyniec Bartnik, Jan Chrusielik) w sprawie bójki wybuchłej na stypie po pogrzebie u Maryanki między Mikołajem Grymkiem, Piotrem Potokowiczem, Kazimierzem Stachowiczem, Kazimierzem Rokitą i Wojciechem Michockim (#541–#544). Sprawa doprowadziła do dekretu z udziałem cechmistrza Michała Żmindy (#544), nakazującego Grymkowi przysięgę oczyszczającą wobec urzędu i Administratora.</p>
          <p>Na #545–#546 zapisano taksę sukna niebieskiego na żyda Mendla (9 zł 10 gr), obdukcję wdowy Gabryelowej przeciw Janowi Kotlarzowi, skazanie Augustyna Piotrowczyka za zniewagę burmistrza Adama Wilczyńskiego (6 grzywien i 3 dni więzienia, #546), donację ogrodu Cwiklińskiego na Podlesiu przez Mikołajową Okoniową córce Maryannie i zięciowi Józefowi Pilaszkiewiczowi oraz urzędową taksę zboża «Śródpostny Targ Zboża Różnego» (1728 r.).</p>
        </article>
        <article id="rozdzial-88" class="chapter-card">
          <h3>Rozdział LXXXVIII. Intromisje gruntowe po Wielkanocy 1728 r. i nocna pogoń za koniem Mariana Rzeczyckiego (#547–#550)</h3>
          <p>Ostatnie skany Partii 22 (<code>fol. 268v–270r</code>) obejmują wiosenne posiedzenia sądu wójtowsko-ławniczego po Wielkanocy 1728 r. Na #547 odnotowano wyrok na Jana Jardzyka za bójkę u Rochli z Augustynem Piotrowczykiem oraz inkwizycję Leyby Zerekowicza czapnika z zeznaniem Marcina Kępy o napaści przy okiennicy. Na #548 Matyjasz Koszykowicz i Maryanna Wołokówna sprzedali grunty Andrzejowi Sadowskiemu i Helenie z Tyrawskich (14 zł) oraz Janowi Potokowiczowi i Jadwidze Gizynczance (32 zł) w obecności burmistrzów Adama Wilczyńskiego i Matyjasza Kozyńskiego oraz pisarza Jana Chrzanowskiego.</p>
          <p>Partię zamyka niezwykle barwna sprawa szlachetnego Mariana Rzeczyckiego przeciw Stanisławowi Reliankowi i Stanisławowi Pyzkowi (#549–#550) o konia z kulbaką zaginionego podczas jarmarku w Kraśniku. Relacja odtwarza nocne kołatanie nieznajomego chłopa w białej sukni i czerwonej czapce, pogoń przez rzekę, Budzyń i Rzeczyce, odnalezienie konia u Adama Korza, nocleg w gospodzie Żyżków i wyrok nakazujący Reliankowi z żoną oraz Pyzkowi przysięgę co do braku kulbaki.</p>
        </article>'''

analytics_html"""

anchor_chapters = "        </article>'''\n\nanalytics_html"
assert anchor_chapters in text, "Brak kotwicy rozdziałów"
text = text.replace(anchor_chapters, new_chapters, 1)

new_cards = """        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 85. Waga kotłów i naczyń browarnych na Ratuszu oraz taksa zboża śródpostnego (1727–1728, #526, #546)</h3>
            <span class="badge">Gospodarka i metrologia</span>
          </div>
          <p>Na <code>fol. 258r</code> (#526) urząd przeprowadził dokładną kontrolę wagi miedzi browarnej (banie 32½ i 98 funtów, kotły 139, 96 i 64½ funta, obręcz 24½ funta), a na <code>fol. 268r</code> (#546) ogłosił cennik <em>Śródpostnego Targu Zboża Różnego</em> w 1728 r.: pszenica ozima 9 zł, groch 9 zł, pszenica jara 8 zł, żyto ozime 6 zł, jęczmień 4 zł 20 gr, tatarka 4 zł, owies 3 zł.</p>
          <p><strong>Znaczenie badawcze:</strong> Zestawienie cen zbóż i wagi aparatury piwowarskiej dostarcza bezpośrednich wskaźników koniunktury rynkowej i rzemieślniczej Kraśnika w latach 1727–1728.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 86. Elekcja i przekazanie prezydencji Adamowi Wilczyńskiemu (24 I 1728, #536)</h3>
            <span class="badge">Ustrój miejski</span>
          </div>
          <p>Na dole karty <code>fol. 263r</code> (#536) odnotowano dokładną datę zmiany najwyższego urzędu wykonawczego miasta: 24 stycznia 1728 r. Adam Wilczyński odebrał prezydencję od ustępującego Szymona Frankiewicza.</p>
          <p><strong>Kontekst polityczny:</strong> Przekazanie urzędu nastąpiło bezpośrednio po głośnym zatargu Frankiewicza ze Stanisławem Reliankiem w gospodzie u Jakuba Łyski (#533–#536).</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 87. Dyscyplina w cechu szewskim i udział braci cechowych w procesach (#528–#530, #541–#544)</h3>
            <span class="badge">Cechy i sądownictwo</span>
          </div>
          <p>Partia 22 dokumentuje dwa duże kryzysy w cechu szewskim: pobicie braci przez starszego cechmistrza Mikołaja Okunia i podcechmistrza Jana Potokowicza zakończone karą 6 zł na świecę i oliwę oraz tygodniem więzienia (#528–#530), a także bójkę po stypie u Maryanki z udziałem cechmistrza Michała Żmindy oraz braci Kazimierza Stachowicza i Kazimierza Barankowicza (#541–#544).</p>
          <p><strong>Wartość źródłowa:</strong> Zeznania pięciu świadków na #541–#543 szczegółowo odtwarzają obyczajowość towarzyską i hierarchię cechową rzemieślników.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 88. Mikronarracja obyczajowa i pogoń za koniem na jarmarku (#549–#550)</h3>
            <span class="badge">Życie codzienne</span>
          </div>
          <p>Akta z <code>fol. 269v–270r</code> (#549–#550) w sprawie szlachetnego Mariana Rzeczyckiego przeciw Stanisławowi Reliankowi i Stanisławowi Pyzkowi zawierają wyjątkowo plastyczny opis nocnego pościgu konnego z Kraśnika przez rzekę, Budzyń i Rzeczyce po odzyskanie konia u Adama Korza i powrót do gospody Żyżków.</p>
          <p><strong>Stan zachowania kart:</strong> Należy odnotować ukruszenie dolnego grzbietu kart <code>fol. 264v–265v</code> (#539–#541), które częściowo uszkodziło końcowe wiersze wpisów.</p>
        </article>'''
main_data_json"""

anchor_cards = "        </article>'''\nmain_data_json"
assert anchor_cards in text, "Brak kotwicy kart analitycznych"
text = text.replace(anchor_cards, new_cards, 1)

dst_path.write_text(text, encoding="utf-8")
print("Wygenerowano generate_j26_html_part22_authentic.py")
