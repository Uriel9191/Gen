#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Tworzy generate_j26_html_part14_authentic.py na bazie generate_j26_html_part13_authentic.py,
aktualizując metadane do Partii 14 (skany 1-350, 1366 profili, Rozdziały I-LVI, Karty 1-56)
oraz dopisując Rozdziały LIII-LVI i Karty 53-56.
"""

import os

BASE_DIR = "/home/ubuntu/workspace/Gen"
SRC = os.path.join(BASE_DIR, "generate_j26_html_part13_authentic.py")
DST = os.path.join(BASE_DIR, "generate_j26_html_part14_authentic.py")

NEW_CHAPTERS = '''
        <article class="synthesis-chapter" id="rozdzial-53">
          <h3>Rozdział LIII. Kwitacja z podpisem hebrajskim, Trybunał Zamoyski i złotnicy regimentowi (sierpień–październik 1724, skany #326–#330)</h3>
          <p>Koniec sierpnia 1724 r. otworzył wyjątkowy dokument w skali całej księgi: kwitacja Józefa Jakubowicza alias Kapłowicza z zadośćuczynienia od synagogi kraśnickiej za białego konia (pod zakładem 20 talarów bitych na bóżnicę i zamek oraz świadectwem z synagogi opolskiej), opatrzona oryginalnym podpisem w alfabecie hebrajskim (#326). Równocześnie sługa miejski Jan Kaczorek zeznał o doręczeniu pozwu do Trybunału Miast Państwa Zamoyskiego wójtowi Kasprowi Frankiewiczowi z powództwa Józefa Jardzyka, który odmówił stawiennictwa w Zamościu („bom ia chłop”, #326–#328).</p>
          <p>Na początku października 1724 r. inkwizycje ujawniły intensywną współpracę żydowskich złotników kraśnickich (Abnosia i Abrama Jozefowicza) z oficerami regimentu — chorążym Gorlińskim i porucznikiem, dla którego wyrabiano z 26 łutów srebra nagłówek i podogonie rzędu końskiego (#330). W aktach znalazły się też wizje szkód polnych Tomasza Zdyba, Adama Wilczyńskiego i Bartosza Rymarczyka (#326–#327) oraz bójka leśna z udziałem włodarza Józefa Wrony (#329).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-54">
          <h3>Rozdział LIV. Opłaty rzeźnicze, napady na szynk Michała Żmindy i obdukcje (wrzesień 1724, skany #331–#337)</h3>
          <p>Przełom sierpnia i września 1724 r. dokumentuje spory o daniny rzeźnicze i opłaty od bicia wieprzów (po 6 gr od sztuki), dochodzone przez arendarza Berka oraz Berdysa Łabusiowicza od Jana Chordejowskiego i rzeźników (#331–#332). W życiu publicznym miasta toczył się ostry konflikt wójta przedmiejskiego Marcina Kępy ze Stanisławem Biegajem o wyzwiska na rynku i wycenę 3 kur na 50 zł przy szafarzu Andrzeju Ignatowiczu (#334–#336).</p>
          <p>Dramatyczny przebieg miało najście grupy mieszczan (Józefa i Wojciecha Jardzyków, Stanisława Relianka, Łukasza Wójcika i Kazimierza Tchorza) na dom szynkarza Michała Żmindy, podczas którego wybito okno w ołowiu (zostało 9 szyb), rozlano 5 kwart gorzałki i poturbowano rodzinę Słupskich, a Antoni Słupski w obronie zranił Józefa Jardzyka i Łukasza Wójcika (#336–#337).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-55">
          <h3>Rozdział LV. Cech kowalski, taksacja żupanów i jarmark św. Franciszka (wrzesień–październik 1724, skany #338–#344)</h3>
          <p>Dnia 26 IX 1724 r. urząd miejski zatwierdził wybór Jana Kwaśnicy na starszego cechmistrza rzemiosła kowalskiego w miejsce ustępującego Jana Suromińskiego (#338). Tego samego dnia wpisano szczegółową taksację garderoby Matyjasza Zagoyskiego (ciemnozielony żupan za 14 zł, żupan z królikami za 6 zł, czapka ze srebrną spinką, #338).</p>
          <p>Październik 1724 r. przyniósł serię głośnych spraw obyczajowych i jarmarcznych: wyrok na młodzianów Matyjasza Mazurka, Jakuba Rymka i Walentego Rogalskiego za pobicie śpiącego kantora Józefa Woźnicy (#341), bójkę wdowy Józefowej Macałowej z Janową Chordejowską o drągi i słoninę na jarmarku św. Franciszka zakończoną apelacją do burmistrzów (#340, #344), a także długotrwały proces Wojciecha Jardzyka przeciw Janowi Rodzonkowi o wyzwiska rzucane podczas młocki (#340–#343).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-56">
          <h3>Rozdział LVI. „Odszczekiwanie pod ławą”, spór piwny u Żmindy i grzywny na Bramę Krakowską (październik 1724, skany #345–#350)</h3>
          <p>Ostatnia dekada października 1724 r. utrwaliła niezwykle barwne praktyki sądowe Kraśnika. W sprawie szlachetnego Jana Janickiego przeciw Bartoszowi Chrościkowi i jego żonie o zniewagę złodziejską sąd przypomniał karę „odszczekiwania pod ławą” (darowaną tym razem pod warunkiem grzywien i więzienia, lecz z wyraźnym rygorem na wypadek recydywy, #347). Sąd rozstrzygnął również konflikt między Lachmanem Słomowiczem a Michałem Żmindą o roczny kontrakt szynkowania (30 zł) i rozlany w piwnicy półbeczek piwa (#347–#349).</p>
          <p>Zwieńczeniem partii jest surowy wyrok z 26 X 1724 r. w sprawie Wawrzyńca Kępy przeciw Marcinowi Kępie o złamanie dawnego dekretu z 1720 r. opatrzonego vadium 30 grzywien: ponieważ powód sam okazał się skłonny do zwady, sąd nałożył na niego 15 grzywien oraz 4 grzywny na naprawę Bramy Krakowskiej (a na pozwanego 5 grzywien i 2 grzywny na naprawę murów miejskich), skazując obu na osadzenie za zamkiem (#350).</p>
        </article>'''

NEW_CARDS = '''
        <article class="analytic-card">
          <h4>Karta 53. Autograf hebrajski i złotnicy regimentowi (skany #326–#330)</h4>
          <p>Kwitacja Józefa Jakubowicza alias Kapłowicza z własnoręcznym podpisem w alfabecie hebrajskim oraz zeznania złotników żydowskich o wyrobie srebrnego rzędu końskiego (26 łutów) dla oficerów regimentu.</p>
          <div class="meta">Skany: #326–#330 • Sierpień–Październik 1724</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 54. Najście na szynk Michała Żmindy (skany #336–#337)</h4>
          <p>Inwentarz zniszczeń w domu Żmindy (wybite okno w ołowiu, rozlane 5 kwart gorzałki) i obdukcje wzajemnych ran między grupą Jardzyków i Relianka a rodziną Słupskich.</p>
          <div class="meta">Skany: #336–#337 • Wrzesień 1724</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 55. Cechmistrz kowalski i jarmark św. Franciszka (skany #338–#344)</h4>
          <p>Elekcja Jana Kwaśnicy na starszego cechmistrza kowalskiego, taksacja żupanów Zagoyskiego, pobicie śpiącego kantora Józefa Woźnicy oraz spór o słoninę na jarmarku z apelacją do burmistrzów.</p>
          <div class="meta">Skany: #338–#344 • Wrzesień–Październik 1724</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 56. Odszczekiwanie pod ławą i Brama Krakowska (skany #347–#350)</h4>
          <p>Rzadkie przywołanie kary „odszczekiwania pod ławą” w wyroku dla państwa Janickich, wizja rozlanego piwa u Żmindy oraz grzywny celowe na naprawę Bramy Krakowskiej i murów miejskich.</p>
          <div class="meta">Skany: #347–#350 • Październik 1724</div>
        </article>'''


def main():
    with open(SRC, "r", encoding="utf-8") as f:
        code = f.read()

    replacements = [
        ("main_data_j26_part13.json", "main_data_j26_part14.json"),
        ("gen_data_j26_part13.json", "gen_data_j26_part14.json"),
        ("Partie 1–13 (skany 1–325 z 835)", "Partie 1–14 (skany 1–350 z 835)"),
        (
            "Partie 1–13: skany 1–325 z 835 (metryki, okładka, fol. 1r–160r) • AP Lublin",
            "Partie 1–14: skany 1–350 z 835 (metryki, okładka, fol. 1r–172v) • AP Lublin",
        ),
        ("Rozdziały I–LII", "Rozdziały I–LVI"),
        ("Karty 1–52", "Karty 1–56"),
        ("52 karty analityczne • 52 rozdziały syntezy", "56 kart analitycznych • 56 rozdziałów syntezy"),
    ]

    for old, new in replacements:
        assert old in code, f"Nie znaleziono wzorca: {old}"
        code = code.replace(old, new)

    chapter_anchor = "        </article>'''\n\nanalytics_html"
    assert chapter_anchor in code, "Nie znaleziono kotwicy końca rozdziałów"
    code = code.replace(chapter_anchor, "        </article>" + NEW_CHAPTERS + "'''\n\nanalytics_html", 1)

    card_anchor = "        </article>'''\nmain_data_json"
    assert card_anchor in code, "Nie znaleziono kotwicy końca kart analitycznych"
    code = code.replace(card_anchor, "        </article>" + NEW_CARDS + "'''\nmain_data_json", 1)

    with open(DST, "w", encoding="utf-8") as f:
        f.write(code)

    print(f"Zapisano {DST}")


if __name__ == "__main__":
    main()
