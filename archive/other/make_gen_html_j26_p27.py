from pathlib import Path

src_path = Path("/home/ubuntu/workspace/Gen/generate_j26_html_part26_authentic.py")
dst_path = Path("/home/ubuntu/workspace/Gen/generate_j26_html_part27_authentic.py")

text = src_path.read_text(encoding="utf-8")

replacements = [
    ("main_data_j26_part26.json", "main_data_j26_part27.json"),
    ("gen_data_j26_part26.json", "gen_data_j26_part27.json"),
    ("Partie 1–26 (skany 1–650 z 835)", "Partie 1–27 (skany 1–675 z 835)"),
    (
        "Partie 1–26: skany 1–650 z 835 (metryki, okładka, fol. 1r–318r) • AP Lublin",
        "Partie 1–27: skany 1–675 z 835 (metryki, okładka, fol. 1r–330v) • AP Lublin",
    ),
    ("Rozdziały I–CIV", "Rozdziały I–CVIII"),
    ("Karty 1–104", "Karty 1–108"),
    (
        "104 karty analityczne • 104 rozdziały syntezy",
        "108 kart analitycznych • 108 rozdziałów syntezy",
    ),
]

for old, new in replacements:
    assert old in text, f"Brak kotwicy: {old}"
    text = text.replace(old, new)

new_chapters = """        </article>
        <article id="rozdzial-105" class="chapter-card">
          <h3>Rozdział CV. Spory w cechu szewskim, proces burmistrza Zdybiowicza i młyny w 1734 r. (#651–#657)</h3>
          <p>Otwarcie Partii 27 (<code>fol. 318v–321v</code>) zamyka rozrachunki cechu szewskiego z 1734 r. (#651) oraz dokumentuje ostre konflikty wewnątrzcechowe i miejskie. W marcu 1734 r. doszło do bójki u cechmistrza Mikołaja Okunia o 20 zł superaty cechu szewskiego z udziałem Kazimierza i Sebastyana Stachowiczów oraz Michała Grymuzy (#655–#657), zakończonej apelacją Okunia do Trybunału Zamojskiego (#657).</p>
          <p>Równocześnie w procesie przed sądem wójtowsko-ławniczym i złożonym (#652–#654) Sebastyan Bartoszek został skazany za publiczne znieważenie burmistrza Andrzeja Zdybiowicza na gospodzie na łącznie 10 grzywien (po 2 dla kaplicy Matki Bożej Różańcowej, dworu, aktora, strony i sądu), tydzień więzienia i przeprosiny. W 1734 r. odnotowano też zeznania o wywozie zboża ze młyna i fasowaniu skropionej pszenicy Rubinkowego Syna z udziałem organisty Ignacego Stefanowskiego (#651–#652).</p>
        </article>
        <article id="rozdzial-106" class="chapter-card">
          <h3>Rozdział CVI. Przeskok chronologiczny 1734 → 1736, inwentarz chałupy i taksy zboża (#657–#665)</h3>
          <p>Na karcie <code>fol. 321v</code> (#657) księga przeskakuje bezpośrednio z sesji 1734 r. do Nowego Roku 1736 r. (<em>Feria Sexta ante Dominicam Novi Anni Proxima 1736</em>). Zima i wiosna 1736 r. przynoszą bogaty zestaw spraw majątkowych i gospodarczych: wyroki o długi i skóry (Jakub Gorajski vs. Szymon Dudek na 18 zł, Izrael Sruga vs. Piotr Poskowicz, Tomasz Giziński i Agnieszka Stachowiczowa vs. Antoni Szulciński), a także intromisje niwki Kopcowskiej na Podlesiu za 100 zł (#659) i połowy niwki Fokowskiej za 85 zł (#662).</p>
          <p>Wyjątkową wartość dla historii kultury materialnej ma szczegółowy inwentarz chałupy zmarłych Pawła Chrzanowskiego i Reiny Koziolanki oddanej Wojciechowi Wilczyńskiemu (#660: drzwi na biegunie drewnianym z wrzeciądzem, kuchenka, komora, piec kaflowy i chlebowy, szybki w oknach). Na #661 i #665 wpisano oficjalne notowania cen zboża miary lubelskiej na targu śródpostnym i świątecznym 1736 r. (pszenica ozima od 12 do 15 zł, żyto 10 zł).</p>
        </article>
        <article id="rozdzial-107" class="chapter-card">
          <h3>Rozdział CVII. Procesy o kradzieże, sygnatura hebrajska syndyka i spory rzemieślnicze wiosny 1736 r. (#662–#669)</h3>
          <p>Wiosenne i wczesnoletnie sesje 1736 r. (<code>fol. 324r–327v</code>) ujawniają szerokie tło społeczne przestępczości i obrotu zastawami: chłopiec Wojciech Chrzanowski alias Planeta z Wilkołaza zeznał pod karą rózg o kradzieżach ojca w Wiśniarni, Urzędowie i Bychawie (#662–#663), a zrabowane żupany srebrnohaftkowe i tales taksowano i oddano pod dozór Majera Sendyka synagogi kraśnickiej, który pokwitował odbiór własnoręcznym podpisem hebrajskim (#663–#664).</p>
          <p>Odnotowano również protestację sługi proboszcza Franciszka Kwaterowskiego przeciw Maciejowi Latoszowiczowi o pomówienie podstarościego Samuela Sowińskiego o sprzedaż księżego zboża Żydom (#664–#665), taksę spódnicy karmazynowej u Lejbusia Boruchowicza przez krawca Wulfa Jaskowicza (#666), wyrok o zabicie skradzionego przez wojska moskiewskie wołu w domu Wojciecha Grząbki (#666–#667) oraz sprawę kotlarza Jana Fissiera przeciw Benedyktowi Strzałkowskiemu o 4 sery (#668–#669).</p>
        </article>
        <article id="rozdzial-108" class="chapter-card">
          <h3>Rozdział CVIII. Elekcja w cechu szewskim, wyderkaf Bractwa Różańcowego i obrót posesjami żydowskimi latem 1736 r. (#669–#675)</h3>
          <p>Latem 1736 r. (<code>fol. 327v–330v</code>) nastąpiła zmiana władz w cechu szewskim: na żądanie ustępujących cechmistrzów Mikołaja Okunia i Stanisława Kidackiego obrano starszym cechmistrzem Adama Posoniackiego (#669–#670), co nie przerwało jednak ostrego sporu Kidackiego z Okuniem (#670–#671). W obrocie nieruchomościami żydowskimi odnotowano sprzedaż placu Czostkowiczowskiego blisko Bramy Lubelskiej przez Maryankę Szymonową wdowę za 240 zł Mośkowi Eliaszowiczowi i Hodyśce Wulwównie (#671) oraz sprzedaż domku ku Baszcie Babiej przez Mośka Jakubowicza i Słomę Markowi Izakowiczowi za 200 zł (#674).</p>
          <p>Ważnym dokumentem brackim jest protestacja Jakuba Kozaka z Urzędowa o 90 zł wyderkafu Bractwa Różańca Świętego zapisanego na domu Herszka Moszkowicza (#673), uzupełniona taksą szat zmarłej Marcinowej Stachowiczowej u Szapsy Lewkowicza (#672–#673). Ostatnie karty (#672, #674–#675) dokumentują wizje szkód rolnych (wieprzak, pszenica, proso) oraz gwałtowną bójkę między Kazimierzową Tokarczykową a Jakubową Młynarką Grzebienną.</p>
        </article>'''

analytics_html"""

anchor_chapters = "        </article>'''\n\nanalytics_html"
assert anchor_chapters in text, "Brak kotwicy rozdziałów"
text = text.replace(anchor_chapters, new_chapters, 1)

new_cards = """        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 105. Przeskok chronologiczny 1734 → 1736 i notowania cen zboża (#657, #661, #665, #667)</h3>
            <span class="badge">Gospodarka i chronologia</span>
          </div>
          <p>Na <code>fol. 321v</code> (#657) księga przechodzi z 1734 r. bezpośrednio do stycznia 1736 r., pomijając rok 1735. W 1736 r. wpisano trzy pełne taksy cen zboża miary lubelskiej na targach kraśnickich: śródpostnym (#661), świątecznym (#665) i świętojańskim (#667), pokazujące sezonowy wzrost ceny pszenicy ozimej z 12 zł na 15 zł i 18 zł za korzec.</p>
          <p><strong>Znaczenie badawcze:</strong> Ciąg notowań rynkowych pozwala dokładnie śledzić wahania cen zbóż w Kraśniku w pierwszej połowie 1736 roku.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 106. Architektura i wyposażenie chałupy mieszczańskiej w inwentarzu z 1736 r. (#660)</h3>
            <span class="badge">Kultura materialna</span>
          </div>
          <p>Inwentarz chałupy zmarłych Pawła Chrzanowskiego i Reiny Koziolanki na <code>fol. 323r</code> (#660) opisuje detalicznie konstrukcję budynku: drzwi wejściowe na biegunie drewnianym z klamką, kuchenkę w sieni, komorę z wrzeciądzem żelaznym i dwoma skoblami, dwoje drzwi na ogródek, dwa piece w izbie (kaflowy i chlebowy z kominem) oraz okna z określonymi szybami.</p>
          <p><strong>Wartość źródłowa:</strong> Zapis daje rzadki, techniczny wgląd w standard budownictwa mieszkaniowego przedmieść i miasta w XVIII w.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 107. Podpis hebrajski syndyka synagogi oraz taksy zastawów żydowskich (#664, #666, #672–#673)</h3>
            <span class="badge">Gmina żydowska i prawo</span>
          </div>
          <p>Na <code>fol. 325r</code> (#664) odbiór rzeczy zrabowanych i taksowanych (żupany z 26 parami srebrnych haftek, tales) poświadczył własnoręcznym podpisem hebrajskim Majer Sendyk synagogi kraśnickiej. W 1736 r. odnotowano też taksę zastawionej spódnicy karmazynowej u Lejbusia Boruchowicza przez krawca Wulfa Jaskowicza (#666) oraz szat zmarłej Marcinowej Stachowiczowej u Szapsy Lewkowicza (#672–#673).</p>
          <p><strong>Znaczenie badawcze:</strong> Dokumenty te pokazują formalny udział starszych i syndyków kahalnych w procedurach dowodowych i kredytowych sądu miejskiego.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 108. Obraza burmistrza, bójki w cechu szewskim i ślad obecności wojsk moskiewskich (#653–#657, #666–#670)</h3>
            <span class="badge">Ustrój i społeczeństwo</span>
          </div>
          <p>Wyrok przeciw Sebastyanowi Bartoszkowi za znieważenie burmistrza Andrzeja Zdybiowicza (#654) nałożył po 2 grzywny m.in. na kaplicę Matki Bożej Różańcowej i dwór, podkreślając, że konfuzja burmistrza jest konfuzją całego sądu. W sprawie Łukasza Wójcika z Wojciechem Grząbką (#666–#667) utrwalono wzmiankę o wojskach moskiewskich (<em>«ktorego Moskwa w pozwanego domu zabili»</em>), a w lipcu 1736 r. wybrano Adama Posoniackiego nowym starszym cechmistrzem szewskim (#669–#670).</p>
          <p><strong>Wartość źródłowa:</strong> Zestaw aktów łączy lokalną politykę cechową z realiami przemarszów wojskowych doby wojny o sukcesję polską.</p>
        </article>'''
main_data_json"""

anchor_cards = "        </article>'''\nmain_data_json"
assert anchor_cards in text, "Brak kotwicy kart analitycznych"
text = text.replace(anchor_cards, new_cards, 1)

dst_path.write_text(text, encoding="utf-8")
print("Wygenerowano generate_j26_html_part27_authentic.py")
