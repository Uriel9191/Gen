#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Tworzy generate_j27_html_part5_authentic.py na bazie generate_j27_html_part4_authentic.py
z Rozdziałami XVII-XX oraz Kartami 17-20 dla Partii 5 (skany 101-125).
"""

with open("generate_j27_html_part4_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

replacements = [
    ("main_data_j27_part4.json", "main_data_j27_part5.json"),
    ("gen_data_j27_part4.json", "gen_data_j27_part5.json"),
    ("Partie 1–4 (skany 1–100 z 157)", "Partie 1–5 (skany 1–125 z 157)"),
    (
        "Partie 1–4: skany 1–100 z 157 (metryki, okładka, fol. 1r–49r) • AP Lublin",
        "Partie 1–5: skany 1–125 z 157 (metryki, okładka, fol. 1r–61v) • AP Lublin",
    ),
    ("Rozdziały I–XVI", "Rozdziały I–XX"),
    ("Karty 1–16", "Karty 1–20"),
    ("16 kart analitycznych • 16 rozdziałów syntezy", "20 kart analitycznych • 20 rozdziałów syntezy"),
]

for old, new in replacements:
    assert old in src, f"Nie znaleziono kotwicy: {old}"
    src = src.replace(old, new)

chapters_17_20 = """
        <article id="rozdzial-17" class="chapter-card">
            <div class="chapter-header"><span class="chapter-num">Rozdział XVII</span><h3>Wielkie rozliczenie 2230 zł oraz majowe spory sąsiedzkie (#101–#106)</h3></div>
            <p>Na początku maja 1701 r. (fol. 49v–52r) Wojciech Grzymałowski i Katarzyna Nowacka kwitują arendarza Herszka z ogromnej sumy 2230 zł pod zakładem 400 grzywien. Równolegle sąd bada gwałtowną bójkę w chałupie rzeźnika Jana Strawińskiego z Szymonem Zdebą i jego żoną Agnieszką, zakończoną obdukcją rannej w izbie szpitalnej przez ławnika Stefana Cieszkowica i pisarza Adama Chmielowicza.</p>
        </article>
        <article id="rozdzial-18" class="chapter-card">
            <div class="chapter-header"><span class="chapter-num">Rozdział XVIII</span><h3>Jarmarczne bójki i konflikty graniczne w maju 1701 r. (#107–#117)</h3></div>
            <p>Akta z okresu Zielonych Świątek i św. Trójcy 1701 r. dokumentują liczne obdukcje i inkwizycje: porąbanie szablą Wojciecha Anczarka z Wilkołaza przez Chmiela, pobicie Antoniego Jagiełki przez Augustyna Pielaszkowicza koło Kopanin, bójkę rynkową o bochenek chleba między Krystyną i Anną Lenartkami a Zofią Zdebową oraz spór graniczny Tomasza Zdebika z Andrzejem Pankiem.</p>
        </article>
        <article id="rozdzial-19" class="chapter-card">
            <div class="chapter-header"><span class="chapter-num">Rozdział XIX</span><h3>Obrót ziemią na Podlesiu i zgorszenie w kościele (#118–#121)</h3></div>
            <p>Pod koniec maja i na początku czerwca 1701 r. Maciej Kłopot sprzedaje część roli Kłopotowskiej siostrze Annie i Janowi Młynarczykowi za 33 zł, a sąd umarza sprawę kłótni podczas kazania w kościele między Stanisławem Dudkiem a Janem Rycerskim. Wpisy odnotowują także rozliczenie Jana Smółki z Tomaszem Nowaczkiem za 7 korcy pszenicy oraz sprawę Żyda Borucha o spust wódki.</p>
        </article>
        <article id="rozdzial-20" class="chapter-card">
            <div class="chapter-header"><span class="chapter-num">Rozdział XX</span><h3>Przysięga na Rodał w bożnicy i czerwcowe kontrakty (#122–#125)</h3></div>
            <p>Wyjątkowy akt z 17 VI 1701 r. (fol. 60r) opisuje uroczystą przysięgę arendarza Pinchasa Dawidowicza na Rodał (Torę) w Bożnicy Kraśnickiej w obecności urzędników miejskich i szkolnika Hersza Lewkowica na żądanie rzeźnika Jacka Macały. W kolejnych wpisach Maryna Starobratowa dzierżawi rolę Pawłowi Rymarczykowi na Zarzeczu, a Jadwiga Mazurkowa z synami sprzedaje grunt Augustynowi Kłopotowi na Podlesiu za 57 zł.</p>
        </article>"""

anchor_ch = "        </article>'''\n\nanalytics_html"
assert anchor_ch in src, "Nie znaleziono kotwicy rozdziałów!"
src = src.replace(anchor_ch, "        </article>" + chapters_17_20 + "'''\n\nanalytics_html")

cards_17_20 = """
            <div class="analytics-card">
                <span class="analytics-kicker">Karta 17 • Wielkie kwitacje i szpital</span>
                <h4>Kwitacja 2230 zł i obdukcja w szpitalu (#101–#106)</h4>
                <p>Zamknięcie wieloletnich rozliczeń Grzymałowskiego i Nowackiej z arendarzem Herszkiem (2230 zł) oraz wizja pobitej Agnieszki Zdebowej w izbie szpitalnej.</p>
            </div>
            <div class="analytics-card">
                <span class="analytics-kicker">Karta 18 • Życie codzienne jarmarków</span>
                <h4>Szabla na jarmarku i spór o bochenek (#107–#117)</h4>
                <p>Świadkowie zeznają o porąbaniu W. Anczarka z Wilkołaza i kłótni Zdebowej z Lenartkami o bochenek chleba na rynku pod domem Barankowicza.</p>
            </div>
            <div class="analytics-card">
                <span class="analytics-kicker">Karta 19 • Dyscyplina i grunty</span>
                <h4>Kłótnia w kościele i rola Kłopotowska (#118–#121)</h4>
                <p>Zapis sprzedaży roli Kłopotowskiej ku granicy Budzynia (33 zł) oraz wyrok w sprawie gorszącej kłótni podczas kazania w bractwie kościelnym.</p>
            </div>
            <div class="analytics-card">
                <span class="analytics-kicker">Karta 20 • Kultura prawna i Żydzi</span>
                <h4>Przysięga na Rodał w Bożnicy Kraśnickiej (#122–#125)</h4>
                <p>Szczegółowy protokół przysięgi Pinchasa Dawidowicza w synagodze wobec ławnika S. Cieszkowica, pisarza A. M. Chmielowicza i szkolnika H. Lewkowica.</p>
            </div>"""

anchor_cards = "        </div>'''\nmain_data_json"
assert anchor_cards in src, "Nie znaleziono kotwicy kart analitycznych!"
src = src.replace(anchor_cards, cards_17_20 + "\n        </div>'''\nmain_data_json")

with open("generate_j27_html_part5_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("OK: Wygenerowano generate_j27_html_part5_authentic.py")
