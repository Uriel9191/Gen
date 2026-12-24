with open("generate_j26_html_part8_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

replacements = [
    ("main_data_j26_part8.json", "main_data_j26_part9.json"),
    ("gen_data_j26_part8.json", "gen_data_j26_part9.json"),
    ("Partie 1–8 (skany 1–200 z 835)", "Partie 1–9 (skany 1–225 z 835)"),
    (
        "Partie 1–8: skany 1–200 z 835 (metryki, okładka, fol. 1r–98r) • AP Lublin",
        "Partie 1–9: skany 1–225 z 835 (metryki, okładka, fol. 1r–110v) • AP Lublin",
    ),
    ("Rozdziały I–XXXII", "Rozdziały I–XXXVI"),
    ("Karty 1–32", "Karty 1–36"),
    ("32 karty analityczne • 32 rozdziały syntezy", "36 kart analitycznych • 36 rozdziałów syntezy"),
]

for old, new in replacements:
    assert old in src, f"Nie znaleziono kotwicy: {old}"
    src = src.replace(old, new)

extra_chapters = '''
        <article class="chapter-card">
          <h4>XXXIII. Składka listopadowa 1724 r. (1003 fl. 10 gr) i struktura dzielnic Kraśnika (#202–#207)</h4>
          <p>Od karty 99r (#202) księga przechodzi z protokołów sądowych w ciąg systematycznych rejestrów skarbowych. „Składka uchwalona na fl. 1003 gr 10 dnia 10 listopada 1724 r.” za prezydencji Szymona Jankiewicza (#202–#206) przedstawia pełny, czterokolumnowy bilans podatkowy (Należące, Odebrane, Potręty, Reszty) z podziałem na pięć jednostek terytorialnych: Miasto, Podwale, Przedmieście Piasek, Przedmieście Zarzecze oraz Góry i Podlesie, uzupełniony rachunkiem poborców dzielnicowych (#207).</p>
        </article>
        <article class="chapter-card">
          <h4>XXXIV. Regestr Pogłównego Marcowego 1725 r. i struktura gospodarstw (#208–#210)</h4>
          <p>Dwukolumnowy „Regestr Pogłównego Marcowego w Roku 1725” (#208–#210) dostarcza bezcennych danych demograficznych o wielkości i składzie kraśnickich gospodarstw domowych. Obok nazwisk gospodarzy odnotowano w nim komorników, komornice, czeladników, zięciów, szwagrów oraz ludność żydowską zamieszkującą przy poszczególnych posesjach (m.in. Lachman Kucharka, Leybuś Chayka, Wigdor Antoni, Pinkus Wojciech, Eliasz Cyrulik i Berek Mularz, #208).</p>
        </article>
        <article class="chapter-card">
          <h4>XXXV. Składka marcowa 1725 r. (501 fl. 8 gr) i Pogłówne Wrześniowe 1725 r. (#211–#219)</h4>
          <p>W marcu 1725 r. za prezydencji Jakuba Gizińskiego rozpisano kolejną składkę na 501 fl. 8 gr (#211–#215) z licznymi ulgami („potręty”) za podwody i odbudowę domostw. Z kolei „Pogłówne Wrześniowe w Roku 1725” (#216–#219) wyodrębnia w Mieście osobne grupy zawodowo-topograficzne: „Winiarze”, „Podzamcze” oraz „Kucharki Żydowskie” (u Icka, Borucha Złukasza, Eliasza Cyrulika i Leybusia Chayki, #217).</p>
        </article>
        <article class="chapter-card">
          <h4>XXXVI. Składka listopadowa 1725 r. (602 fl.), ślady pożarów i otwarcie roku 1726 (#220–#225)</h4>
          <p>Składka na 602 fl. z 1 listopada 1725 r. za prezydencji Adama Wilczyńskiego (#220–#224) zawiera cenne noty metrykalne i klęskowe: odnotowano zgony Marcina Cieśli (#220), Stanisława Koczona i Tomasza Chojka (#221) oraz pożary dotykające Jana Zardzyka (#221), Kazimierza Bartoszka (#222), Jana Ćwieka („pogorzał de novo buduje się”, #224) i Matyjasza zięcia Truskawina (#224). Partię zamyka otwarcie nowej składki na 1000 fl. z 29 stycznia 1726 r. (#225).</p>
        </article>'''

anchor_chap = "        </article>'''\n\nanalytics_html"
assert anchor_chap in src, "Nie znaleziono kotwicy końca rozdziałów"
src = src.replace(anchor_chap, "        </article>" + extra_chapters + "'''\n\nanalytics_html")

extra_cards = '''
        <article class="analytic-card">
          <span class="badge-tag">Karta 33 • Skany #202–#207</span>
          <h4>Składka 1003 fl. 10 gr (10 XI 1724) i rozliczenia poborców</h4>
          <p>Czterokolumnowy rejestr podatników Miasta, Podwala, Piasku, Zarzecza oraz Gór i Podlesia wraz ze zbiorczym bilansem poborców dzielnicowych.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 34 • Skany #208–#210</span>
          <h4>Pogłówne Marcowe 1725 r. — demografia i czeladź</h4>
          <p>Szczegółowy wykaz głów w gospodarstwach miejskich i przedmiejskich (komornicy, czeladnicy, zięciowie) oraz posesjonaci żydowscy w Mieście.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 35 • Skany #211–#219</span>
          <h4>Składka 501 fl. 8 gr i „Kucharki Żydowskie” (1725)</h4>
          <p>Ulgi podatkowe za podwody i budowę domów w marcu 1725 r. oraz wyodrębnione działy Winiarzy, Podzamcza i Kucharek Żydowskich we wrześniu 1725 r.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 36 • Skany #220–#225</span>
          <h4>Pożary, zgony 1725 r. i składka 1000 fl. z 29 I 1726 r.</h4>
          <p>Adnotacje metrykalne („umarł”) i pogorzeliskowe („pogorzał de novo buduje się”) w składce na 602 fl. oraz otwarcie wielkiej składki ze stycznia 1726 r.</p>
        </article>'''

anchor_cards = "        </article>'''\nmain_data_json"
assert anchor_cards in src, "Nie znaleziono kotwicy końca kart"
src = src.replace(anchor_cards, "        </article>" + extra_cards + "'''\nmain_data_json")

with open("generate_j26_html_part9_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Utworzono generate_j26_html_part9_authentic.py.")
