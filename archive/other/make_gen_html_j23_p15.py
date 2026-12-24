with open("generate_j23_html_part14_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

replacements = [
    ("main_data_j23_part14.json", "main_data_j23_part15.json"),
    ("gen_data_j23_part14.json", "gen_data_j23_part15.json"),
    ("Partie 1–14 (skany 1–350 z 360)", "Partie 1–15 (100% — skany 1–360 z 360)"),
    ("Partie 1–14: skany 1–350 z 360 (fol. 1r–176r + metryki) • AP Lublin", "Całość jednostki: skany 1–360 z 360 (fol. 1r–180v + metryki, 100%) • AP Lublin"),
    ("Rozdziały I–LVI", "Rozdziały I–LIX"),
    ("Karty 1–56", "Karty 1–59"),
    ("56 kart analitycznych • 56 rozdziałów syntezy", "59 kart analitycznych • 59 rozdziałów syntezy"),
]

for old, new in replacements:
    assert old in src, f"Nie znaleziono ciągu: {old}"
    src = src.replace(old, new)

new_chapters = """        </article>
        <article class="synteza-card">
          <h3>LVII. Elekcja Magistratu z 1669 r. i spór o targowe cechu kowalskiego (#351–#354)</h3>
          <p>Po zeznaniach świadków w sprawie Żyda Barana przeciw Marcinowi Sitarskiemu (#351), na skanie #352 (fol. 177r) zachował się pełny protokół elekcji magistratu i cechmistrzów Kraśnika z 1 lutego 1669 r. Wybrano wówczas rajców Grzegorza Foxa, Wojciecha Kuczowica, Grzegorza Onackowica i Wojciecha Szafrankowica, wójta Ubalda Janaszkowica, ławników (Pawła Słonkowskiego, Pawła Barana, Szymona Wiąckowica) oraz cechmistrzów kuśnierskiego, szewskiego (Michał Dubik), krawieckiego (Wawrzyniec Żytkowic) i kowalskiego (Paweł Mątkowski, Sebastian Bałusieński). Z wiosny 1669 r. pochodzi ponadto manifestacja szlachcica Stanisława Leśniewskiego o wykup zastawu u Żyda Kopla (#353) oraz spór instygatora Stanisława Nawrockiego z cechmistrzami kowalskimi o nieprawne pobieranie po 3 grosze targowego od garncarzy (#354).</p>
        </article>
        <article class="synteza-card">
          <h3>LVIII. Wilkierz o płacach żniwnych z 15 VIII 1669 r. — 10 groszy za dzień (#355)</h3>
          <p>Na fol. 178v (#355) zapisano unikatowy wilkierz uchwalony wspólnie przez burmistrza Grzegorza Foxa, radę, wójta, ławników i pospólstwo miasta Kraśnika 15 sierpnia 1669 r. Wobec potanienia zbóż i wygórowanych żądań najemników władze miejskie ustanowiły maksymalną stawkę za dzień żniwa w wysokości 10 groszy pod karą 30 grzywien dla pospólstwa i 15 grzywien dla sądu, powołując na egzekutorów instygatorów Michała Dubika i Łukasza Baranowskiego.</p>
        </article>
        <article class="synteza-card">
          <h3>LIX. Proces szajki Grzegorza Bałajczyka i Michała Kozaka oraz zamknięcie woluminu (#356–#360)</h3>
          <p>Ostatnie karty aktowe księgi (fol. 179r–180v, #356–#359) dokumentują wielki proces kryminalny z 13–20 grudnia 1669 r. przeciwko Grzegorzowi Bałajczykowi, Michałowi Kozakowi i Marcinowi Kudniczkowi [Rudniczkowi?] o serię włamań i kradzieży na szkodę ławnika Błażeja Kołodziejczyka (22 pary butów i 10 skór), Piotra Kołodzieja, Żydów Feliksa (300 złp i srebrny pas zastawiony u bednarza w Chrzanowie), Moszka Kopla i Dawida Rzeźnika oraz mieszczan Jakuba Muchy, Marka Kramarza i Jana Szady. Obwinieni byli przesłuchiwani na torturach (<em>in Quaestionibus</em>, #359), a wolumin zamyka końcowa metryka mikrofilmu AP Lublin nr 110401 z 3 XI 1959 r. (#360), wieńcząca opracowanie 100% Jednostki 23.</p>
        </article>'''"""

old_chapters_end = "        </article>'''\n\nanalytics_html"
assert old_chapters_end in src, "Nie znaleziono końca rozdziałów syntezy"
src = src.replace(old_chapters_end, new_chapters + "\n\nanalytics_html", 1)

new_cards = """        </article>
        <article class="analytics-card">
          <h3>57. Elekcja magistratu i starszych cechowych z 1 II 1669 r. oraz spór o targowe (#352–#354)</h3>
          <p>Protokół elekcyjny z 1669 r. (#352) rekonstruuje pełną elitę władzy i rzemiosła Kraśnika (rajcy, wójt, ławnicy, cechmistrzowie czterech cechów i poborcy), a proces z maja 1669 r. (#354) ujawnia spór cechu kowalskiego o 3 grosze targowego od garncarzy.</p>
        </article>
        <article class="analytics-card">
          <h3>58. Wilkierz miejski o taksie płac żniwnych z 15 VIII 1669 r. (#355)</h3>
          <p>Uchwała Rady i Pospólstwa z 15 sierpnia 1669 r. (#355) stanowi bezpośredni dowód regulacji lokalnego rynku pracy przez samorząd Kraśnika (limit 10 groszy za dzień pracy przy żniwach pod rygorem grzywien 30 i 15).</p>
        </article>
        <article class="analytics-card">
          <h3>59. Sieć paserska Kraśnik–Chrzanów i zeznania na torturach z XII 1669 r. (#356–#360)</h3>
          <p>Grudniowy proces szajki Grzegorza Bałajczyka i Michała Kozaka (#356–#359) łączy zeznania chrześcijańskich i żydowskich poszkodowanych (m.in. 22 pary butów, 300 złp towaru, srebrny pas w Chrzanowie) z przesłuchaniami na torturach, zamykając komplet 360 skanów Jednostki 23.</p>
        </article>'''"""

old_cards_end = "        </article>'''\nmain_data_json"
assert old_cards_end in src, "Nie znaleziono końca kart analitycznych"
src = src.replace(old_cards_end, new_cards + "\nmain_data_json", 1)

with open("generate_j23_html_part15_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Utworzono generate_j23_html_part15_authentic.py")
