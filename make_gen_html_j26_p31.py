from pathlib import Path

src = Path("/home/ubuntu/workspace/Gen/generate_j26_html_part30_authentic.py").read_text(encoding="utf-8")

replacements = [
    ("main_data_j26_part30.json", "main_data_j26_part31.json"),
    ("gen_data_j26_part30.json", "gen_data_j26_part31.json"),
    ("Partie 1–30 (skany 1–750 z 835)", "Partie 1–31 (skany 1–775 z 835)"),
    (
        "Partie 1–30: skany 1–750 z 835 (metryki, okładka, fol. 1r–367v) • AP Lublin",
        "Partie 1–31: skany 1–775 z 835 (metryki, okładka, fol. 1r–380r) • AP Lublin",
    ),
    ("Rozdziały I–CXX", "Rozdziały I–CXXIV"),
    ("Karty 1–120", "Karty 1–124"),
    ("120 kart analitycznych • 120 rozdziałów syntezy", "124 karty analityczne • 124 rozdziały syntezy"),
]

for old, new in replacements:
    assert old in src, f"Brak kotwicy: {old}"
    src = src.replace(old, new)

chapters_p31 = '''
        <article id="rozdzial-121" class="chapter-card">
          <h3>Rozdział CXXI. Wklejka z 1732 r., powrót do jesieni 1736 r. oraz wielka transakcja przy ul. Lubelskiej (#751–#757)</h3>
                <p>Partię otwiera wszyta karta z <strong>1732 r.</strong> (<em>Feria Quinta ante Dominicam Laetare Proxima</em>, #751–#752): kwitacja Jana Fijałkowicza dla burmistrza Szymona Szankiewicza z odbioru 20 zł za niwkę Piasecką, inkwizycja Augustyna Piotrowczyka, intromisja połowy niwki Szlacheckiej Stanisławowi Myśliwcowi (50 zł) oraz podział majątku Adamowej Wilczyńskiej między synów Wojciecha i Antoniego oraz córki.</p>
                <p>Od #753 (fol. 369r) księga wraca do <strong>października 1736 r.</strong>: dekret Krzysztofowej Barankowiczowej przeciw Janowej Garczyńskiej (2 zł 24 gr), skarga Jana Jajczyka o 11 zł dla cyrulika oraz śledztwo po śladach butów z podkówkami i trzewików o kradzież żelaz płużnych Stanisława Swiechowskiego i 3 ćwierci żyta Łukasza Wójcika w domu Pawła Kudrela (#754–#755). W kolejnych wpisach zapisano dekret Berka Markowicza przeciw Benedyktowi Strzałkowskiemu (2 talary bite = 16 zł), intromisję chałupy Katarzyny Boroniówny pod Sadem Szpitalnym Maciejowi Frudze za 75 zł (#756) oraz sprzedaż domostwa przy ul. Lubelskiej Zelmana Herckowicza Majerowi Eliaszowiczowi za 500 zł i 381 zł 15 gr przejętych długów (łącznie 881 zł 15 gr, #757).</p>
        </article>

        <article id="rozdzial-122" class="chapter-card">
          <h3>Rozdział CXXII. Pożar miasta, sprawa kradzionej krowy i podwody żołnierskie (XI–XII 1736, #758–#762)</h3>
                <p>Zapisy listopadowe i grudniowe 1736 r. przynoszą zeznania świadków i dekrety w sprawie Ozyi Moszkowicza przeciw Janowi Cwiece o stolik zabrany <em>pod czas palenia się Miasta</em> oraz o parę kół okutych (#758, #760–#761; z apelacją Cwieki do ekonoma generalnego Samuela Wierzbowskiego, miecznika żytomierskiego). Równolegle sąd rozstrzygnął proces Zelmana Jelenkowicza przeciw Kazimierzowi Pilaszkiewiczowi i Tomaszowi Ptasikowiczowi o kradzioną krowę: wyrok na 46 zł 12 gr, chłostę i 1/4 kamienia łoju do kaplicy Różańcowej zabezpieczono posesją połowy niwki Pilaszkiewiczowskiej (#758–#760).</p>
                <p>W tej części widnieją także proces Adamowej Wilczyńskiej przeciw Kazimierzowi Słomkowskiemu o wóz i osie zabrane podczas podwód żołnierskich (#760), rejestracja apelacji żydowskiej do pana ekonoma (#761) oraz spory kredytowe Naftalego Lejzorowicza z Antonim Gajczykiem i Antonim Szulcińskim (#762).</p>
        </article>

        <article id="rozdzial-123" class="chapter-card">
          <h3>Rozdział CXXIII. Śmierć parobka Michała w mrozach i taksy zastawów końca 1736 r. (XII 1736, #763–#766)</h3>
                <p>W grupie grudniowych zapisów z 1736 r. rozpatrzono sprawę Jana Garczyńskiego z Krzysztofową Nowaczkową o kobyłę (#763–#764), dokonano taks zastawów (m.in. niebieskiego kontusza Michała Grymuzy za 13 zł u Zelmana Herckowicza oraz rzeczy u Majera Moszkowicza, #764) oraz dekretu między Zofią Szczepanową a Józefem Kozłowskim (#764–#765).</p>
                <p>Szczególnie dramatyczny charakter ma obdukcja zamarzniętego parobka <strong>Michała</strong> (służącego u Pawła Biegaja), przywiezionego i przywiązanego na saniach przed stodołą Krzysztofa Czelcia (#765–#766): urząd zapisał zeznania naocznych świadków (Tomasza Czeleja i Stanisława Pyzika) o obleczeniu ciała w koszulę i braku śladów przemocy poza odmrożeniem. Blok zamyka intromisja połowy niwki Łowczyckiej Szymonowi Bani z Budzynia za 90 zł (#766).</p>
        </article>

        <article id="rozdzial-124" class="chapter-card">
          <h3>Rozdział CXXIV. Otwarcie roku 1737, śmierć wójta, szajka kradzieży i proces o czary (#767–#775)</h3>
                <p>Na #767 (fol. 376r) widnieje uroczysty nagłówek <em>NOVUS ANNUS 1737mus</em>. Pierwsze akta nowego roku obejmują protestację cechmistrzów szewskich Adama Posoniackiego i Stanisława Kidackiego przeciw Piotrowi Poskowiczowi (#767–#768), nadanie opuszczonego ogródka za furtą miejską przy wzmiankowanym braku wójta (<em>in defectu naten Czas Wuyta Mieyskiego ktory umarł był</em>, #768) oraz proces szlachcica Andrzeja Błażejowskiego przeciw zbiegłemu parobkowi i wdowom o skradziony kanaczek (#768–#769).</p>
                <p>Dalsze karty dokumentują głośną sprawę kradzieży świń, grochu i warzyw — Maryasza Kępy oraz Dominika Młynarskiego i jego żony Maryanny przeciw Józefowi Godowskiemu, Adamowi Posoniakowi i Janowej Barankowiczowej, zakończoną dekretami na 22 zł i intromisją niwki Cwiklińskiej za Starym Zamczyskiem za 35 zł (#770–#773). Partię wieńczą wyrok o wyderkaf 100 zł z niwy Ptasińskiej między Grzegorzem i Antonim Pilaszkiewiczami (#773–#774), protestacja Berka Moszkowicza (#774–#775) oraz proces o zadanie czarostwa (<em>czarownica</em>) między wdową Adamową Poskowiczową a kotlarzem Janem Fissierem (#775).</p>
        </article>'''

cards_p31 = '''
        <div class="card">
            <div class="card-header"><span>Karta 121 • Skany #751–#757 (1732; X 1736)</span><span class="tag">Wklejka / Nieruchomości</span></div>
            <p><strong>Zakres:</strong> fol. 368r–371r. Wszyta karta z 1732 r. (kwitacja J. Fijałkowicza dla Sz. Szankiewicza na 20 zł, inkwizycja A. Piotrowczyka, intromisja S. Myśliwca za 50 zł, podział Adamowej Wilczyńskiej) oraz powrót do X 1736: śledztwo po śladach w domu P. Kudrela, intromisja chałupy M. Frudze za 75 zł i sprzedaż domu przy ul. Lubelskiej Majerowi Eliaszowiczowi za 881 zł 15 gr.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 122 • Skany #758–#762 (XI–XII 1736)</span><span class="tag">Pożar / Kryminał</span></div>
            <p><strong>Zakres:</strong> fol. 371v–373v. Sprawa Ozyi Moszkowicza przeciw Janowi Cwiece o stolik zabrany podczas pożaru miasta i koła (apelacja do S. Wierzbowskiego); wyrok Z. Jelenkowicza przeciw K. Pilaszkiewiczowi i T. Ptasikowiczowi o krowę (46 zł 12 gr, 1/4 kamienia łoju do kaplicy Różańcowej); spór o podwody żołnierskie (Adamowa Wilczyńska vs K. Słomkowski).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 123 • Skany #763–#766 (XII 1736)</span><span class="tag">Obdukcja / Taksy</span></div>
            <p><strong>Zakres:</strong> fol. 374r–375v. Procesy o kobyłę (J. Garczyński vs K. Nowaczkowa), taksy zastawów (m.in. niebieski kontusz M. Grymuzy za 13 zł), oględziny zamarzniętego parobka Michała (od Pawła Biegaja) przywiązanego na saniach przed stodołą K. Czelcia oraz intromisja połowy niwki Łowczyckiej Szymonowi Bani z Budzynia za 90 zł.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 124 • Skany #767–#775 (I–II 1737)</span><span class="tag">Rok 1737 / Proces o czary</span></div>
            <p><strong>Zakres:</strong> fol. 376r–380r. Nagłówek <em>NOVUS ANNUS 1737mus</em> (#767); protestacja cechu szewskiego; wzmianka o śmierci wójta (#768); sprawa szlachcica A. Błażejowskiego o kanaczek; szajka kradzieży świń i intromisja niwki Cwiklińskiej (35 zł, #770–#773); dekret o wyderkaf z niwy Ptasińskiej (100 zł, #773–#774) oraz proces o zadanie czarostwa między Adamową Poskowiczową a kotlarzem Janem Fissierem (#775).</p>
        </div>'''

anchor_chap = "        </article>'''\n\nanalytics_html"
assert anchor_chap in src, "Brak kotwicy rozdziałów"
src = src.replace(anchor_chap, chapters_p31 + "\n" + anchor_chap, 1)

anchor_cards = "        </article>'''\nmain_data_json"
assert anchor_cards in src, "Brak kotwicy kart"
src = src.replace(anchor_cards, cards_p31 + "\n" + anchor_cards, 1)

Path("/home/ubuntu/workspace/Gen/generate_j26_html_part31_authentic.py").write_text(src, encoding="utf-8")
print("Zapisano generate_j26_html_part31_authentic.py")
