#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tworzy generate_j26_html_part16_authentic.py na bazie Partii 15 (Rozdziały LXI–LXIV i Karty 61–64)."""

with open("generate_j26_html_part15_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

replacements = [
    ("main_data_j26_part15.json", "main_data_j26_part16.json"),
    ("gen_data_j26_part15.json", "gen_data_j26_part16.json"),
    ("Partie 1–15 (skany 1–375 z 835)", "Partie 1–16 (skany 1–400 z 835)"),
    (
        "Partie 1–15: skany 1–375 z 835 (metryki, okładka, fol. 1r–185r) • AP Lublin",
        "Partie 1–16: skany 1–400 z 835 (metryki, okładka, fol. 1r–197v) • AP Lublin",
    ),
    ("Rozdziały I–LX", "Rozdziały I–LXIV"),
    ("Karty 1–60", "Karty 1–64"),
    ("60 kart analitycznych • 60 rozdziałów syntezy", "64 karty analityczne • 64 rozdziały syntezy"),
]

for old, new in replacements:
    assert old in src, f"Brak kotwicy: {old}"
    src = src.replace(old, new)

new_chapters = """        </article>
        <article class="synthesis-chapter" id="rozdzial-61">
          <h3>Rozdział LXI. Kuna pod pręgierzem za ołtarze Bożego Ciała, oskarżenie o czary i spory sąsiedzkie (czerwiec 1725, skany #376–#381)</h3>
          <p>Dalszy ciąg sprawy o ołtarze na Boże Ciało przyniósł surowy dekret przeciw cechmistrzowi Janowi Kwasiewiczowi, skazanemu na stanie w kunie pod pręgierzem za zniewagę podczas sporu przy ratuszu (#376). W tym samym okresie Tomasz Zdyb sprzedał część pola Koprowskiego Mikołajowi Biegajczykowi (#376), a przed sądem rozpatrywano obelgi o czary („wiedźmo czarownico”) między Wojciechową Koziną a Jancorkową (#377, #379).</p>
          <p>Czerwcowe sesje objęły także bójkę z winiarzem w domu Szymona Jankowicza (#378), spór Józefa Koszyka z Wojciechem Kładkowskim o sukmanę (#378–#379), procesy żydówek Maryanki i Lochli przeciw winiarzowi Matyjaszowi Krugowi (#379–#380), pozew Mikołaja Okonia przeciw Janowi Potokowiczowi o pomówienie szwagra w sprawie krowy Pinkwasa (#380) oraz skargę podleśniczego Jana Janickiego przeciw Bartłomiejowej Antonikowej o dzbanek (#381).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-62">
          <h3>Rozdział LXII. Komplanacja Sępika z Łysakiem, taksacja ogródka, autograf przeora i bójka u Zorucha (lipiec–sierpień 1725, skany #382–#387)</h3>
          <p>W drugiej połowie czerwca i w lipcu 1725 r. zawarto komplanację w sprawie pobicia Stanisława Sępika ze Słodkowa przez Kazimierza Łysaka (#381–#383), wydano dekret dla żydówki Maryanki przeciw Mikołajowi Okoniowi i cechowi szewskiemu o dzieciągi/skóry (#382) oraz przeprowadzono taksację ogródka kowalikowskiego po Wawrzyńcu Kowaliku i Korczykach (#383). Zapisano również dział spadkowy Jędrzejowej Bogaciny z Janem Kaganem (#384) i inkwizycję przeciw Matyjaszowi Krugowi (#384–#385).</p>
          <p>Szczególną wartość źródłową ma własnoręczny podpis (autograf) przeora konwentu kanoników regularnych ks. Sebastyjana Korzennego kwitującego Annę Hapalichę (#385). Kolejne karty dokumentują bójkę Maryjanki Ciołek z Marcinem Kozą w szynku Zorucha (#386–#387), spór Jakuba Bagaża z pasierbicą Szymonową Madeyczykową oraz powtórną intromisję Anny Macałowej na ogród Gabrysiowski (#387).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-63">
          <h3>Rozdział LXIII. Apelacja do ekonoma, szkody od bydła żydowskiego i obdukcja chirurgiczna (sierpień–wrzesień 1725, skany #388–#394)</h3>
          <p>Sierpień 1725 r. przyniósł obdukcję chłopca w sprawie Matyjasza Maruszczyka przeciw Stanisławowi Bzdzikowi oraz kontrakt o chałupę i ogród między Matyjaszem Koszykowiczem a Janem Barankowiczem, zakończony apelacją do ekonoma (#388–#389). Urząd miejski przeprowadził także wizję szkód wyrządzonych przez krowy żydowskie u Bartosza Rymarczyka, Benedykta Strzałkowskiego i Wojciecha Tokarza (#389) oraz inkwizycję Andrzeja Peronka przeciw Wojciechowi Kawce (#390–#391).</p>
          <p>We wrześniu 1725 r. odnotowano obdukcję Maryny Kamykowskiej (#391), spór Tomasza Cetli z Józefem Zdybem oraz urzędową obdukcję chirurgiczną (<em>flajtruk</em>) pobitego Żyda Laybusia Szmulowicza i jego zięcia Marka (#392). Następnie wpisano obdukcję Antoniego Nowackiego przeciw Kazimierzowi Bzdzikowi (#393), komplanację podleśniczego Jana Janickiego z Michałem Grządką (#393–#394), protestację szlachetnego Józefa Jeżowskiego przeciw Tomaszowi Tyrawskiemu oraz przysięgę Agnieszki Kotlarzowej (#394).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-64">
          <h3>Rozdział LXIV. Postrzelenie wołu, rabunek na arendarzu, zerwane zaręczyny i wosk do ołtarza św. Antoniego (wrzesień–październik 1725, skany #395–#400)</h3>
          <p>Jesienne roki 1725 r. otworzyły wyrok w sprawie Adama i Kazimierza Tokarczyków oraz skarga Matyjasza Cwoki przeciw Starowskiemu o postrzelenie wołu (#395). Wpisano także taksację konia Benedykta Strzałkowskiego u Eliasza Pinkwasiewicza, szkodę w soli ruskiej Mikołaja Przypada od koni Rotmistrza oraz sprawę rabunku na arendarzu Moszku Szmulowiczu przeciw Pawłowi Wiatrowi (#396–#397).</p>
          <p>Końcowe skany partii dokumentują barwny proces Matyjasza Koszykowicza przeciw Antoniowej Wdowie i Maryannie Koszykowiczowej o zerwane zaręczyny i zwrot poniesionych kosztów (#397–#398), spór Kazimierza Stachowicza z Andrzejem Jankowiczem w sprawie cechowej o wosk do ołtarza św. Antoniego (#399–#400), rozliczenie Jędrzeja Moskalika z żydem Eliaszkiem Koplikiem (#399) oraz sprawę Wolakowej Wdowy przeciw Marcinowi Zdybowi (#400).</p>
        </article>'''"""

old_ch_anchor = "        </article>'''\n\nanalytics_html"
assert old_ch_anchor in src, "Nie znaleziono kotwicy końca rozdziałów"
src = src.replace(old_ch_anchor, new_chapters + "\n\nanalytics_html", 1)

new_cards = """        </article>
        <article class="analytic-card">
          <h4>Karta 61. Kuna pod pręgierzem i proces o czary (skany #376–#381)</h4>
          <p>Skazanie cechmistrza Jana Kwasiewicza na stanie w kunie pod pręgierzem, wyzwiska o czary między Koziną a Jancorkową, bójka u Szymona Jankowicza oraz sprawa o dzbanek podleśniczego Janickiego.</p>
          <div class="meta">Skany: #376–#381 • Czerwiec 1725</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 62. Komplanacja Sępika, taksacja i autograf przeora (skany #382–#387)</h4>
          <p>Ugoda Stanisława Sępika z Kazimierzem Łysakiem, taksacja ogródka kowalikowskiego, własnoręczny podpis przeora ks. Sebastyjana Korzennego oraz bójka Maryjanki Ciołek z Marcinem Kozą u Zorucha.</p>
          <div class="meta">Skany: #382–#387 • Lipiec–Sierpień 1725</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 63. Apelacja do ekonoma i obdukcja chirurgiczna (skany #388–#394)</h4>
          <p>Kontrakt Koszykowicza z Barankowiczem z apelacją do ekonoma, szkody od krów żydowskich, obdukcja chirurgiczna (flajtruk) Laybusia Szmulowicza oraz komplanacja Janickiego z Grządką.</p>
          <div class="meta">Skany: #388–#394 • Sierpień–Wrzesień 1725</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 64. Postrzelenie wołu, zerwane zaręczyny i wosk św. Antoniego (skany #395–#400)</h4>
          <p>Sprawa o postrzelenie wołu przez Starowskiego, rabunek na arendarzu Moszku Szmulowiczu, proces o zerwane zaręczyny Koszykowicza oraz spór cechowy o wosk do ołtarza św. Antoniego.</p>
          <div class="meta">Skany: #395–#400 • Wrzesień–Październik 1725</div>
        </article>'''"""

old_card_anchor = "        </article>'''\nmain_data_json"
assert old_card_anchor in src, "Nie znaleziono kotwicy końca kart analitycznych"
src = src.replace(old_card_anchor, new_cards + "\nmain_data_json", 1)

with open("generate_j26_html_part16_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Utworzono generate_j26_html_part16_authentic.py")
