with open("generate_j23_html_part6_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

replacements = [
    ("main_data_j23_part6.json", "main_data_j23_part7.json"),
    ("gen_data_j23_part6.json", "gen_data_j23_part7.json"),
    ("Partie 1–6 (skany 1–150 z 360)", "Partie 1–7 (skany 1–175 z 360)"),
    ("Partie 1–6: skany 1–150 z 360 (fol. 1r–73v + metryki) • AP Lublin", "Partie 1–7: skany 1–175 z 360 (fol. 1r–87r + metryki) • AP Lublin"),
    ("Rozdziały I–XXIV", "Rozdziały I–XXVIII"),
    ("Karty 1–24", "Karty 1–28"),
    ("24 karty analityczne • 24 rozdziałów syntezy", "28 kart analitycznych • 28 rozdziałów syntezy"),
]

for old, new in replacements:
    if old not in src and old == "24 karty analityczne • 24 rozdziałów syntezy":
        old = "24 karty analityczne • 24 rozdziały syntezy"
    assert old in src, f"Nie znaleziono ciągu: {old}"
    src = src.replace(old, new)

new_chapters = """        </article>
        <article class="synteza-card">
          <h3>XXV. Wyrok za tumult w domu Mośka Żyda i obrót placami w Kraśniku (III–IV 1680)</h3>
          <p>Skany #151–#152 zamykają głośną sprawę tumultu z lutego 1680 r.: po zeznaniach Mośka Żyda, Jakuba Jakubowskiego i Stanisława Raciborkowica sąd skazał Stanisława Różyckiego na 3 dni więzienia na Bramie Kraśnickiej za pobicie Jana Grudniewicza i Barankowica. W tym samym czasie Paweł Różycki sprzedał pusty plac przy ulicy Lubelskiej Żydowi Smulowi Moszkowicowi za 70 złp (#152), a Krystyna Pionowa alias Bełżecka domek na Podlesiu Stanisławowi Pochwale za 50 złp (#153–#154).</p>
        </article>
        <article class="synteza-card">
          <h3>XXVI. Rynek ról przedmiejskich i spór o ćwierć Reginy Blechowej (IV 1680)</h3>
          <p>Karty #157–#167 dokumentują intensywne transakcje gruntowe wiosną 1680 r. pod przewodnictwem podwojskiego Jana Chobelewskiego (zastępującego wójta Ubalda Janaszkowica): sprzedaż ogrodu na Podlesiu przez Wojciecha Krubewica Janowi Kudrelskiemu za 50 złp (#157–#158), sprzedaż ogrodu przy kościółku szpitalnym przez wdowę Katarzynę Parsinę Tomaszowi Tłuczkowi za 50 złp (#158–#159), niwki Krubewica Stanisławowi Kafarskiemu za 50 złp (#164), 6 zagonów rajcy Grzegorza Foxa w niwce Włochowskiej ławnikowi Tomaszowi Paźkiewiczowi za 50 złp (#166–#167) oraz podwójną sprzedaż ćwierci na Piaskach przez Reginę Blechową (#160–#162, #165).</p>
        </article>
        <article class="synteza-card">
          <h3>XXVII. Echa inkursji tatarskiej i spór o koło oraz bójki jarmarczne (V–VI 1680)</h3>
          <p>Na skanie #171 (fol. 85r) w sporze Wojciecha Bartoszka z Kacprem Świetkiem o 15 złp za drzewo i koło pojawia się bezcenna wzmianka o czasach inkursji tatarskiej (*pod czas inkursyey Tatarskiej*) i pobycie Koniecpolskiego? w Kraśniku. Równolegle maj i czerwiec 1680 r. przynoszą serię procesów o bójkę na jarmarku między tkaczem Kazimierzem Rosyńskim a Maciejem Skrzypkiem (zakończoną komplanacją na 19 złp, #166, #169–#172) oraz wielowątkowy spór sąsiedzki Wojciecha Bartoszka z Janem Smolskim o szkody w życie i pszenicy (#171–#174).</p>
        </article>
        <article class="synteza-card">
          <h3>XXVIII. Ostatnia wola Andrzeja Wardeszki i podział majątku synów (VI 1680)</h3>
          <p>Skany #174–#175 przynoszą zeznanie Józefa Madejczyka z 7 czerwca 1680 r. o ustnej ostatniej woli umierającego Andrzeja Wardeszki [Wardęgi?] starego, który rozdysponował dwie klacze (jedną na pogrzeb, drugą dla młodszego syna), podzielił dom między izbę białą (młodszy) a piekarnię (starszy) oraz nakazał obu synom (Wojciechowi i Jakubowi) wspólną spłatę 50 złp długu dla Pułłanki [?]. Akt ten stanowi bezpośrednie wyjaśnienie genezy późniejszych sporów działowych braci z 1682 r. (#117–#122).</p>
        </article>'''"""

old_chapters_end = "        </article>'''\n\nanalytics_html"
assert old_chapters_end in src, "Nie znaleziono końca rozdziałów syntezy"
src = src.replace(old_chapters_end, new_chapters + "\n\nanalytics_html", 1)

new_cards = """        </article>
        <article class="analytics-card">
          <h3>25. Więzienie na Bramie Kraśnickiej i topografia miasta</h3>
          <p>Dekret przeciwko Stanisławowi Różyckiemu (#152) poświadcza wykorzystywanie Bramy Kraśnickiej jako aresztu miejskiego (3 dni więzienia), a transakcje z 1680 r. lokalizują ulicę Lubelską (#152), kościółek szpitalny (#158), Podlesie (#153, #158), Piaski (#160–#161) i niwkę Włochowską (#167).</p>
        </article>
        <article class="analytics-card">
          <h3>26. Zastępstwo urzędu wójtowskiego przez podwojskiego</h3>
          <p>W kwietniu i maju 1680 r. w zastępstwie nieobecnego wójta Ubalda Janaszkowica sesje sądowe i litkupy prowadził podwojski Jan Chobelewski (*pro tunc ViceAdvocatus*, #157–#158, #160, #164, #167), co dokumentuje ciągłość pracy kraśnickiej ławy.</p>
        </article>
        <article class="analytics-card">
          <h3>27. Pamięć inkursji tatarskiej i jarmarków kraśnickich</h3>
          <p>Zapis z 31 maja 1680 r. (#171) utrwala żywą w Kraśniku pamięć najazdu tatarskiego (*pod czas inkursyey Tatarskiej*), a zeznania świadków w sprawie Rosyńskiego i Skrzypka (#169–#170) ilustrują atmosferę kraśnickiego jarmarku.</p>
        </article>
        <article class="analytics-card">
          <h3>28. Mikrohistoria dziedziczenia: testament Andrzeja Wardeszki</h3>
          <p>Połączenie wpisu z 7 czerwca 1680 r. (#174–#175) z aktami z lipca 1682 r. (#117–#122) pozwala prześledzić pełny cykl pokoleniowy rodziny Wardeszków — od ustnego testamentu ojca Andrzeja po sądowy dział ojcowizny między braćmi Wojciechem i Jakubem.</p>
        </article>'''"""

old_cards_end = "        </article>'''\nmain_data_json"
assert old_cards_end in src, "Nie znaleziono końca kart analitycznych"
src = src.replace(old_cards_end, new_cards + "\nmain_data_json", 1)

with open("generate_j23_html_part7_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Utworzono generate_j23_html_part7_authentic.py")
