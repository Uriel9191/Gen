with open("generate_j23_html_part12_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

replacements = [
    ("main_data_j23_part12.json", "main_data_j23_part13.json"),
    ("gen_data_j23_part12.json", "gen_data_j23_part13.json"),
    ("Partie 1–12 (skany 1–300 z 360)", "Partie 1–13 (skany 1–325 z 360)"),
    ("Partie 1–12: skany 1–300 z 360 (fol. 1r–151r + metryki) • AP Lublin", "Partie 1–13: skany 1–325 z 360 (fol. 1r–163r + metryki) • AP Lublin"),
    ("Rozdziały I–XLVIII", "Rozdziały I–LII"),
    ("Karty 1–48", "Karty 1–52"),
    ("48 kart analitycznych • 48 rozdziałów syntezy", "52 karty analityczne • 52 rozdziały syntezy"),
]

for old, new in replacements:
    assert old in src, f"Nie znaleziono ciągu: {old}"
    src = src.replace(old, new)

new_chapters = """        </article>
        <article class="synteza-card">
          <h3>XLIX. Karta tytułowa „Acta Fundorum Anni Dni 1675” i transakcje gruntowe (#304–#307)</h3>
          <p>Po rozprawie głównej przeciwko młynarzom ze Stróży w obecności namiestnika Macieja Młodowskiego (#301) i cesji Jajczyków na rzecz Bractwa Różańcowego (#302), na skanie #304 (fol. 153r) pojawia się kaligraficzna karta tytułowa <em>ACTA Fundorum Anni Dni 1675ti</em> — druga część składowa tytułu archiwalnego całej Jednostki 23. Pod datą 25 października 1675 r. Wielki Sąd Gajony (<em>Judicium magnum Bannitum</em>) pod przewodnictwem wójta Ubalda Janaszkowicza zaprotokołował trzy transakcje gruntowe: sprzedaż ćwierci roli na Zarzeczu przez Jana Wiącka Marcinowi Rymarczykowi za 45 złp (#305–#306), kwitację Jana Jasiewicza dla Sebastiana Dubaja z 70 złp za rolę Browarowską (#306–#307) oraz sprzedaż półtorej ćwierci roli na Piaskach przez opiekunów dzieci Wojciecha Sówki Janowi Smoszkowi za 200 złp (#307).</p>
        </article>
        <article class="synteza-card">
          <h3>L. Powrót do akt z 1678 r.: edykt Stefana Zamoyskiego i kontakty z Urzędowem (#308–#311)</h3>
          <p>Skany #308–#311 (fol. 155r–156v) przynoszą wpisy sądu wójtowskiego z maja–sierpnia 1678 r. Na szczególną uwagę zasługuje nagłówek edyktu dziedzica miasta Stefana Zamoyskiego, kasztelana halickiego, w sprawie rzeczy zrabowanych podczas pożaru Kraśnika (#309), a także protestacja mieszczan z Urzędowa Macieja Łopata i Franciszka Wanatowicza przeciwko braciom Kazimierzowi i Stanisławowi Pawełkom o pobicie (#310).</p>
        </article>
        <article class="synteza-card">
          <h3>LI. Przeskok do wiosny 1673 r.: kredyt na winnicy, klatka na Piaskach i dublet fol. 159r (#312–#319)</h3>
          <p>Od fol. 157r (#312–#325) księga cofa się do roku 1673. Wawrzyniec Zając zabezpiecza dług 100 złp u Żyda Moszka na domu i winnicy na Mieczysku z prawem palenia gorzałki (#312–#313), cenzor Benedykt Nowak protestuje przeciw rajcy Stanisławowi Nawrockiemu (#315), a Macab za niestawienie pasierba zostaje skazany na klatkę na Piaskach (#314). Wśród skanów zidentyfikowano dublet mikrofilmowy karty fol. 159r (#316 i #317) dokumentujący spór Pawła Różyńskiego z Tomaszem Paźkiewiczem oraz proces Bractwa Różańcowego o ogród po Rodzonku (#316–#319).</p>
        </article>
        <article class="synteza-card">
          <h3>LII. Rzeczyca, legat testamentowy na Konwent i frymark Żyda Lewka Barana (#320–#325)</h3>
          <p>Ostatnie karty tej partii (#320–#325) ukazują bójkę kraśniczan na cmentarzu w Rzeczycy (#320), spór Andrzeja Pieniążka z Piotrem Dzierukiem o najście z siekierą (#321), kwitację kanoników regularnych (O. Augustyna Domańskiego, Jana i Ignacego Marcinkowskich) dla Jakuba Smoczanowskiego z wypłaty 20 złp zapisu testamentowego Kaspra Rodzonka (#323) oraz barwną protestację z 4 grudnia 1673 r. Żyda Lewka Barana przeciw Jędrzejowi Zaborskiemu z Urzędowa o zerwanie frymarku konia z dopłatą 9 złp (#325).</p>
        </article>'''"""

old_chapters_end = "        </article>'''\n\nanalytics_html"
assert old_chapters_end in src, "Nie znaleziono końca rozdziałów syntezy"
src = src.replace(old_chapters_end, new_chapters + "\n\nanalytics_html", 1)

new_cards = """        </article>
        <article class="analytics-card">
          <h3>49. Odkrycie karty tytułowej „Acta Fundorum Anni Dni 1675ti” (#304–#307)</h3>
          <p>Skan #304 (fol. 153r) stanowi wewnętrzną kartę tytułową drugiej części składowej woluminu (<em>Acta Fundorum</em>) z protokołami Wielkiego Sądu Gajonego o obrocie ziemią na Zarzeczu (45 złp, 70 złp) i Piaskach (200 złp).</p>
        </article>
        <article class="analytics-card">
          <h3>50. Edykt kasztelana halickiego Stefana Zamoyskiego o pożarze Kraśnika (#309)</h3>
          <p>Wpis z 1678 r. (#309) poświadcza bezpośrednią interwencję dziedzica miasta Stefana Zamoyskiego w sprawie ochrony mienia pogorzelców przed grabieżą po wielkim pożarze miasta.</p>
        </article>
        <article class="analytics-card">
          <h3>51. Identyfikacja dubletu mikrofilmowego (#316–#317) i prawo do wyszynku (#313)</h3>
          <p>W ramach audytu kodykologicznego zidentyfikowano zdublowane ujęcie mikrofilmu na skanach #316–#317 (fol. 159r), a kontrakt Zająca z Żydem Moszkiem (#313) dokumentuje zastaw winnicy z prawem palenia gorzałki na 100 złp.</p>
        </article>
        <article class="analytics-card">
          <h3>52. Legat na Konwent Kraśnicki (20 złp) i frymark Żyda Lewka Barana (#323, #325)</h3>
          <p>Kwitacja kanoników regularnych (#323) potwierdza realizację zapisu Kaspra Rodzonka, zaś protestacja Żyda Lewka Barana przeciw Zaborskiemu z Urzędowa (#325) ukazuje realia handlu końmi i reklamacji „dychawicy”.</p>
        </article>'''"""

old_cards_end = "        </article>'''\nmain_data_json"
assert old_cards_end in src, "Nie znaleziono końca kart analitycznych"
src = src.replace(old_cards_end, new_cards + "\nmain_data_json", 1)

with open("generate_j23_html_part13_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Utworzono generate_j23_html_part13_authentic.py")
