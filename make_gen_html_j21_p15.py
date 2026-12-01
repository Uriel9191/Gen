# -*- coding: utf-8 -*-
with open("generate_j21_html_part14_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

src = src.replace("main_data_j21_part14.json", "main_data_j21_part15.json")
src = src.replace("gen_data_j21_part14.json", "gen_data_j21_part15.json")
src = src.replace("Partie 1–14 (skany 1–350 z 606)", "Partie 1–15 (skany 1–375 z 606)")
src = src.replace("Partie 1–14: skany 1–350 z 606 (fol. 1r–176r) • AP Lublin", "Partie 1–15: skany 1–375 z 606 (fol. 1r–188v) • AP Lublin")

new_chapters = """        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LVII: Kradzież Pieniędzy u Żyda Mośka, Przysięga Szl. Jana Porębowskiego i Spór o Żyto (skany 351–359)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 176v–180v</code> z przełomu września i października <strong>1682 r.</strong> zamykają głośny konflikt między <strong>Marcinem i Marianną Sitarskimi</strong> a <strong>Maciejem Pałką</strong>, <strong>Józefem Rabackim</strong> oraz <strong>Bartłomiejem Grudniewicem</strong>, w którym zapadł wyrok skazujący rajcę Sitarskiego za niestawiennictwo na koszty, grzywny i <code>8 dni</code> więzienia (<code>#356</code>). Równolegle szlachetny <strong>Jan Porębowski</strong> oskarżył <strong>Mariannę Sitarską</strong> o wyjęcie pieniędzy z woreczka podczas płacenia za dwa garnce miodu w karczmie Żyda <strong>Mośka</strong> (<code>#354</code>): po zeznaniach samego Mośka oraz jego kucharki <strong>Zofii Piotrowczykówny</strong> (<code>#355</code>) Porębowski złożył przysięgę, a Sitarska z mężem publicznie zwrócili mu <code>9 złp 3 gr [6 gr?]</code> (<code>#357</code>). W tym samym czasie rozpatrywano spór szl. <strong>Stanisława Kufarskiego</strong> z <strong>Jakubem Liskiem</strong> o cenę żyta (<code>11–12 złp</code> vs <code>4,5 złp</code>, <code>#358–#359</code>) oraz pobicie <strong>Stanisława Siadzika</strong> przez <strong>Wojciecha Chudzika</strong> na jarmarku w <strong>Białej</strong> (<code>#358</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LVIII: Wielki Proces Kryminalny Żyda Xendra Przeciwko Andrzejowi Macalowi i Synowi Józefowi (skany 360–368)</h2>
          <div class="chapter-content">
            <p>Na <code>fol. 181r</code> (<code>#360</code>) rozpoczyna się największy proces kryminalny tej części księgi: niewierny Żyd <strong>Xender [Sender?]</strong> oskarżył <strong>Andrzeja Macala</strong> o nocne włamanie do komory i kradzież bogatej garderoby (żupana czarnego kamelowego, serdaka kitajkowego, jupki jedwabnej, czapki popielicy, spódnic i fartuchów kramrasowych). Kluczowym dowodem okazało się dobrowolne zeznanie (<em>confessata</em>) małoletniego syna oskarżonego, <strong>Józefa Macala</strong> (<code>#356, #360–#361</code>), który opisał, jak <strong>Mikołaj Macal</strong> wsadził go przez parkan i odbierał podawane przez okno ubrania. W kolejnych dniach Xender przedstawił zeznania czterech świadków o dawnych kradzieżach Macala (m.in. rajcy <strong>Marcina Sitarskiego</strong>, <strong>Tomasza Korzanowskiego</strong> i <strong>Wojciecha Łusy</strong>, <code>#363</code>) oraz szczegółową analizę śladów stóp i porzuconego zielonego fartucha (<code>#363–#364</code>), podczas gdy oskarżony zabiegał o patrona z <strong>Lublina</strong> (<code>#366–#368</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LIX: Połączony Sąd Radziecko-Wójtowski, Obrona Macala i Wyrok Tortur (skany 369–373)</h2>
          <div class="chapter-content">
            <p>Dnia 26 października <strong>1682 r.</strong> sprawę rozpatrzył połączony sąd radziecki i wójtowski (<em>Composito tam Consulari quam Advocatiali</em>, <code>#369</code>). Po zeznaniach kolejnych świadków — <strong>Macieja Pałki</strong> (o podkopaniu pod jego komorę), <strong>Maryny Kowalczyk</strong> i <strong>Wojciecha Dudka</strong> oraz inkwizycji <strong>Wojciecha Kogaya</strong>, kowala <strong>Jana Ryczelewskiego</strong>, <strong>Marcina Pietraszkowica</strong> ze wsi <strong>Wyżna</strong> i bakałarza kraśnickiego <strong>Wawrzyńca Szafrańskiego</strong> (<code>#371</code>) — przyprowadzony z więzienia <strong>Andrzej Macal</strong> złożył obszerną pisemną obronę, twierdząc, że zeznania syna wymuszono przez draganów i rózgi (<code>#369–#371</code>). Sąd uznał jednak poszlaki za wystarczające (<em>semi plenis probatis</em>) i skazał Macala na przesłuchanie nadzwyczajne (<em>ad extraordinarias quaestiones</em> — tortury) przez egzekutora w obecności dwóch ławników i pisarza (<code>#372–#373</code>).</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział LX: Vadium Małżeńskie Plewników, Kwitacja na Podlesiu i Wyderkafy Szpitalne Jesieni 1682 r. (skany 362, 365, 373–375)</h2>
          <div class="chapter-content">
            <p>Poza procesem kryminalnym październik i początek listopada <strong>1682 r.</strong> przyniosły szereg spraw gospodarczych i porządkowych: za spasienie dwóch kop tatarki <strong>Jakubowi Rogalikowi</strong> sąd obciążył pięciu mieszczan (<strong>M. Rymarczyka</strong>, <strong>W. Dudka</strong>, <strong>Taraszka</strong>, <strong>Raganę</strong> i <strong>W. Kogaya</strong>) zwrotem łącznie <code>110 snopów</code> (<code>#362</code>), a w burzliwym małżeństwie <strong>Jakuba i Katarzyny Plewników</strong> nałożono <em>vadium</em> pokoju z zakazem pijaństwa i bicia (<code>#365</code>). Ponadto szewca <strong>Tomasza Banaszka</strong> skazano na zapieczętowanie komory z instancji Żyda <strong>Mendla</strong> (<code>#368</code>), <strong>Marcin i Krystyna Kaydukowie</strong> w asystencji opiekuna <strong>Macieja Pałki</strong> pokwitowali <strong>Tomasza Mazurka</strong> z <code>15 złp</code> spłaty sukcesyjnej na <strong>Podlesiu</strong> (<code>#373–#374</code>), a <strong>Grzegorza Polaka</strong> pozwano o zaległy czynsz wyderkafowy dla szpitala kraśnickiego (<code>#375</code>).</p>
          </div>
        </article>'''"""

assert "        </article>'''\n\nanalytics_html" in src, "Nie znaleziono kotwicy monografii!"
src = src.replace("        </article>'''\n\nanalytics_html", new_chapters + "\n\nanalytics_html", 1)

new_cards = """        </article>

        <article class="analytic-card">
          <h2 class="card-title">⚖️ 57. Połączony Sąd Radziecko-Wójtowski i Wyrok Tortur na Andrzeja Macala (skany #360–#373)</h2>
          <div class="card-content">
            <p>W sprawie kradzieży z komory Żyda <strong>Xendra</strong> połączony sąd wójtowsko-radziecki przeprowadził pełną procedurę poszlakową: od oględzin śladów stóp i przesłuchania małoletniego syna <strong>Józefa Macala</strong> po pisemną obronę oskarżonego i dekret skazujący na <em>extraordinarias quaestiones</em> (tortury) przy udziale dwóch ławników i pisarza (<code>#372–#373</code>).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🕯️ 58. Bakałarz Kraśnicki Wawrzyniec Szafrański i Inkwizycja Cechowo-Sąsiedzka (skany #354, #371)</h2>
          <div class="card-content">
            <p>Zeznania bakałarza kraśnickiego <strong>Wawrzyńca Szafrańskiego</strong> jako czwartego świadka w inkwizycji przeciwko <strong>Andrzejowi Macalowi</strong> (<code>#371</code>) oraz wzmianka o zebraniu cechu w relacji <strong>Marcina Szulca</strong> z instancji Żyda <strong>Chaima</strong> (<code>#354</code>) pokazują udział nauczycieli szkolnych i organizacji cechowych w życiu codziennym i sądowym Kraśnika w 1682 r.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🌾 59. Odszkodowanie Zbiorowe za Tatarkę i Kontumacje Szpitalne (skany #362, #375)</h2>
          <div class="card-content">
            <p>Dekret nakładający na pięciu gospodarzy zwrot dokładnie <code>110 snopów</code> (<code>2 kopy</code>) tatarki za szkodę wyrządzoną <strong>Jakubowi Rogalikowi</strong> (<code>#362</code>) oraz pozew prowizora szpitala przeciwko <strong>Grzegorzowi Polakowi</strong> o zaległy czynsz wyderkafowy (<code>#375</code>) ilustrują egzekwowanie odpowiedzialności zbiorowej za szkody polne i ochronę dochodów szpitalnych.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🏠 60. Sieć Gospod Żydowskich i Zasięg Terytorialny Sądu: Wilkołaz, Biała, Wyżna, Rachów (skany #352, #354, #358, #366, #371)</h2>
          <div class="card-content">
            <p>Akta z jesieni <strong>1682 r.</strong> odnotowują kontakty mieszkańców Kraśnika z okolicznymi miejscowościami (<strong>Wilkołaz</strong>, <strong>Biała</strong> — jarmark świętomichalski, wieś <strong>Wyżna</strong>, <strong>Rachów pod Zawichostem</strong> oraz <strong>Lublin</strong> w poszukiwaniu patrona sądowego), a także rolę karczmy Żyda <strong>Mośka</strong> jako miejsca sporów z udziałem szlachty i mieszczan (<code>#354–#357</code>).</p>
          </div>
        </article>'''"""

assert "        </article>'''\nmain_data_json" in src, "Nie znaleziono kotwicy kart analitycznych!"
src = src.replace("        </article>'''\nmain_data_json", new_cards + "\nmain_data_json", 1)

with open("generate_j21_html_part15_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Wygenerowano generate_j21_html_part15_authentic.py")
