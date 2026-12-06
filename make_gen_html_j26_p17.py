#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tworzy generate_j26_html_part17_authentic.py na bazie Partii 16 (Rozdziały LXV–LXVIII i Karty 65–68)."""

with open("generate_j26_html_part16_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

replacements = [
    ("main_data_j26_part16.json", "main_data_j26_part17.json"),
    ("gen_data_j26_part16.json", "gen_data_j26_part17.json"),
    ("Partie 1–16 (skany 1–400 z 835)", "Partie 1–17 (skany 1–425 z 835)"),
    (
        "Partie 1–16: skany 1–400 z 835 (metryki, okładka, fol. 1r–197v) • AP Lublin",
        "Partie 1–17: skany 1–425 z 835 (metryki, okładka, fol. 1r–209v) • AP Lublin",
    ),
    ("Rozdziały I–LXIV", "Rozdziały I–LXVIII"),
    ("Karty 1–64", "Karty 1–68"),
    ("64 karty analityczne • 64 rozdziałów syntezy", "68 kart analitycznych • 68 rozdziałów syntezy"),
    ("64 karty analityczne • 64 rozdziały syntezy", "68 kart analitycznych • 68 rozdziałów syntezy"),
]

for old, new in replacements:
    if old in src:
        src = src.replace(old, new)

assert "main_data_j26_part17.json" in src
assert "gen_data_j26_part17.json" in src
assert "Partie 1–17 (skany 1–425 z 835)" in src
assert "Rozdziały I–LXVIII" in src
assert "Karty 1–68" in src

new_chapters = """        </article>
        <article class="synthesis-chapter" id="rozdzial-65">
          <h3>Rozdział LXV. Bójki przy młynie i na polu Błażejowskiego, kradzież pszenicy i obdukcja czeladnika (listopad 1725, skany #401–#407)</h3>
          <p>Jesień 1725 r. przyniosła wyrok nakazujący Dawnemu zwrot sukni Kazimierzowi Młynarczykowi (#401) oraz protestację i reprotestację Jana Łodzonka z Wojciechem Jardzykiem o pobicie małżonki przy młynie (#401–#402). Odnotowano także inkwizycję z 2 XI 1725 r. (z dubletem mikrofilmowym fol. 198v na #402–#403) w sporze Stanisława Relianka z Pawłem Wiatrkiem oraz zeznanie Ewy Woźniakówny o sporze przy pasieniu bydła na polu Pana Błażejowskiego (#404–#405).</p>
          <p>Po przekazaniu rezydencji burmistrzowskiej przez Wawrzyńca Pilaszkowicza Szymonowi Stankiewiczowi (#405), sąd wysłuchał obdukcji czeladnika kowalskiego Marcina Bąkowskiego u Tomasza Kowalskiego przeciw Stanisławowi Sadowskiemu i świadectwa Kazimierza Słosińskiego Cetli o bójce u Lachmana Słomowicza (#405–#407). Równocześnie deputowani Wojciech Tokarz i Łukasz Wójcik przeprowadzili 12 XI 1725 r. wizję kradzieży pszenicy ze stodoły Matyjasza Rudkowskiego, po której ślad prowadził do płotu Kazimierza Kazimierskiego (#406–#407).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-66">
          <h3>Rozdział LXVI. Przysięga w sprawie pszenicy, protestacja o podpalenie, prawo miejskie Bzdzika i taksacja kontusza (listopad–grudzień 1725, skany #408–#413)</h3>
          <p>Koniec 1725 r. przyniósł wyrok przeciw Kazimierzowi Kazimierskiemu (15 grzywien i tydzień więzienia po wykonaniu przysięgi, #408, #411) oraz dekret w sprawie Pana Malborskiego przeciw Słojanowi i jego córce o publiczne zniewagi na rynku (#408). Wpisano też protestację Adama Głowackiego przeciw Andrzejowi Kurkowi o podłożenie ognia w nocy (#409), rozliczenia Eliasza Moszkowicza z Matyjaszem Frustkiem (#410) oraz sprawę cechową Łukasza Toporka przeciw Andrzejowi Zynkowiczowi o zniknięcie narzędzia i zniewagi podczas kolacyi (#411–#412).</p>
          <p>Cennym wpisem ustrojowym jest przyjęcie prawa miejskiego (magdeburskiego) przez przedmieszczanina Stanisława Bzdzika z 18 VII 1725 r. (#413). Ponadto przed św. Tomaszem 1725 r. mistrzowie cechowi Szymon Stankiewicz i Jan Chordejowski wraz z żydowskim krawcem Herszkiem Wulfem otaksowali kontusz sukna francuskiego na 20 zł, a sąd przyjął obdukcję okaleczonej ręki Matyjasza Krzyżaka (#413).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-67">
          <h3>Rozdział LXVII. Początek roku 1726: zajścia w Zakrzowie, testament Rudkowskiego i manifestacja braci Sobieszczańskich (styczeń–luty 1726, skany #414–#419)</h3>
          <p>Pierwsze akta z 1726 r. otworzyła inkwizycja przed Trzema Królami z udziałem żołnierza z kompanii rotmistrza oraz sprawa Janowej Kępiny i obdukcja ciężko pobitego Wojciecha Galanta przeciw Kazimierzowi Łysakowi (#414). Kolejne karty dokumentują protestację włodarza stróskiego Wojciecha Blinowiaka, kradzież czapki Jędrycha Czapki, obdukcje Stanisława Gąski oraz Andrzeja Szygowskiego i Błażeja Widomskiego ze wsi Zakrzów (#415–#416).</p>
          <p>25 I 1726 r. Matyjasz Rudkowski złożył przed sądem szczegółowy zapis testamentowy na rzecz chorej żony, z wyliczeniem inwentarza i posagu po pierwszej żonie Annie Pilaszkiewiczowej (#416–#417). Po święcie Nawrócenia św. Pawła szlachetni Michał Rozniata, Jan i Stanisław Sobieszczańscy wnieśli solenną manifestację (z własnoręcznym podpisem i aresztem szabli) przeciw żydom Libmanowi i Jamowi o napaść na podcieniu (#417–#418), a 5–6 II 1726 r. osądzono Tomasza Tyrawskiego w sprawie szlachetnego Józefa Jeżowskiego (#418–#419).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-68">
          <h3>Rozdział LXVIII. Rejestr długów Marcina Kozy, zakaz służby u Żydów i sprzedaż ogródka Więckowskiego (luty 1726, skany #420–#425)</h3>
          <p>Na fol. 207r Marcin Koza oblatował drobiazgowy rejestr spłaty 101 zł 7 gr długów zaciągniętych za żoną wdową po Stanisławie Grymuzie u 11 wierzycieli (m.in. Lochli, Abrama Starego, Zorayskiego, Laybusia Ryzykowicza, Maryanki i Wojciecha Zdyba, #420). Wpisano też poręczenie z krzyżykami niepiśmiennych Szymona Truskawki i Adama Składki oraz najem Wojciecha Rejka na strażnika miejskiego za 32 zł rocznie (#420–#421).</p>
          <p>Lutowe sesje utrwaliły także głośną protestację organmistrza Mikołaja Bzdzika przeciw Michałowi Żmindzie (#421–#422), wykonanie rozkazu biskupa krakowskiego o zakazie służby kobiet chrześcijańskich u Żydów (#422), skazanie Żmindy w sprawie wójta Kaspra Frankiewicza na więzienie w Bramie Krakowskiej (#422–#423), ugodę braci Wolaków z Matyjaszem Koszykowiczem (#423), sprzedaż ogródka Więckowskiego Janowi i Barbarze Chordejowskim za 44 zł (#424) oraz rozliczenia podatkowe i zbożowe Matyjasza Wileńskiego z Janem Grotką (#425).</p>
        </article>'''"""

old_ch_anchor = "        </article>'''\n\nanalytics_html"
assert old_ch_anchor in src, "Nie znaleziono kotwicy końca rozdziałów"
src = src.replace(old_ch_anchor, new_chapters + "\n\nanalytics_html", 1)

new_cards = """        </article>
        <article class="analytic-card">
          <h4>Karta 65. Bójka przy młynie i kradzież pszenicy Rudkowskiego (skany #401–#407)</h4>
          <p>Protestacje Łodzonka i Jardzyka, dublet fol. 198v (#402–#403), spór o pasienie bydła na polu Pana Błażejowskiego oraz wizja skradzionej pszenicy prowadząca do płotu Kazimierskiego.</p>
          <div class="meta">Skany: #401–#407 • Listopad 1725</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 66. Prawo miejskie Bzdzika i taksacja kontusza (skany #408–#413)</h4>
          <p>Wyrok w sprawie Malborskiego przeciw Słojanowi, skarga o podpalenie Adama Głowackiego, przyjęcie prawa magdeburskiego przez Stanisława Bzdzika oraz oszacowanie kontusza na 20 zł.</p>
          <div class="meta">Skany: #408–#413 • Listopad–Grudzień 1725</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 67. Rok 1726: testament Rudkowskiego i manifestacja Sobieszczańskich (skany #414–#419)</h4>
          <p>Zajścia w karczmie w Zakrzowie, inwentarz majątkowy i zapis testamentowy Matyjasza Rudkowskiego, autograf Michała Rozniaty Sobieszczańskiego oraz wyrok na Tomasza Tyrawskiego.</p>
          <div class="meta">Skany: #414–#419 • Styczeń–Luty 1726</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 68. Rejestr 101 zł 7 gr Marcina Kozy i zakaz służby u Żydów (skany #420–#425)</h4>
          <p>Zbilansowany rejestr 11 wierzycieli Marcina Kozy (101 zł 7 gr), pensja strażnika Wojciecha Rejka (32 zł), rozkaz biskupa krakowskiego o służbie u Żydów oraz sprzedaż ogródka Więckowskiego.</p>
          <div class="meta">Skany: #420–#425 • Luty 1726</div>
        </article>'''"""

old_card_anchor = "        </article>'''\nmain_data_json"
assert old_card_anchor in src, "Nie znaleziono kotwicy końca kart analitycznych"
src = src.replace(old_card_anchor, new_cards + "\nmain_data_json", 1)

with open("generate_j26_html_part17_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Utworzono generate_j26_html_part17_authentic.py")
