from pathlib import Path

src_path = Path("/home/ubuntu/workspace/Gen/generate_j26_html_part28_authentic.py")
dst_path = Path("/home/ubuntu/workspace/Gen/generate_j26_html_part29_authentic.py")

text = src_path.read_text(encoding="utf-8")

replacements = [
    ("main_data_j26_part28.json", "main_data_j26_part29.json"),
    ("gen_data_j26_part28.json", "gen_data_j26_part29.json"),
    ("Partie 1–28 (skany 1–700 z 835)", "Partie 1–29 (skany 1–725 z 835)"),
    (
        "Partie 1–28: skany 1–700 z 835 (metryki, okładka, fol. 1r–343r) • AP Lublin",
        "Partie 1–29: skany 1–725 z 835 (metryki, okładka, fol. 1r–355r) • AP Lublin",
    ),
    ("Rozdziały I–CXII", "Rozdziały I–CXVI"),
    ("Karty 1–112", "Karty 1–116"),
    (
        "112 kart analitycznych • 112 rozdziałów syntezy",
        "116 kart analitycznych • 116 rozdziałów syntezy",
    ),
]

for old, new in replacements:
    assert old in text, f"Brak kotwicy: {old}"
    text = text.replace(old, new)

new_chapters = """        </article>
        <article id="rozdzial-113" class="chapter-card">
          <h3>Rozdział CXIII. Letnie spory 1733 r. i uniwersał Ordynata Zamoyskiego o hamerni w Sopocie (#701–#707)</h3>
          <p>Pierwsza część Partii 29 (<code>fol. 343v–346v</code>) domyka wstawioną składkę z lata 1733 r. Wpisano tu zeznania i wyrok w sprawie skaleczenia źrebca przez Józefa Zdyba (18 zł odszkodowania dla Franciszka Jazdzyka, #701), wizję kopaniny i zagrodzonej ścieżki po wodę do rzeki między Kazimierzem Tokarczykiem a Wojciechem Tokarzem (#702–#704), taksę zabitej świni Młynarki Grzebiennej przez Żydówkę Zaruchową pod Bramą Lubelską (10 zł, #704) oraz obdukcje Błażeja Ziarna ze Stróży i chłopca Bartosza Rzadkowskiego (#705–#706).</p>
          <p>Wyjątkową rangę ustrojowo-gospodarczą ma wpisana na <code>fol. 346v</code> (#707) kopia uniwersału Michała Zdzisława Zamoyskiego, Ordynata Zamoyskiego i wojewody smoleńskiego (danego w Zamku Zamojskim 24 czerwca 1733 r. za podpisem Karola Szariusza Gomolińskiego), który zakazywał mieszczanom i arendarzom dóbr ordynackich wożenia miedzi i kotłów do obcych hamerni pod rygorem konfiskaty na rzecz arendarza hamerni ordynackiej w Sopocie.</p>
        </article>
        <article id="rozdzial-114" class="chapter-card">
          <h3>Rozdział CXIV. Testamenty rodzinne, podziały majątkowe i wyderkaf przeora w 1734 r. (#708–#715)</h3>
          <p>Od karty <code>fol. 347r</code> (#708) wolumin przechodzi bezpośrednio z lipca 1733 r. do kwietnia 1734 r. (<em>post Festa Solennia Resurrectionis Christi 1734</em>). Dominują obszerne akty spadkowe i komplanacje: ugoda synów Tomasza Zdyba (Bartosz, Marcin, Józef, Jakub) o półłanek, olejarnię i stodołę za 80 zł (#708–#709), rozbudowana ugoda o niwkę Kępińską i ogród Macalowski z udziałem Adamowej Głowackiej i Jana Jazdzyka (#709–#710), kwitacja Katarzyny Kępionki na Zarzeczu (#711) oraz bardzo szczegółowy testament Bartosza Mendali i Katarzyny Ratajówny z Blinowa (#711–#713, 200 zł posagu, 50 zł dla wnuczki Katarzyny Ubaldzionki, podział ćwierci i zastrzeżenie podatków 1734 r.).</p>
          <p>Ponadto na #714–#715 odnotowano wyrok o grunt na Stawisku nadany konsensem ekonoma generalnego Samuela Wierzbowskiego oraz ugodę burmistrza Szymona Marszałka z przeorem konwentu kraśnickiego ks. Józefem Pałkowskim w sprawie wyderkafu od pierścionka zapisanego przez Kacpra Frankiewicza dla Matki Bożej Różańcowej.</p>
        </article>
        <article id="rozdzial-115" class="chapter-card">
          <h3>Rozdział CXV. Konflikty cechowe tkaczy i szewców oraz obrót nieruchomościami latem 1734 r. (#715–#721)</h3>
          <p>Majowo-lipcowe sesje 1734 r. (<code>fol. 350v–353v</code>) przynoszą gwałtowne spory wewnątrzcechowe i sąsiedzkie: najście i obelgi Maryasza Frugi wobec rodziny Jana Chodziejowskiego w jarmark św. Serwacego (#715–#716), awanturę podczas robienia świec między braćmi Latoszowiczami a cechmistrzem tkackim Janem Morelem (skazanym na 11 grzywien i tydzień więzienia na skarbnicy oraz upomnienie o wybór nowego cechmistrza, #717–#719), a także bójkę cechmistrza szewskiego Michała Grymuzy i Antoniego Szulcińskiego z Wojciechem Poskowiczem (#719–#720).</p>
          <p>W aktach majątkowych odnotowano dekret o zamianę ogrodu (40 zł) za zrujnowaną chałupę (50 zł) między Benedyktem Strzałkowskim a pisarzem Andrzejem Sadowskim (#718), dwie powiązane intromisje zamiany ćwierci pola Tyrawskiej na chałupę Pankowską za 80 zł między Andrzejem Sadowskim z Heleną Tyrawczanką a młynarzem Stanisławem Wilczyńskim (#720–#721) oraz sprawę Lachmana Słomowicza i Resi Senderówny przeciw Jędrzejowi Jankowiczowi o rzeczy zaginione z komory (#721–#722).</p>
        </article>
        <article id="rozdzial-116" class="chapter-card">
          <h3>Rozdział CXVI. Dublet mikrofilmowy fol. 354v, spory sąsiedzkie i wyrok kontumacyjny na młynarza (#722–#725)</h3>
          <p>Ostatnia część Partii 29 (<code>fol. 354r–355r</code>) dokumentuje wzajemne obdukcje z bójki Jana Fissiera kotlarza z Kazimierzową Pilaszkiewiczową (#722), rezygnację Kazimierza Stachowicza z chałupy po bracie Marcinie na rzecz Antoniego Szulcińskiego (#722–#723), brutalne pobicie wdowy Adamowej Głowackiej przez Kazimierza Tokarczyka o gruszki na polu (#723) oraz wizję słabego dziecięcia Antoniego Latoszowicza uderzonego kłębkami konopnymi w kołyskę przez młynarza Stanisława Wilka, skazanego następnie kontumacyjnie (#723, #725).</p>
          <p>Kodykologicznie i archiwalnie istotnym faktem jest identyfikacja skanu #724 jako klatki podwójnej — dokładnego dubletu mikrofilmowego karty <code>fol. 354v</code> sfotografowanej wcześniej jako skan #723.</p>
        </article>'''

analytics_html"""

anchor_chapters = "        </article>'''\n\nanalytics_html"
assert anchor_chapters in text, "Brak kotwicy rozdziałów"
text = text.replace(anchor_chapters, new_chapters, 1)

new_cards = """        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 113. Uniwersał Ordynata Michała Zdzisława Zamoyskiego o monopolu hamerni w Sopocie (#707)</h3>
            <span class="badge">Gospodarka i prawo ordynackie</span>
          </div>
          <p>Na <code>fol. 346v</code> (#707) wpisano kopię uniwersału Ordynata Zamoyskiego z 24 czerwca 1733 r., zakazującego mieszkańcom miast ordynackich i arendarzom wiejskim wożenia miedzi i kotłów do obcych hamerni pod groźbą ich konfiskaty na rzecz arendarza hamerni ordynackiej w Sopocie.</p>
          <p><strong>Znaczenie badawcze:</strong> Dokument ilustruje praktyczne egzekwowanie monopolu przemysłowego Ordynacji Zamojskiej w handlu i naprawie miedzi na terenie Kraśnika.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 114. Testament Bartosza Mendali i Katarzyny Ratajówny z Blinowa oraz opieka na starość (#711–#713)</h3>
            <span class="badge">Rodzina i spadkobranie</span>
          </div>
          <p>Trzystronicowy zapis testamentowy Bartosza Mendali i Katarzyny Ratajówny z Blinowa (<code>fol. 348v–349v</code>) szczegółowo reguluje podział dwóch ćwierci roli między syna Stanisława i córkę z zięciem, zabezpiecza 50 zł dla wnuczki Katarzyny Ubaldzionki (z 200 zł wniesionego posagu), określa wymiar zagonów i orania na utrzymanie sędziwych rodziców oraz kwestię spłaty podatków za 1734 rok.</p>
          <p><strong>Wartość źródłowa:</strong> Jest to wzorcowy przykład mieszczańsko-kmiecej umowy dożywocia i zabezpieczenia sierot w realiach Kraśnika.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 115. Wyrok w cechu tkackim na Jana Morela i zamiana nieruchomości za 80 zł (#717–#721)</h3>
            <span class="badge">Cechy i obrót ziemią</span>
          </div>
          <p>Dekret z czerwca 1734 r. (#719) skazał cechmistrza tkackiego Jana Morela za pobicie i znieważenie braci Latoszowiczów podczas robienia świec na łącznie 11 grzywien kary, tydzień więzienia na skarbnicy oraz zalecenie wyboru nowego cechmistrza. Równolegle na #720–#721 sfinalizowano równoczesną zamianę ćwierci pola Tyrawskiej na chałupę Pankowską (po 80 zł) między pisarzem Andrzejem Sadowskim a młynarzem Stanisławem Wilczyńskim.</p>
          <p><strong>Znaczenie badawcze:</strong> Akty pokazują mechanizm odpowiedzialności dyscyplinarnej starszych cechowych oraz złożone transakcje zamienne na rynku nieruchomości.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 116. Identyfikacja dubletu mikrofilmowego fol. 354v (#723 / #724) oraz konsens ekonoma (#714, #723–#724)</h3>
            <span class="badge">Kodykologia</span>
          </div>
          <p>W Partii 29 zidentyfikowano kolejną klatkę podwójną mikrofilmu: skany #723 oraz #724 przedstawiają tę samą kartę <code>fol. 354v</code> (intromisja Szulcińskiego, pobicie Adamowej Głowackiej, wizja dziecka Latoszowicza). Na uwagę zasługuje także wyrok z #714 potwierdzający nadrzędność konsensu ekonoma generalnego Samuela Wierzbowskiego nad działaniami sądu miejskiego.</p>
          <p><strong>Uwaga archiwalna:</strong> Zachowanie obu numerów skanów w bazie przy czytelnym oznaczeniu dubletu zapewnia 100% zgodność z numeracją portalu Szukaj w Archiwach.</p>
        </article>'''
main_data_json"""

anchor_cards = "        </article>'''\nmain_data_json"
assert anchor_cards in text, "Brak kotwicy kart analitycznych"
text = text.replace(anchor_cards, new_cards, 1)

dst_path.write_text(text, encoding="utf-8")
print("Wygenerowano generate_j26_html_part29_authentic.py")
