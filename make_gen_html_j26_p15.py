#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Tworzy generate_j26_html_part15_authentic.py na bazie generate_j26_html_part14_authentic.py,
aktualizując metadane do Partii 15 (skany 1-375, 1424 profili, Rozdziały I-LX, Karty 1-60)
oraz dopisując Rozdziały LVII-LX i Karty 57-60.
"""

import os

BASE_DIR = "/home/ubuntu/workspace/Gen"
SRC = os.path.join(BASE_DIR, "generate_j26_html_part14_authentic.py")
DST = os.path.join(BASE_DIR, "generate_j26_html_part15_authentic.py")

NEW_CHAPTERS = '''
        <article class="synthesis-chapter" id="rozdzial-57">
          <h3>Rozdział LVII. Spór o tatarkę z pól popkowskich, kaczki młynarza i krowę Balasy (listopad 1724, skany #351–#357)</h3>
          <p>Listopad 1724 r. przyniósł finał wielomiesięcznego procesu Stanisława Relianka z wójtem zarzeckim Marcinem Kępą, Janem Rodzonkiem i Józefem Jardzykiem o rzekomą kradzież 12 kop tatarki z pól popkowskich i pary wołów (#351–#353). Sąd wójtowski wymierzył precyzyjne kary wszystkim czterem stronom, skazując Kępę na tydzień więzienia, a Relianka za zabranie 4 snopów na 2 grzywny do zakrystii i kaplicy NMP (#353). W tym samym czasie sąd rozstrzygnął sprawę młynarza Stanisława Brzezina przeciw Kudrelikowej o pomówienie o kradzież kaczek (#352, #354–#355) oraz otaksował zajętą krowę Stanisława Balasy na 18 zł za dług wobec Kielmana (#356).</p>
          <p>W połowie listopada 1724 r. odnotowano także kontumację Jana Kępy na wniosek kaznodziei ks. Piotra Chrapowickiego (#356), zeznanie wdowy Ewy Bartoszowej Młynarczykowej o napadzie żołnierzy na karczmarza z Budzynia (#356–#357) oraz wyrok w sprawie Stanisława Biegaja przeciw Wojciechowi Kozie, nakazujący skazanemu ufundowanie 2 Mszy św. za znieważenie pamięci zmarłego ojca powoda (#357).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-58">
          <h3>Rozdział LVIII. „Szkoła żydowska”, wyrok na Katarzynę Gwizdałową i spór o ołtarze? (grudzień 1724, skany #358–#366)</h3>
          <p>Przełom listopada i grudnia 1724 r. zdominował głośny proces burmistrza i cechmistrza krawieckiego Szymona Stankiewicza przeciw ławnikowi Janowi Chordejowskiemu i jego żonie (#358, #360–#361, #364–#366). W zeznaniach świadków (Szymona Łomnickiego, Józefowej Macałowej i Michała Żmindy) przywołano ostrą obelgę Janowej Chordejowskiej rzucaną w rynku od kościoła Św. Ducha: „za co burmistrzem został, coś szkołę żydowską postawił w mieście” (#358, #361), zakończoną wyrokiem 3 funtów wosku (w tym dla cechu krawieckiego) i 3 dni więzienia (#366).</p>
          <p>Dnia 14 XII 1724 r. zapadł jeden z najsurowszych wyroków obyczajowych księgi: Katarzyna Gwizdałowa została skazana na chłostę na czterech rogach miasta (po 30 plag) za cudzołóstwo w winiarni Leybusia Chayki, a Matyjasz Wolarczyk za rajfurstwo żony Maryanny na 4 funty wosku i leżenie krzyżem przez trzy dni świąt Bożego Narodzenia (#366–#367). W grudniu dokonano także precyzyjnego pomiaru ogródka kowalikowskiego nad rzeką (#361) oraz przesłuchano 7 świadków nocnych schadzek Pawła Mazurka z kidaczową (#362–#363).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-59">
          <h3>Rozdział LIX. Rok 1725: lichwa żydowska, pożar u Mrozowskiego i elekcja Gizińskiego (styczeń–kwiecień 1725, skany #367–#370)</h3>
          <p>Nowy rok sądowy 1725 otworzył dekret z 9 I 1725 r. w sprawie Kasperyny Białowiczowej przeciw Matyjaszowi Zagoyskiemu, w którym sąd uregulował narosłą od 1722 r. lichwę („po półgroszka od złotego”), rozkładając sumę 68 zł 10 gr na cztery raty (#367). W styczniu instygator miejski Jan Chordejowski wniósł sprawę obyczajową przeciw Pawłowi Mazurkowi i Maryannie Kidaczowej (#368), a 10 II 1725 r. w obecności stolnika tarnowskiego i burgrabiego klucza kraśnickiego Andrzeja Boryszowskiego przeprowadzono dochodzenie w sprawie podpalenia domu Antoniego Mrozowskiego na gościńcu (#369).</p>
          <p>Wiosna 1725 r. przyniosła przekazanie rezydencji burmistrzowskiej Jakubowi Gizińskiemu przez Szymona Stankiewicza (15 III 1725, #370), taksację konia i homontów furmana dla Herszka Laybusiowicza (#370) oraz dwie transakcje gruntowe: sprzedaż roli Pyzikowskiej z chałupą Grzegorzowi Rycierzowi za 60 zł i sprzedaż łąki Janowi Bulejowi za 18 zł (#370).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-60">
          <h3>Rozdział LX. Konflikt w cechu szewskim, półłanek płownikowski i spór o ołtarze Bożego Ciała (maj–czerwiec 1725, skany #371–#375)</h3>
          <p>Maj 1725 r. upłynął pod znakiem ostrego konfliktu w cechu szewskim między cechmistrzem i ławnikiem Mikołajem Okoniem a szewcem Janem Potokowiczem o kałamarz cechowy, samowolne wydatki ze skrzynki cechowej na wesele oraz zarzut kradzieży krowy Pinkwasa, zakończonego karą 8 grzywien i tygodnia więzienia dla Potokowicza (#371–#374). Równolegle urząd przekazał pustą ćwierć Trojczakowską Stanisławowi Biegajowi (#371–#372) oraz spisał kwitację z krzyżykiem niepiśmiennego Józefa Jardzyka i sprzedaż półłanka płownikowskiego Wojciechowi Wolakowi za 50 zł (#374).</p>
          <p>Po przekazaniu rezydencji burmistrzowskiej Wawrzyńcowi Pilaszkowiczowi i zaprzysiężeniu strażnika zamkowego Matyjasza Pełki (30 V 1725 r., #375), księga utrwaliła na instancję konwentu kanoników regularnych szczegółową inkwizycję z 4 VI 1725 r. dotyczącą sporów rzemieślniczych przy piciu gorzałki o to, przed czyim domem w rynku — kowala Gabryela czy pod kamienicą Żmindy — mają stawać ołtarze na procesję Bożego Ciała (#375).</p>
        </article>'''

NEW_CARDS = '''
        <article class="analytic-card">
          <h4>Karta 57. Pokuta za zniewagę zmarłego i wyrok na Kępę (skany #351–#357)</h4>
          <p>Rozliczenie sporu o tatarkę z pól popkowskich, napaść żołnierzy na karczmarza z Budzynia oraz wyrok nakazujący Wojciechowi Kozie opłacenie 2 Mszy św. za znieważenie zmarłego ojca Stanisława Biegaja.</p>
          <div class="meta">Skany: #351–#357 • Listopad 1724</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 58. „Szkoła żydowska” i chłosta na czterech rogach (skany #358–#366)</h4>
          <p>Obelgi wobec burmistrza Stankiewicza o postawieniu szkoły żydowskiej oraz surowy wyrok obyczajowy na Katarzynę Gwizdałową (120 plag na 4 rogach miasta) i pokuta krzyżem Matyjasza Wolarczyka.</p>
          <div class="meta">Skany: #358–#366 • Grudzień 1724</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 59. Dochodzenie o podpalenie przy burgrabim Boryszowskim (skany #367–#370)</h4>
          <p>Pierwszy akt z 1725 r. regulujący lichwę (po półgroszka od złotego), funkcja instygatora Jana Chordejowskiego oraz dochodzenie o podpalenie domu Antoniego Mrozowskiego na gościńcu.</p>
          <div class="meta">Skany: #367–#370 • Styczeń–Kwiecień 1725</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 60. Cech szewski i ołtarze na Boże Ciało (skany #371–#375)</h4>
          <p>Proces o kałamarz i skrzynkę cechu szewskiego, krzyżyk niepiśmiennego Jardzyka, przysięga strażnika Matyjasza Pełki oraz zeznania o sporze cechowym o lokalizację ołtarzy Bożego Ciała w rynku.</p>
          <div class="meta">Skany: #371–#375 • Maj–Czerwiec 1725</div>
        </article>'''


def main():
    with open(SRC, "r", encoding="utf-8") as f:
        code = f.read()

    replacements = [
        ("main_data_j26_part14.json", "main_data_j26_part15.json"),
        ("gen_data_j26_part14.json", "gen_data_j26_part15.json"),
        ("Partie 1–14 (skany 1–350 z 835)", "Partie 1–15 (skany 1–375 z 835)"),
        (
            "Partie 1–14: skany 1–350 z 835 (metryki, okładka, fol. 1r–172v) • AP Lublin",
            "Partie 1–15: skany 1–375 z 835 (metryki, okładka, fol. 1r–185r) • AP Lublin",
        ),
        ("Rozdziały I–LVI", "Rozdziały I–LX"),
        ("Karty 1–56", "Karty 1–60"),
        ("56 kart analitycznych • 56 rozdziałów syntezy", "60 kart analitycznych • 60 rozdziałów syntezy"),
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
