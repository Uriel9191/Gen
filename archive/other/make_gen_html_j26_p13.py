#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Tworzy generate_j26_html_part13_authentic.py na bazie generate_j26_html_part12_authentic.py,
aktualizując metadane do Partii 13 (skany 1-325, 1300 profili, Rozdziały I-LII, Karty 1-52)
oraz dopisując Rozdziały XLIX-LII i Karty 49-52.
"""

import os

BASE_DIR = "/home/ubuntu/workspace/Gen"
SRC = os.path.join(BASE_DIR, "generate_j26_html_part12_authentic.py")
DST = os.path.join(BASE_DIR, "generate_j26_html_part13_authentic.py")

NEW_CHAPTERS = '''
        <article class="synthesis-chapter" id="rozdzial-49">
          <h3>Rozdział XLIX. Spór wójta Kaspra Frankiewicza o klacz, transakcje rynkowe i łaźnia żydowska (maj–czerwiec 1724, skany #301–#306)</h3>
          <p>Przełom maja i czerwca 1724 r. przyniósł głośny proces wójta kraśnickiego Kaspra Frankiewicza przeciw Józefowi Jardzykowi o sprzedaną klacz (24 zł), w którym świadkowie Łukasz Wójcik, Antoni Kowalik i Józef Godowski opisali burzliwy targ na podwórzu wójta i bicie konia pięściami (#301–#303). Sąd skazał Jardzyka na 8 grzywien do kościoła, 6 grzywien sądowi, tydzień więzienia i przeprosiny, dopuszczając apelację do Trybunału (#303), a mimo to wójt złożył protestację o niewydanie konia (#304).</p>
          <p>W czerwcu 1724 r. sąd rozstrzygnął również sprawę drożności przejścia do łaźni żydowskiej i bóżnicy w protestacji Berka przeciw Zoruchowej oraz odnotował intromisję domu w rynku sprzedanego przez Zelmana Laybowicza i Chanę Szmulownę małżonkom Laybusiowi Boruchowiczowi i Esterze Dawidowiczowej za 700 zł (#304). Równolegle winiarka Maryanka Szymonowiczowa dochodziła długów za zboże i gorzałkę od Józefa Godowskiego i winiarza Szymanowskiego (#305–#306), a wójt zarzecki Marcin Kępa zeznawał w sprawach gospodarki miejskiej i gróźb Pawła Wiatra na cmentarzu (#306).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-50">
          <h3>Rozdział L. Bójki w szynku Leybusia, krowy z pastwiska i dyscyplina służby żniwnej (czerwiec–lipiec 1724, skany #307–#313)</h3>
          <p>Wpisy z końca czerwca i początku lipca 1724 r. ukazują gęstą sieć konfliktów sąsiedzkich i rodzinnych: wyprowadzenie Łukasza Kamińskiego od Wawrzyńca Bzdzika wraz z karą więzienia dla Marcinowej Kępiny i Stanisławowej Pyzikowej za najście z kamieniami (#307), kradzież krowy Piotra Kubinka i Moszka Kubinka z udziałem pastucha (#307–#308) oraz zaciętą bójkę w szynku syna Leybusia Boruchowicza między Antonim Jajczykiem a Stanisławem Reliankiem, opisaną przez Marcina Tasowicza i Jakuba Świątka (#310).</p>
          <p>Burmistrz Szymon Stankiewicz wywalczył nakaz powrotu parobka Kazimierza Kępki do pracy na czas żniw pod vadium 4 grzywien dla ojca za podmawianie syna (#309). Sąd uregulował też wieloletnie pretensje o ogródek kowalikowski po zmarłym Tereniu Kapłowiczu na rzecz jego wnuczki Tomichowej Wdowy (#311–#312) oraz nakazał zgodę zwaśnionym braciom Stanisławowi i Bartoszowi Decykom (#313).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-51">
          <h3>Rozdział LI. Działy majątkowe Nowaczyków, baszta „Baba” i akt pojednania z czterema autografami (lipiec 1724, skany #314–#319)</h3>
          <p>Połowa lipca 1724 r. obfitowała w precyzyjne akty majątkowe i administracyjne. Urząd nadał Janowi Potokowskiemu pusty plac Sacrozowski przy baszcie miejskiej zwanej „Baba” (#315), Matyjasz Lis zadeklarował na schadzce pospólstwa odmowę wożenia drzewa i cegły (#316), a ławnicy Jakub Zysk i Wojciech Tokarz przeprowadzili szczegółową taksację chałupy i stodoły Nowaczyków (wyceniając dniówkę ciesielską na 10 groszy), na podstawie której bracia Mikołaj i Tomasz Nowaczykowie mieli spłacić Wojciechowi Wolarczykowi z żoną 46 zł 10 gr (#316–#317).</p>
          <p>Kulminacją prawną okresu był akt uroczystej deprekacji z 17 VII 1724 r., w którym Jadwiga Śmigurowa przeprosiła burmistrza Szymona Stankiewicza z małżonką za publiczną zniewagę magistratu pod vadium 10 grzywien na naprawę murów i 4 niedziel więzienia — opatrzony własnoręcznymi podpisami ks. Piotra Chrapowickiego oraz burmistrzów Wawrzyńca Pilaszkiewicza, Jakuba Gizińskiego i Adama Wilczyńskiego (#318). Na fol. 157r rozstrzygnięto ponadto dział po zmarłym Kazimierzu Relianku (#319).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-52">
          <h3>Rozdział LII. Rzemieślnicy u Pinkwasa, wyrok na Maryannę Bednarkę i garderoba zbiegłego żupnika (sierpień 1724, skany #320–#325)</h3>
          <p>Sierpień 1724 r. otworzyły inkwizycje dworskie z instancji podstarościego Jana Iwanickiego o zaginiony świder plebański oraz spór o zdartą sukmanę Kazimierza Bakałarczyka (#320–#321, #323). Na gospodzie u Pinkwasa doszło do bójki kowala Gabryela Hendla i ślusarza Jana Bochnera z przybyłym z Ostroga Mikołajem Monczakiem, zakończonej zasądzeniem 6 zł odszkodowania (#321–#322, #324).</p>
          <p>Ważnym dokumentem obyczajowym był surowy wyrok na Maryannę Zagoyską Bednarkę za pobicie Kielmana Ayzykowicza i szynkowanie u Żydów (więzienie, plagi oraz vadium 6 grzywien na kościół i sąd, #321, #323–#324), a także taksacja odzieży zbiegłego żupnika niebuskiego (żupanów, spodni grabrynowych i białego kożucha) przyniesionej przez Maryankę Szymonowiczową (#324). Partię zamykają: autograf burmistrza Adama Potokowicza przekazującego pusty plac pisarzowi Andrzejowi Sadowskiemu (#322), oczyszczenie Anny Bartkówny przez „mądrą białogłowę” z pomówienia o ciążę oraz obdukcja ran Leybusia Ayzykowicza od pana Głęboczowskiego (#325).</p>
        </article>'''

NEW_CARDS = '''
        <article class="analytic-card">
          <h4>Karta 49. Proces wójta o klacz i dom w rynku za 700 zł (skany #301–#304)</h4>
          <p>Spór Kaspra Frankiewicza z Józefem Jardzykiem ujawnia mechanizm targów końskich i apelacji do Trybunału; obok nich zapisano sprzedaż domu w rynku żydowskim za 700 zł i protestację o dostęp do łaźni.</p>
          <div class="meta">Skany: #301–#304 • Maj–Czerwiec 1724</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 50. Ogródek kowalikowski i dyscyplina żniwna (skany #309–#312)</h4>
          <p>Nakaz powrotu parobka Kazimierza Kępki na żniwa do burmistrza Stankiewicza oraz prześledzona na przestrzeni dwóch pokoleń historia dzierżawy ogródka kowalikowskiego za czynsz w trzewikach.</p>
          <div class="meta">Skany: #309–#312 • Lipiec 1724</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 51. Taksacja Nowaczyków i 4 autografy na akcie pojednania (skany #315–#318)</h4>
          <p>Nadanie placu przy baszcie „Baba”, cennik robocizny ciesielskiej (10 gr/dzień) oraz akt deprekacji Jadwigi Śmigurowej podpisany osobiście przez ks. Chrapowickiego i trzech burmistrzów.</p>
          <div class="meta">Skany: #315–#318 • Lipiec 1724</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 52. Awantura u Pinkwasa i garderoba żupnika (skany #321–#325)</h4>
          <p>Bójka kraśnickich rzemieślników z przybyszami z Ostroga, surowy wyrok za szynkowanie u Żydów, wycena żupanów zbiegłego żupnika oraz obdukcja „mądrej białogłowy” uwalniająca Annę Bartkównę.</p>
          <div class="meta">Skany: #321–#325 • Sierpień 1724</div>
        </article>'''


def main():
    with open(SRC, "r", encoding="utf-8") as f:
        code = f.read()

    replacements = [
        ("main_data_j26_part12.json", "main_data_j26_part13.json"),
        ("gen_data_j26_part12.json", "gen_data_j26_part13.json"),
        ("Partie 1–12 (skany 1–300 z 835)", "Partie 1–13 (skany 1–325 z 835)"),
        (
            "Partie 1–12: skany 1–300 z 835 (metryki, okładka, fol. 1r–147v) • AP Lublin",
            "Partie 1–13: skany 1–325 z 835 (metryki, okładka, fol. 1r–160r) • AP Lublin",
        ),
        ("Rozdziały I–XLVIII", "Rozdziały I–LII"),
        ("Karty 1–48", "Karty 1–52"),
        ("48 kart analitycznych • 48 rozdziałów syntezy", "52 karty analityczne • 52 rozdziały syntezy"),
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
