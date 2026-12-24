with open("generate_j23_html_part8_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

replacements = [
    ("main_data_j23_part8.json", "main_data_j23_part9.json"),
    ("gen_data_j23_part8.json", "gen_data_j23_part9.json"),
    ("Partie 1–8 (skany 1–200 z 360)", "Partie 1–9 (skany 1–225 z 360)"),
    ("Partie 1–8: skany 1–200 z 360 (fol. 1r–99v + metryki) • AP Lublin", "Partie 1–9: skany 1–225 z 360 (fol. 1r–112v + metryki) • AP Lublin"),
    ("Rozdziały I–XXXII", "Rozdziały I–XXXVI"),
    ("Karty 1–32", "Karty 1–36"),
    ("32 karty analityczne • 32 rozdziały syntezy", "36 kart analitycznych • 36 rozdziałów syntezy"),
]

for old, new in replacements:
    assert old in src, f"Nie znaleziono ciągu: {old}"
    src = src.replace(old, new)

new_chapters = """        </article>
        <article class="synteza-card">
          <h3>XXXIII. Laudum Publicum o pogłównem i skarbowość miejska (IV–VIII 1680)</h3>
          <p>Skany #201–#211 (fol. 100r–105r) dokumentują dalszą część akt radzieckich z 1680 r. Szczególne znaczenie ma <em>Laudum Publicum</em> z 11 kwietnia 1680 r. (#202) spisane w domu burmistrza Jana Barankiewicza przy udziale kolegów, cechmistrzów i wójtów gromadzkich, wyznaczające Tomasza Puczkiewicza i Stanisława Gryniewicza do szacunku regestru pogłównego według Laudum Lubelskiego oraz uchwalające składkę 100 złp. Wpisy #201 i #204 utrwalają kolejne przyjęcia prawa miejskiego (<em>Jus Civile</em>) przez Kazimierza Różyńskiego, Wojciecha Chudzika, Stanisława Różyńskiego i Grzegorza Świetrykowskiego, a wpis #211 — porękę (<em>Fide Jussio</em>) czterech mieszczan za rozliczenie raty podatkowej pospólstwa przez Stanisława Nawrockiego.</p>
        </article>
        <article class="synteza-card">
          <h3>XXXIV. Życie gospodarcze, zastawy i spory sąsiedzkie (V–XI 1680)</h3>
          <p>Akta z maja–listopada 1680 r. (#205–#219) ukazują codzienność rzemieślniczo-handlową Kraśnika: taksę zielonego płaszcza cygańskiego w zastawie u Żyda Moska Łopowicza (8 złp, #209), areszt na wóz soli (#211), spór o beczkę śledzi (#214–#215) oraz dług 16 złp za miód (#219). Cech kuśnierski pod wodzą cechmistrza Tomasza (Koczanowskiego) protestuje 30 września 1680 r. przeciwko Żydowi Pasternakowi o nielegalny skup skórek (#216). Ponadto akta notują liczne spory obyczajowe (m.in. Różyńskich, Zychowicza z Koczanowskim z zeznaniem krawca Marcina Bączka z Popkowic, a także kradzież szlacheckich futer pana Zborowskiego na #213).</p>
        </article>
        <article class="synteza-card">
          <h3>XXXV. Inkwizycja pobicia Chaima Rzeźnika i zamknięcie księgi radzieckiej (XII 1680 – II 1681)</h3>
          <p>Skany #220–#221 (fol. 109v–110r) przynoszą zeznania czterech świadków (Wawrzyńca Dudkowskiego, sługi ratusznego Jakuba Sosnowskiego, Jadwigi Zamieszałej i Zofii Skrzypkowej) z 17 grudnia 1680 r. w sprawie napaści Kunaszka na żydowskiego rzeźnika Chaima podczas poboru podymnego na Podgórzu. Wyrok z apelacją do Sądu Zamkowego po Trzech Królach 1681 r. oraz krótka protestacja Tomasza Pajączkowskiego z 3 lutego 1681 r. (#221) zamykają część radziecką woluminu.</p>
        </article>
        <article class="synteza-card">
          <h3>XXXVI. Powrót do akt wójtowskich z 1679 r.: proces o grabież podczas pożaru Kraśnika</h3>
          <p>Od fol. 111r (#222–#225) księga wraca do protokołów Sądu Wójtowsko-Ławniczego z początku 1679 r. Cztery pełne karty zajmuje dramatyczny proces kryminalny z 4 stycznia 1679 r. (z remisy Zwierzchności Zamkowej) przeciwko Maciejowi Kępce z Przedmieścia, oskarżonemu przez Żyda Fercha Kapłana i Dorotę Frużynę o kradzież i zatajenie kosztowności (m.in. czarnej czapki aksamitnej ze złotymi kwiatami, koronek i wosku) podczas wielkiego pożaru miasta Kraśnika. Mimo iż za grabież pożarową groziła kara śmierci na gardle, połączony Sąd Wójtowski i Radziecki złagodził wyrok na 100 grzywien winy pańskiej, 4 tygodnie więzienia zamkowego, zwrot szkód, 5 grzywien dla Frużyny oraz oddanie wosku do obu szpitalów kraśnickich.</p>
        </article>'''"""

old_chapters_end = "        </article>'''\n\nanalytics_html"
assert old_chapters_end in src, "Nie znaleziono końca rozdziałów syntezy"
src = src.replace(old_chapters_end, new_chapters + "\n\nanalytics_html", 1)

new_cards = """        </article>
        <article class="analytics-card">
          <h3>33. Laudum Publicum (IV 1680) i organizacja poboru pogłównego</h3>
          <p>Uchwała z 11 kwietnia 1680 r. (#202) w domu burmistrza Jana Barankiewicza dokumentuje mechanizm samorządowego szacunku podatku pogłównego według Laudum Lubelskiego oraz wybór egzaktorów (Puczkiewicz, Gryniewicz) ze składką 100 złp.</p>
        </article>
        <article class="analytics-card">
          <h3>34. Ochrona monopolu cechu kuśnierskiego i handel żydowski (1680)</h3>
          <p>Protestacja cechmistrza kuśnierskiego Tomasza (#216) przeciwko Żydowi Pasternakowi o skup skórek, wraz z taksą zastawów (#209) i sporami o sól, śledzie oraz miód (#211, #214, #219), obrazuje napięcia i współpracę handlową w Kraśniku.</p>
        </article>
        <article class="analytics-card">
          <h3>35. Inkwizycja na Podgórzu: konflikt o pobór podymnego (XII 1680)</h3>
          <p>Zeznania czterech świadków z 17 grudnia 1680 r. (#220–#221) odsłaniają realia egzekucji podatku podymnego przez rzeźnika Chaima Żyda oraz konflikt z Kunaszkiem na kraśnickim Podgórzu.</p>
        </article>
        <article class="analytics-card">
          <h3>36. Proces kryminalny o grabież w czasie pożaru miasta (I 1679)</h3>
          <p>Wyrok na Macieja Kępkę (#222–#225) stanowi wyjątkowe świadectwo wielkiego pożaru Kraśnika przed 1679 r., edyktów zamkowych chroniących mienie pogorzelców pod karą gardła oraz praktyki „odkupienia gardła” grzywną 100 grzywien i więzieniem.</p>
        </article>'''"""

old_cards_end = "        </article>'''\nmain_data_json"
assert old_cards_end in src, "Nie znaleziono końca kart analitycznych"
src = src.replace(old_cards_end, new_cards + "\nmain_data_json", 1)

with open("generate_j23_html_part9_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Utworzono generate_j23_html_part9_authentic.py")
