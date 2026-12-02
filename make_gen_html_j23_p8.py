with open("generate_j23_html_part7_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

replacements = [
    ("main_data_j23_part7.json", "main_data_j23_part8.json"),
    ("gen_data_j23_part7.json", "gen_data_j23_part8.json"),
    ("Partie 1–7 (skany 1–175 z 360)", "Partie 1–8 (skany 1–200 z 360)"),
    ("Partie 1–7: skany 1–175 z 360 (fol. 1r–87r + metryki) • AP Lublin", "Partie 1–8: skany 1–200 z 360 (fol. 1r–99v + metryki) • AP Lublin"),
    ("Rozdziały I–XXVIII", "Rozdziały I–XXXII"),
    ("Karty 1–28", "Karty 1–32"),
    ("28 kart analitycznych • 28 rozdziałów syntezy", "32 karty analityczne • 32 rozdziały syntezy"),
]

for old, new in replacements:
    assert old in src, f"Nie znaleziono ciągu: {old}"
    src = src.replace(old, new)

new_chapters = """        </article>
        <article class="synteza-card">
          <h3>XXIX. Limitacja żniwna i sprawy jesienne z 1680 r. (VI–XI 1680)</h3>
          <p>Skany #176–#188 dokumentują przejście sądów wójtowskich od czerwca do listopada 1680 r., rozdzielone oficjalną limitacją żniwną z 19 lipca 1680 r. (*propter Ferias Messium*, #180) aż do 27 września (#181). Wśród najważniejszych aktów znajdują się: sprzedaż pustego placu w Rynku przez wdowę Ewę Starzyńską Stanisławowi Raciborkowicowi (#182–#183), kwitacja wdowy Wilczkowej dla Wojciecha Brząka na 45 złp (#183), pobicie Wojciecha Kozaja przez rajcę Pawła Chmarowica (#184–#185) oraz proces o zadanie czarów (branie ziemi spod nóg) przeciwko Marynie Salabudzinie (#185–#186).</p>
        </article>
        <article class="synteza-card">
          <h3>XXX. Proces kryminalny o dzieciobójstwo służącej Zofii (XI 1680)</h3>
          <p>Skany #189–#190 (fol. 94r–94v) przynoszą wstrząsający zapis procesu o dzieciobójstwo (*infanticidium*) w domu Pawła Madeja. Po przesłuchaniu gospodyni Pawłowej Madejowej, dziewek i parobków oraz obdukcji noworodka (wykazującej rany na główce i nosie), połączony Sąd Wójtowski i Radziecki uznał winę służącej Zofii, nakazał poddanie jej torturom przez kata (*kwestie extraordinarie*) dla dojścia pełnej prawdy i odesłał sprawę do Sądów Zamkowych.</p>
        </article>
        <article class="synteza-card">
          <h3>XXXI. Akta radzieckie: spór o wodę młynną i śledztwo w domu Mośka Żyda (I–III 1680)</h3>
          <p>Od fol. 95r (#191–#200) księga przechodzi do protokołów *coram Officio Consulari* z początku 1680 r. Arendarze Perka i Marek Żyd spierają się z młynarzem Grzegorzem Budzińskim o tamowanie wody przy młynie i próbę słodu (#191), podwojski Jan Chobelewski procesuje się o namówienie piwowarczyka (#195–#196), a burmistrz Paweł Skibowski? gości kompromis z remisy podstarościego Jakuba Sobieszowskiego (#193). Obszerna inkwizycja z 27 lutego 1680 r. (#197–#198) przytacza zeznania siedmiu świadków w sprawie bójki Stanisława Różyckiego z Janem Grudniewiczem w domu Mośka Żyda.</p>
        </article>
        <article class="synteza-card">
          <h3>XXXII. Przyjęcia prawa miejskiego (Jus Civile) i dyscyplina służby (III 1680)</h3>
          <p>Skan #200 (fol. 99v) utrwala dwa ważne akty przyjęcia prawa miejskiego (*Jus Civile*) i złożenia przysięgi obywatelskiej przez przedmieszczan kraśnickich: Wojciecha Piaseckiego oraz Wojciecha Kudrelika [Kudrelskiego?]. Ponadto wpisy #193–#196 i #199 dokumentują rygorystyczną kontrolę urzędu radzieckiego nad umowami najmu parobków i czeladzi (spory Ćwikły, Chobelewskiego i Rymarczyka).</p>
        </article>'''"""

old_chapters_end = "        </article>'''\n\nanalytics_html"
assert old_chapters_end in src, "Nie znaleziono końca rozdziałów syntezy"
src = src.replace(old_chapters_end, new_chapters + "\n\nanalytics_html", 1)

new_cards = """        </article>
        <article class="analytics-card">
          <h3>29. Limitacja żniwna (propter Ferias Messium) w rytmie sądu</h3>
          <p>Wpis z 19 lipca 1680 r. (#180) i wznowienie sesji 27 września (#181) ukazują ścisłe podporządkowanie kalendarza sądowego Kraśnika pracom polowym i żniwnym.</p>
        </article>
        <article class="analytics-card">
          <h3>30. Oskarżenia o czary i proces o dzieciobójstwo (1680)</h3>
          <p>Dwie sprawy kryminalno-obyczajowe z jesieni 1680 r. — zarzut brania ziemi spod nóg wobec Maryny Salabudziny (#185–#186) oraz proces o dzieciobójstwo służącej Zofii z nakazem tortur i odesłaniem do Sądów Zamkowych (#189–#190) — ukazują granice kompetencji sądu miejskiego.</p>
        </article>
        <article class="analytics-card">
          <h3>31. Protokoły radzieckie i konflikt arendarzy z młynarzem</h3>
          <p>Sekwencja akt *coram Officio Consulari* (#191–#200) dokumentuje spór arendarzy żydowskich z młynarzem Grzegorzem Budzińskim o spiętrzanie wody i jakość słodu (#191) oraz rolę podstarościego Jakuba Sobieszowskiego w kierowaniu spraw na kompromis (#193).</p>
        </article>
        <article class="analytics-card">
          <h3>32. Awanse społeczne: przyjęcia Jus Civile (Piasecki, Kudrelski)</h3>
          <p>Wpisy z marca 1680 r. (#200) poświadczają przechodzenie zamożnych przedmieszczan (Wojciech Piasecki, Wojciech Kudrelik/Kudrelski) do grona pełnoprawnych obywateli miasta Kraśnika poprzez przyjęcie prawa miejskiego.</p>
        </article>'''"""

old_cards_end = "        </article>'''\nmain_data_json"
assert old_cards_end in src, "Nie znaleziono końca kart analitycznych"
src = src.replace(old_cards_end, new_cards + "\nmain_data_json", 1)

with open("generate_j23_html_part8_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Utworzono generate_j23_html_part8_authentic.py")
