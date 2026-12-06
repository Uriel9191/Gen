with open("generate_j26_html_part10_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

replacements = [
    ("main_data_j26_part10.json", "main_data_j26_part11.json"),
    ("gen_data_j26_part10.json", "gen_data_j26_part11.json"),
    ("Partie 1–10 (skany 1–250 z 835)", "Partie 1–11 (skany 1–275 z 835)"),
    (
        "Partie 1–10: skany 1–250 z 835 (metryki, okładka, fol. 1r–123r) • AP Lublin",
        "Partie 1–11: skany 1–275 z 835 (metryki, okładka, fol. 1r–135v) • AP Lublin",
    ),
    ("Rozdziały I–XL", "Rozdziały I–XLIV"),
    ("Karty 1–40", "Karty 1–44"),
    ("40 kart analitycznych • 40 rozdziałów syntezy", "44 karty analityczne • 44 rozdziały syntezy"),
]

for old, new in replacements:
    assert old in src, f"Nie znaleziono kotwicy: {old}"
    src = src.replace(old, new)

extra_chapters = '''
        <article class="chapter-card">
          <h4>XLI. Pogłówne Marcowe i Wrześniowe 1728 r.: pełna struktura domów i kucharek żydowskich (#251–#257)</h4>
          <p>Po zakończeniu składki kwietniowej 1728 r. na Górach i Podlesiu (#251) księga zawiera oba roczne rejestry pogłównego z 1728 r.: marcowe (#252–#254) oraz wrześniowe (#254–#257). W dziale „Żydowskie Kucharki” odnotowano służbę chrześcijańską w dwunastu domach żydowskich Kraśnika (u Łomchowej, Icka Jarosława, Izraela Antoniowej, Borucha, Eliasza Cyrulika, Leybusia Chayki, Pinkwasa, Murzyncy Marcina, Feygi, Berka Mularza, Kochli i Marka, #252, #255).</p>
        </article>
        <article class="chapter-card">
          <h4>XLII. Układ kodykologiczny księgi: retrospektywna składka z 6 grudnia 1723 r. (#258–#262)</h4>
          <p>Od karty 127r (#258) pisarz lub introligator umieścił w obrębie fascykułu starszą składkę uchwaloną na 1003 fl. „za Rezydencyi Sław. Szymona Jankiewicza d. 6 Miesiąca Grudnia w Roku 1723” (#258–#262). Zestawienie to pozwala uchwycić wcześniejsze pożary (Andrzej Śmigura w Mieście, #258; Wojciech Potężny na Podwalu, #259) oraz zgony (Tomasz Chojek i Łukasz Starobracik, #259, #261).</p>
        </article>
        <article class="chapter-card">
          <h4>XLIII. Składka majowa i oba rejestry pogłównego z roku 1724 (#263–#273)</h4>
          <p>Kolejne karty dokumentują rok 1724: najpierw składkę na 602 fl. z 6 maja 1724 r. za rezydencji Jakuba Gizińskiego (#263–#267), a następnie kompletne „Pogłówne Marcowe w Roku 1724” (#268–#270) i „Pogłówne Wrześniowe w Roku 1724” (#271–#273). W rejestrach z 1724 r. pojawiają się unikalne zapisy topograficzno-społeczne, m.in. „W łaźni Zamieronka” (#271) oraz wykaz służby w domach Abramowej, Lackiej, Pinkwasowej i Murzynowej.</p>
        </article>
        <article class="chapter-card">
          <h4>XLIV. Powrót protokołów sądowych: napaść u Maryanki i rozbój w dzień Popielcowy 1724 r. (#274–#275)</h4>
          <p>Od karty 135r (#274) wolumin powraca do protokołów sądowych wójtowskich z wiosny 1724 r. W inkwizycji z instancji niewiernej Maryanki (#274) Paweł Mazurek zeznał o pobiciu gospodyni płazem szabelki przez Matyjasza Lata, natomiast 3 marca 1724 r. (#275) rezydent Szymon Jankiewicz wniósł uroczystą protestację przeciw młodzieży miejskiej i przedmieszczanom za rozbój w dzień Popielcowy pod domem Leybusia i pobicie Antoniego Słupskiego (uratowanego dzięki interwencji Żydówki).</p>
        </article>'''

anchor_chap = "        </article>'''\n\nanalytics_html"
assert anchor_chap in src, "Nie znaleziono kotwicy końca rozdziałów"
src = src.replace(anchor_chap, "        </article>" + extra_chapters + "'''\n\nanalytics_html")

extra_cards = '''
        <article class="analytic-card">
          <span class="badge-tag">Karta 41 • Skany #251–#257</span>
          <h4>Pogłówne Marcowe i Wrześniowe 1728 r.</h4>
          <p>Pełna struktura podatników wszystkich dzielnic w 1728 r. oraz wykaz 12 domów żydowskich w dziale „Żydowskie Kucharki”.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 42 • Skany #258–#262</span>
          <h4>Retrospektywna składka z 6 XII 1723 r. (1003 fl.)</h4>
          <p>Starsza składka z grudnia 1723 r. wpięta po rejestrach z 1728 r. — adnotacje o pożarach Andrzeja Śmigury i Wojciecha Potężnego oraz zgonach.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 43 • Skany #263–#273</span>
          <h4>Składka 602 fl. (6 V 1724) i oba pogłówne 1724 r.</h4>
          <p>Kompletne rejestry skarbowe roku 1724 za rezydencji Jakuba Gizińskiego wraz z zapisem „W łaźni Zamieronka” i służbą w domach żydowskich.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 44 • Skany #274–#275</span>
          <h4>Napaść na Maryankę i rozbój Popielcowy u Leybusia</h4>
          <p>Powrót protokołów sądowych (II–III 1724): pobicie winiarki Maryanki płazem szabelki oraz obdukcja Antoniego Słupskiego po zamieszkach pod domem Leybusia.</p>
        </article>'''

anchor_cards = "        </article>'''\nmain_data_json"
assert anchor_cards in src, "Nie znaleziono kotwicy końca kart"
src = src.replace(anchor_cards, "        </article>" + extra_cards + "'''\nmain_data_json")

with open("generate_j26_html_part11_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Utworzono generate_j26_html_part11_authentic.py.")
