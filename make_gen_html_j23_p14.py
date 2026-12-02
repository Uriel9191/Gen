with open("generate_j23_html_part13_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

replacements = [
    ("main_data_j23_part13.json", "main_data_j23_part14.json"),
    ("gen_data_j23_part13.json", "gen_data_j23_part14.json"),
    ("Partie 1–13 (skany 1–325 z 360)", "Partie 1–14 (skany 1–350 z 360)"),
    ("Partie 1–13: skany 1–325 z 360 (fol. 1r–163r + metryki) • AP Lublin", "Partie 1–14: skany 1–350 z 360 (fol. 1r–176r + metryki) • AP Lublin"),
    ("Rozdziały I–LII", "Rozdziały I–LVI"),
    ("Karty 1–52", "Karty 1–56"),
    ("52 karty analityczne • 52 rozdziały syntezy", "56 kart analitycznych • 56 rozdziałów syntezy"),
]

for old, new in replacements:
    assert old in src, f"Nie znaleziono ciągu: {old}"
    src = src.replace(old, new)

new_chapters = """        </article>
        <article class="synteza-card">
          <h3>LIII. Długi pogrzebowe, pustki z czasów powietrza i akta z 1681 r. (#326–#332)</h3>
          <p>Skany #326–#328 (fol. 163v–164v) zamykają wpisy z 1675 r.: Wojciech Dzierżanowski zabezpiecza na staju roli 40 złp na godny pogrzeb u Bartłomieja Kępki i Jadwigi Kuśnierzowskiej (#326), a przedmieszczanin Wawrzyniec Kosiński zeznaje o chałupie i roli spustoszonej podczas zarazy sprzed dwudziestu lat (#328). Następnie księga przeskakuje do lipca–sierpnia 1681 r. (#329–#332), przynosząc m.in. zeznanie żony pisarza miejskiego Skowronowskiej, wizję szkody w sklepie Żyda Smula wyrządzonej przez świnie wdowy Dubikowej (#329–#330) oraz protestację mieszczanina z Turowina Adama Stawowskiego przeciw Walentemu Żytkowicowi o zniewagę przed burmistrzem (#330–#331).</p>
        </article>
        <article class="synteza-card">
          <h3>LIV. Wszyta składka z 1672 r.: obdukcje, karczma Lendry i Bractwo Różańcowe (#333–#339)</h3>
          <p>Na fol. 167v–170v (#333–#339) zachowała się wszyta składka protokołów wójtowsko-ławniczych z maja–września 1672 r. Obejmuje ona egzekucję 160 złp długu dla Bractwa Różańca św. (#334), drobiazgową obdukcję ran Doroty Jajczykowej pobitej pałką przez Jakuba Warchoła (#335), wizję szkody w sadzie wójta Ubalda Ignaczkowica (#336) oraz cykl spraw o szkody polne pod Poświętnem i bójkę między braćmi Peronikami a Jakubem Boguttą w karczmie u Lendry (#337–#339).</p>
        </article>
        <article class="synteza-card">
          <h3>LV. Proces o świętokradztwo i wielka konfiskata dóbr Jana Bałaji z 1670 r. (#340–#347)</h3>
          <p>Kolejna wszyta składka z lat 1669–1670 (fol. 171r–174v, #340–#347) zawiera dwa wyjątkowe procesy kryminalne: sprawę Walentego Karbeli obwinionego o kradzież wotum z obrazu Najświętszej Panny i pieniędzy z puszki Bractwa Różańcowego i skazanego na tortury (#341–#342) oraz szeroko udokumentowany proces przeciwko Janowi Bałaji [Bałajczykowi] z Zarzecza (#344–#347). Po orzeczeniu banicji i konfiskaty majątku, wierzyciele chrześcijańscy i żydowscy (Jan Łapiński, Krzysztof Szada, Jakub Feliks, Berek Koplik, Dawid Rzeźnik, Jakub Horajczyk, Marek Marcha) złożyli przysięgi (w tym Żydzi w bóżnicy), a urząd dokonał taksacji nieruchomości i inwentarza Bałaji na Zarzeczu na łączną sumę 484 złp (#347).</p>
        </article>
        <article class="synteza-card">
          <h3>LVI. Wpisy z września 1669 r. i obdukcja pracowitego z Blichowa (#348–#350)</h3>
          <p>Ostatnie karty tej partii (fol. 175r–176r, #348–#350) pochodzą z najstarszej warstwy chronologicznej jednostki — września 1669 r. Dokumentują zeznania świadków o kłótni Dubikowej z Agnieszką Grabowską na rynku koło jatek (#348), obdukcję ran Żyda Barana (#349) oraz obdukcję ran pracowitego Stanisława Gordka z Blichowa pobitego kijem przez Stanisława Mąkę i Wawrzyńca Żytkowica (#350).</p>
        </article>'''"""

old_chapters_end = "        </article>'''\n\nanalytics_html"
assert old_chapters_end in src, "Nie znaleziono końca rozdziałów syntezy"
src = src.replace(old_chapters_end, new_chapters + "\n\nanalytics_html", 1)

new_cards = """        </article>
        <article class="analytics-card">
          <h3>53. Retrospekcja zarazy z czasów potopu i kontakty z Turowinem (#328, #330–#331)</h3>
          <p>Zeznanie Wawrzyńca Kosińskiego (#328) z 1675 r. dokumentuje spustoszenie chałup i ról podczas powietrza sprzed dwudziestu lat, a protestacja Adama Stawowskiego z Turowina (#330–#331) ukazuje spory przed urzędem miejskim w 1681 r.</p>
        </article>
        <article class="analytics-card">
          <h3>54. Karczma Lendry i drobiazgowe obdukcje z 1672 r. (#335, #337–#339)</h3>
          <p>Składka z 1672 r. utrwala karczmę Lendry jako miejsce spotkań i konfliktów mieszczan (#337–#338) oraz szczegółową obdukcję ran Doroty Jajczykowej (#335) i Marianny Jędrzejowej (#339).</p>
        </article>
        <article class="analytics-card">
          <h3>55. Tortury w procesie o świętokradztwo i taksa dóbr na Zarzeczu — 484 złp (#341–#347)</h3>
          <p>Sprawa Walentego Karbeli (#341–#342) poświadcza stosowanie tortur przy kradzieży wotów kościelnych, zaś egzekucja majątku Jana Bałaji (#344–#347) przynosi bezcenną taksę ról, ogrodów i inwentarza na Zarzeczu (484 złp) oraz przysięgi Żydów w bóżnicy.</p>
        </article>
        <article class="analytics-card">
          <h3>56. Najstarsza warstwa akt z 1669 r.: rynek, jatki i Blichów (#348–#350)</h3>
          <p>Wpisy z września 1669 r. odsłaniają realia kłótni na rynku koło jatek (#348), obdukcję Żyda Barana (#349) oraz obecność mieszkańców sąsiedniego Blichowa przed sądem wójtowskim w Kraśniku (#350).</p>
        </article>'''"""

old_cards_end = "        </article>'''\nmain_data_json"
assert old_cards_end in src, "Nie znaleziono końca kart analitycznych"
src = src.replace(old_cards_end, new_cards + "\nmain_data_json", 1)

with open("generate_j23_html_part14_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Utworzono generate_j23_html_part14_authentic.py")
