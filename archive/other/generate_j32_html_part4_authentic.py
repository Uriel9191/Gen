#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 2 Jednostki 32 (skany #1-#50 z 306) — Generator krasnik_j32_kompendium_calosc.html
Generuje pełne kompendium J32 dla Partii 1-4 (100 skanów, 366 profili genealogicznych, 0 duplikatów).
"""
import json

with open('/home/ubuntu/workspace/Gen/main_data_j32_part4.json', encoding='utf-8') as f:
    main_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/gen_data_j32_part4.json', encoding='utf-8') as f:
    gen_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/generate_j28_html_part10_authentic.py', encoding='utf-8') as f:
    j28_src = f.read()

with open('/home/ubuntu/workspace/Gen/generate_j32_html_part1_authentic.py', encoding='utf-8') as f:
    j32_p1 = f.read()

def extract_var(src, var_name):
    marker = f"{var_name} = '''"
    s = src.index(marker) + len(marker)
    e = src.index("'''", s)
    return src[s:e]

ns = {}
exec(
    j28_src[:j28_src.index("monograph_html = '''")]
    .replace("main_data_j28_part10.json", "main_data_j32_part4.json")
    .replace("gen_data_j28_part10.json", "gen_data_j32_part4.json"),
    ns
)
head_part = ns['head_part'].replace(
    "Jednostka 28 – Liber Electionum Miasta Kraśnika (1708–1768)",
    "Jednostka 32 – Księga ogólna wójtowsko-ławnicza (czystopis) Miasta Kraśnika (1745–1749, 1755)"
)

mono_p1 = extract_var(j32_p1, 'monograph_html')
anal_p1 = extract_var(j32_p1, 'analytics_html')

monograph_p2 = '''
        <article id="rozdzial-5" class="chapter-card">
          <h3>Rozdział V. Sprawa zboża popkowickiego, cerulik Jakub i płótno zgrzebne oraz wosk dla Bractwa Różańca Świętego (październik–listopad 1745, #26–#33)</h3>
          <p>Na <code>pag. 11–14v</code> (#26–#33) sąd wójtowski wymierzył karę <strong>Stanisławowi Wójcikowi</strong> za przyjęcie nocą skradzionego żyta z Popkowic (<code>8 grzywien</code> do kaplicy Matki Najświętszej Różańcowej i <code>4 grzywny</code> sądowi, zamienione następnie przed skarbnikami Bractwa Różańca Św. na <code>4 funty wosku</code> na kwiaty w <code>1746 r.</code>, #26, #32) oraz za pobicie służebnej <strong>Maryny Piorunkówny</strong> (<code>7 grzywien</code> dla niej i <code>4 grzywny</code> sądowi, #27–#28).</p>
          <p>Równocześnie <strong>Jakub Cerulik</strong> dochodził od <strong>Macieja Frugi</strong> <code>10 zł</code> za kurację (#26), <strong>Szymon Eliaszowicz</strong> uzyskał <code>19 zł 15 gr</code> od <strong>Wojciecha Żakowskiego</strong> (#26–#27), <strong>Oszyia Moskowicz</strong> otrzymał intromisję na grunt <strong>Balcera Racinowskiego</strong> za <code>46 zł</code> (#30), <strong>Janowa Ćwikowa</strong> wygrała spór o <code>15 łokci</code> płótna zgrzebnego z <strong>Szymonem Krzyżowskim</strong> (#31–#32), a <strong>Maciej Latoszowicz</strong> z <strong>Marcinem Kozą</strong> starli się w karczmie u Leybusia o snopki Pana Lenczowskiego (#29, #31–#33).</p>
        </article>
        <article id="rozdzial-6" class="chapter-card">
          <h3>Rozdział VI. Kryzys w cechu szewskim: proces o bezprawne bicie bez schyłku braterskiego i apelacja do Trybunału Zamoyskiego (listopad–grudzień 1745, #34–#40)</h3>
          <p>Karty <code>pag. 15–18</code> (#34–#40) odsłaniają ostry konflikt wewnątrz elity rzemieślniczej Kraśnika: burmistrz <strong>Franciszek Potokowicz</strong> z żoną <strong>Jadwigą</strong> starli się z <strong>Maciejem Frugą</strong> (#33–#34), a na sesji cechu szewskiego Starszy Cechmistrz <strong>Wojciech Potokowicz</strong> i Vice-Cechmistrz <strong>Michał Grymuza</strong> kazali spoliczkować i obić obyczajami bez schyłku braterskiego <strong>Antoniego Szulcińskiego</strong> oraz braci <strong>Michała, Adama i Wawrzyńca Pefsoniaków</strong> (przy udziale <strong>Antoniego i Jana Okoniów</strong>, #34–#38).</p>
          <p>Po przesłuchaniu świadków (<strong>Jędrzeja Jankowicza</strong>, <strong>Augustyna Jazdzyka</strong>, <strong>Piotra Potokowicza</strong>) sąd miejski uznał złamanie 6. artykułu praw cechowych, skazał cechmistrza <strong>Wojciecha Potokowicza</strong> i <strong>Antoniego Okonia</strong> na wosk do ołtarza św. Anny oraz grzywny i więzienie, na co cechmistrz <strong>apelował do Najwyższych Sądów Trybunału Zamoyskiego</strong> (#39). Równocześnie na <code>pag. 18</code> (#40) wpisano intromisję <strong>Herszka Lewkowicza</strong> i <strong>Rifki</strong> na plac <em>Ząmbkowski</em> na ul. Lubelskiej za <code>50 zł</code> (z aresztem <strong>Chaimka Moskowicza</strong> i <strong>Rubina Leybusiowicza</strong> do rozsądku u <strong>Rabina Kraśnickiego</strong>).</p>
        </article>
        <article id="rozdzial-7" class="chapter-card">
          <h3>Rozdział VII. Wyrok na burmistrza Potokowicza, spór młynarski i skarga Konwentu na cechy przed Nowym Rokiem 1746 (grudzień 1745 – styczeń 1746, #41–#46)</h3>
          <p>Na <code>pag. 18v–21</code> (#41–#46) dokończono proces o pobicie między <strong>Franciszkim Potokowiczem</strong> a <strong>Maciejem Frugą</strong> — sąd ukarał zarówno Frugę (<code>2 grzywny</code>), jak i burmistrza (<code>2 grzywny</code> pozwanemu i <code>2 grzywny</code> sądowi, przypominając, że urząd burmistrzowski nie powinien bić po gospodach, #41, #43–#44). Rozstrzygnięto też spór młynarza <strong>Jana Szubartowskiego</strong> z <strong>Józefem Kozą</strong> o usypanie jęczmienia na koszu (#41–#42, #44–#45) oraz sprawę wiana <strong>Maryny</strong> córki <strong>Wojciecha Składki</strong> po <strong>Jakubie Troyczaku</strong> (#42).</p>
          <p>Na <code>pag. 21</code> (#46) organista i plenipotent Konwentu Kraśnickiego <strong>Dominik Frankiewicz</strong> wniósł skargę przeciw wszystkim cechmistrzom kraśnickim (krawcom, kuśnierzom, szewcom i kowalom) o zaniedbywanie służby kościelnej, mszy za zmarłych, wychodzenia z wachlami w Boże Narodzenie oraz pracę w święta uroczyste. Bezpośrednio po tym akcie otwarto <strong>Novus Annus 1746</strong> (<code>#46</code>).</p>
        </article>
        <article id="rozdzial-8" class="chapter-card">
          <h3>Rozdział VIII. Testament Rochli Pinkwasówny (1000 zł), ugoda Siejdów z Biegayem i wadium cechowe (styczeń 1746, #47–#50)</h3>
          <p>Pierwsze karty roku <code>1746</code> (<code>pag. 21v–23</code>, #47–#50) dokumentują zapis <code>20 zł</code> przez wdowę <strong>Zofię Rymarzównę</strong> na kwaterze na Piasku dla drugiego męża <strong>Błażeja Młodziana</strong> (#46–#47), dekret <strong>Laskowej wdowy</strong> z kramarzem <strong>Kazimierzem Leśniowskim</strong> (#47) oraz głośną dyspozycję ostatniej woli <strong>Rochli z Pinkwasów Eliaszowiczowej</strong> na <code>1000 zł</code> spadku po ojcu <strong>Pinkwasie Dawidowiczu</strong> (z dekretu <strong>Rabina Szczebrzeskiego</strong> i duchownych kraśnickich, poświadczoną przez wójta <strong>Sz. Marszałka</strong>, burmistrza <strong>F. Potokowicza</strong> i pisarza <strong>A. Sadłowskiego</strong>, #47–#48).</p>
          <p>Ponadto <strong>Bartłomiej Siejda</strong> i <strong>Teresa z Biegayów</strong> z synem <strong>Stefanem Biegayem</strong> zrzekli się za <code>20 zł</code> trzeciej części półłanka <em>Pysikowskiego</em> na rzecz <strong>Mikołaja Biegaya</strong> (#48), wyznaczono komisję do działu spadkowego braci <strong>Jędrzeja i Marcina Jajczyków</strong> (#49), <strong>Wojciech Potokowicz</strong> i <strong>Antoni Szulciński</strong> zapisali wzajemne wadium <code>20 grzywien</code> (#49), a <strong>Jakub Cerulik</strong> otrzymał nakaz przysięgi w bożnicy na rodał w sprawie <code>10 zł</code> za leki od <strong>Macieja Frugi</strong> (#50).</p>
        </article>'''

analytics_p2 = '''
        <div class="card">
            <div class="card-header"><span>Karta 5 • Skany #26–#33 (X–XI 1745)</span><span class="tag">Wosk Bractwa Różańca / Płótno</span></div>
            <p><strong>Zakres:</strong> <code>pag. 11–14v</code>. Wyrok o żyto popkowickie (<code>8 + 4 grzywny</code>, zamiana na <code>4 funty wosku</code>), kuracja J. Cerulika, sprawa S. Eliaszowicza (<code>19 zł 15 gr</code>) oraz <code>15 łokci</code> płótna J. Ćwikowej.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 6 • Skany #34–#40 (XI–XII 1745)</span><span class="tag">Cech szewski / Trybunał Zamoyski</span></div>
            <p><strong>Zakres:</strong> <code>pag. 15–18</code>. Proces o pobicie w cechu szewskim bez schyłku braterskiego, wosk do ołtarza św. Anny, apelacja do Trybunału Zamoyskiego oraz intromisja na plac <em>Ząmbkowski</em> (<code>50 zł</code>).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 7 • Skany #41–#46 (XII 1745 – I 1746)</span><span class="tag">Skarga Konwentu / Novus Annus 1746</span></div>
            <p><strong>Zakres:</strong> <code>pag. 18v–21</code>. Wyrok na burmistrza F. Potokowicza, kradzież na koszu we młynie, skarga Konwentu Kraśnickiego na 4 cechy o służbę kościelną oraz otwarcie roku <code>1746</code>.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 8 • Skany #47–#50 (I 1746)</span><span class="tag">Testament 1000 zł / Wadium 20 grzywien</span></div>
            <p><strong>Zakres:</strong> <code>pag. 21v–23</code>. Testament Rochli Pinkwasówny na <code>1000 zł</code> (dekret Rabina Szczebrzeskiego), ugoda Siejdów z Biegayem (<code>20 zł</code>), dział Jajczyków oraz wadium cechowe <code>20 grzywien</code>.</p>
        </div>'''


monograph_p3 = """
        <article id="rozdzial-9" class="chapter-card">
          <h3>Rozdział IX. Kwitacje komisarskie, manifestacja o wymuszony skrypt i wielka awantura o zaaresztowanie ślubu w kościele (luty–marzec 1746, #51–#55)</h3>
          <p>Na <code>pag. 23v–26</code> (#51–#55) <strong>Saul Wigdorowicz</strong> z synem Józefem, <strong>Szymon Eliaszowicz</strong> i <strong>Berek Abramowicz</strong> skwitowali się ze sporów komisarskich 1745 r. (#51), a <strong>Francia Oszyina Moskowiczowa</strong> wniosła manifestację przeciw arendarzom ze wsi Zelin (<strong>Kauffman</strong>) i Krasnegostawu (<strong>Mosko</strong>) o gwałtowne wymuszenie skryptu za dług jej brata Leybusia w obecności kupców <strong>Wulfa Berkowicza</strong>, <strong>Judy Lwowicza</strong> i <strong>Jakuba Leyzorowicza</strong> (#52).</p>
          <p>Centralnym epizodem jest wielowątkowa awantura o <strong>zaaresztowanie ślubu w kościele</strong> przez <strong>Jana Szubartowskiego</strong> i <strong>Macieja Frugę</strong> — poszkodowani (<strong>Stanisław Wolak</strong>, <strong>Wawrzyniec Les</strong>, <strong>Wojciech Tokarczyk</strong>, <strong>Maciej Łapka</strong>, <strong>Jakub Bielecki</strong> i <strong>Wojciechowa Jazdzykowa Wdowa</strong>) wytoczyli procesy przeciw Frugowi, Grzegorzowi Jazdzykowi i Józefowi Czaplińskiemu, zakończone ugodą i zapisem wadium <code>10 grzywien</code> (#53–#55).</p>
        </article>
        <article id="rozdzial-10" class="chapter-card">
          <h3>Rozdział X. Taksa półtory ćwierci Olechowskiej, napad na Sapszę Lewkowicza oraz testament i dział po Barbarze Tokarzowej (marzec–kwiecień 1746, #56–#62)</h3>
          <p>Na <code>pag. 26–29v</code> (#56–#62) sąd dokonał egzekucji na półtory ćwierci <em>Olechowskiej</em> (<code>75 zł</code> taksy, <code>123 zł 15 gr</code> długów <strong>Marcina Kępy</strong> z 1729/1737 r., intromisja <strong>Augustyna Piotrowczyka</strong> oraz <code>30 zł</code> dla <strong>Jony Lewkowiczowej</strong>, #56–#58). Równocześnie <strong>Sapsza Lewkowicz</strong> złożył protestację o napaść nieznajomego szlachcica i <strong>Berka Saulowicza</strong> z Zaklikowa na towar wart <code>500 zł</code> (#58).</p>
          <p>Obszerny blok akt (#58–#62) stanowi testament, rejestr długów i komplanacja spadkowa po nieboszczce <strong>Barbarze Tokarzowej</strong> między dziećmi i wdowami (<strong>Wojciech Tokarczyk</strong>, <strong>Mateusz Rymarczyk</strong> z Agnieszką, <strong>Maryanna</strong> i <strong>Elżbieta Tokarczykowe</strong>, <strong>Anna Flisakowa</strong>) przy rozliczeniu <code>48 zł 20 gr</code> kosztów pogrzebu i <code>136 zł 17 gr</code> masy spadkowej.</p>
        </article>
        <article id="rozdzial-11" class="chapter-card">
          <h3>Rozdział XI. Pozwy Ordynata Tomasza Antoniego Zamoyskiego i 13-punktowa taksa murowanej kamienicy rynkowej (kwiecień–maj 1746, #63–#69)</h3>
          <p>Na <code>pag. 29v–32v</code> (#63–#69) chłop wyżnicki <strong>Marcin Rataiec</strong> procesował się z <strong>Janem Szubartowskim</strong> o <code>10 zł 8 gr 1 szel.</code> (#63–#64), a <strong>Tomasz Antoni Ordynat Zamoyski</strong> wystosował dwa pozwy przeciw <strong>Mordce i Scandli Oryniowiczom</strong> o <code>400 zł</code> z prowizją od 18 lat na rzecz ks. <strong>Andrzeja Karpińskiego</strong> (#64–#65, #68–#69).</p>
          <p>Unikatowym zabytkiem kraśnickiej historii gospodarczej i architektury jest szczegółowa, 13-punktowa taksa murowanej <strong>kamienicy rynkowej</strong> w Kraśniku oszacowanej na <code>7000 zł</code> (<code>6400 zł</code> po odliczeniu szkód pożarowych, #66–#67), sporządzona przez urząd wójtowski z udziałem <strong>Szymona Marszałka</strong> i <strong>Szymona Szankiewicza</strong>.</p>
        </article>
        <article id="rozdzial-12" class="chapter-card">
          <h3>Rozdział XII. Oblata cechu szewskiego, skatowanie chłopa w Wyżnicy i spór o zastawną ćwierć Kępińską na Górach (maj–czerwiec 1746, #70–#75)</h3>
          <p>Na <code>pag. 33–35v</code> (#70–#75) rozliczono spadek po <strong>Michale Piotrowczyku</strong> (kwitacja <strong>Katarzyny Gwizdałowej</strong>, #70), zapisano obdukcję pobicia <strong>Kazimierza Kowalskiego Kozaka ze Stróży</strong> oraz dekret przed mistrzem szewskim <strong>Michałem Grymuzą</strong> (#71). Administrator wyżnicki <strong>Marcin Zbystaw</strong> zaprezentował w urzędzie skatowanego <strong>Mateusza Decyka</strong>, a wójt gliński <strong>Marcin Prechaty</strong> zaprzysiągł akt (#72). Partię zamyka spór o zastawną ćwierć <em>Kępińską</em> na Górach (<code>40 zł</code>, <strong>Piotr Tokarczyk</strong> i <strong>Kazimierzowa Tokarczykowa</strong>, #73–#75) oraz sprawa <strong>Saula Wigdorowicza</strong> z żoną Cywią (#74–#75).</p>
        </article>"""


analytics_p3 = """
        <div class="card">
            <div class="card-header"><span>Karta 9 • Skany #51–#55 (II–III 1746)</span><span class="tag">Zaaresztowanie ślubu / Zelin</span></div>
            <p><strong>Zakres:</strong> <code>pag. 23v–26</code>. Kwitacja komisarska Saula Wigdorowicza, manifestacja Francyi Moskowiczowej o skrypt ze wsi Zelin oraz awantura o ślub w kościele (wadium <code>10 grzywien</code>).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 10 • Skany #56–#62 (III–IV 1746)</span><span class="tag">Olechowska / Spadek Tokarzów</span></div>
            <p><strong>Zakres:</strong> <code>pag. 26–29v</code>. Egzekucja półtory ćwierci <em>Olechowskiej</em> (<code>75 zł</code>, długi M. Kępy), napad na Sapszę Lewkowicza (<code>500 zł</code>) oraz testament i dział po Barbarze Tokarzowej.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 11 • Skany #63–#69 (IV–V 1746)</span><span class="tag">Kamienica 7000 zł / Pozwy Ordynata</span></div>
            <p><strong>Zakres:</strong> <code>pag. 29v–32v</code>. Pozwy Ordynata T. A. Zamoyskiego przeciw Oryniowiczom (<code>400 zł</code>) oraz 13-punktowa taksa murowanej kamienicy rynkowej (<code>6400 zł</code> netto).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 12 • Skany #70–#75 (V–VI 1746)</span><span class="tag">Wyżnica / Ćwierć Kępińska</span></div>
            <p><strong>Zakres:</strong> <code>pag. 33–35v</code>. Obdukcje z Wyżnicy (Mateusz Decyk) i Stróży, sprawa wójta glińskiego Marcina Prechatego oraz spór o ćwierć <em>Kępińską</em> na Górach (<code>40 zł</code>).</p>
        </div>"""


monograph_p4 = """
        <article id="rozdzial-13" class="chapter-card">
          <h3>Rozdział XIII. Obrona obedyencyi zakonnej, spór o żyto Szankiewicza w Trybunale Zamoyskim oraz protestacja kramarzy (kwiecień–maj 1746, #76–#81)</h3>
          <p>Na <code>pag. 36–38v</code> (#76–#81) wójt z ławnikami przeprowadzili intromisję ogródka <em>Kowalikowskiego</em> za Łaźnią stroną żydowską nabytego przez <strong>Jana Okonia</strong> od <strong>Dawida i Chany Toruchowiczów</strong> za <code>22 zł</code> (#76), a sąd rozstrzygnął sprawę znieważenia franciszkanina <strong>ks. Wiktora [Wincentego?]</strong>, któremu na gospodzie <strong>Piotr Potokowicz</strong> i <strong>Wawrzyniec Pefsoniak</strong> podarli obedyencyję zakonną (#77–#78).</p>
          <p>Równolegle <strong>Szymon Szankiewicz</strong> (Deputat Trybunału Zamoyskiego) wniósł pozew Trybunału Zamoyskiego z dnia 16 maja 1746 r. wydany przez Ordynata <strong>Tomasza Antoniego Zamoyskiego</strong> przeciw <strong>Tomaszowi Kępie</strong>, <strong>Tomaszowi Młynarczykowi</strong> i <strong>Krzysztofowi Grzymkowi</strong> o spasienie <code>8</code> kop żyta na Staiu Sześciu Ćwierciach (#78–#79, #81) oraz uzyskał wyrok przeciw <strong>Łukaszowi Macałowi</strong> za pobicie pasierba (#79–#81). Na <code>pag. 37v–38</code> (#79–#80) kramarz <strong>Wawrzyniec Dankowski</strong> przedłożył testimonia z trzech miast przeciw <strong>Jędrzejowi Leśniowskiemu</strong>, a mieszczanin janowski <strong>Sebastyan Grabos</strong> zaprotestował przeciw cechmistrzom szewskim janowskim o pobicie na jarmarku kraśnickim i zaniżenie zwrotu z <code>200 zł</code> do <code>1 zł</code>.</p>
        </article>
        <article id="rozdzial-14" class="chapter-card">
          <h3>Rozdział XIV. Rejestr długów Bractwa Różańca Świętego (1719–1744) i spory młynarskie o osypkę (maj 1746, #82–#87)</h3>
          <p>Na <code>pag. 39–41v</code> (#82–#87) ks. <strong>Mikołaj Pawlikiewicz</strong> (Promotor Bractwa Różańca Świętego) wraz z podskarbimi <strong>Maciejem Frugą</strong> i <strong>Antonim Tokarczykiem</strong> przedłożył kompletny rejestr zapisów wyderkafowych Bractwa z lat <code>1719–1744</code> (<strong>Józef Wilk</strong> <code>50 zł</code>, <strong>Wojciech Tokarz</strong> <code>30 zł</code>, <strong>Mikołaj Biegay</strong> i <strong>Zdybiowie</strong> <code>50 zł</code>, <strong>Benedykt Strzałkowski</strong> <code>61 zł</code>, gumienny wilkołaski <strong>Wojciech Szot</strong> <code>100 zł</code>, testament <strong>Jakuba Zdyba</strong> <code>30 zł</code>), nakazując spłatę zgodnie z uniwersałem Ordynata Zamoyskiego po dekrecie Trybunału Lubelskiego z <code>1724 r.</code> (#82–#83).</p>
          <p>Równocześnie młynarz miejski <strong>Jan Szubartowski</strong> toczył procesy z <strong>Pawłem Biegayem</strong> i jego żoną o rzekomą osypkę z pszenicy i jęczmienia należących do <strong>Jędrzejowej Skoczylasowej</strong> ze wsi Pasieki (#83–#88), a Szlachetny <strong>Łukasz Załęski</strong> wygrał sprawę przeciw <strong>Antonowej Kępinie</strong> o znieważenie i szkodę w młodym jęczmieniu (#85, #87).</p>
        </article>
        <article id="rozdzial-15" class="chapter-card">
          <h3>Rozdział XV. Spór wójta Sz. Marszałka o konia, rozliczenie szkody 21 sztuk bydła oraz sprawa o obraz bracki (czerwiec 1746, #88–#93)</h3>
          <p>Na <code>pag. 42–44v</code> (#88–#93) wójt <strong>Szymon Marszałek</strong> procesował się z <strong>Grzegorzem Jazdzykiem</strong> o obcięcie pazura świni i wyprzężenie z woza konia kupionego u <strong>Jajczyków</strong> za <code>30 zł</code> (#86–#89), a sąd podzielił koszty szkody w życie Sz. Szankiewicza pomiędzy <code>8</code> właścicieli bydła pasącego na wspólnym wygonie (#89). Na instancyję Przeora <strong>M. Pawlikiewicza</strong> przesłuchano <strong>Macieja Frugę</strong>, <strong>Reinę Jazdzykównę</strong> i <strong>Maryannę Zawadziankę</strong> przeciw <strong>Maciejowi Latoszowiczowi</strong> o konfundowanie panien noszących obraz bracki (#90–#91).</p>
          <p>W dalszych aktach czerwcowych (#91–#93) urząd nadał pustą ćwierć <em>Stasicowską</em> na Piasku (po służącym pod Znakiem Pancernym <strong>Kazimierzu Tokarczyku</strong>) <strong>Stanisławowi Wolakowi</strong> (#91–#92), przeprowadził rozliczenie i intromisję ćwierci <em>Smokowskiej</em> za <code>60 zł</code> między <strong>Jadwigą Tokarzówną</strong> a <strong>Jędrzejem Jajczykiem</strong> (#92–#93) oraz wydał wyroki na korzyść rzeźnika <strong>Mośka</strong> (#93).</p>
        </article>
        <article id="rozdzial-16" class="chapter-card">
          <h3>Rozdział XVI. Dekret o drabinach, kadziach i święceniu niedzieli oraz pobicie pachołka skarbowego (lipiec 1746, #94–#100)</h3>
          <p>Na <code>pag. 45–48</code> (#94–#100) organiścina dzierzkowska <strong>Apolonia Mielczyńska</strong> z bratem <strong>Janem Szubartowskim</strong> wygrała proces z <strong>Piotrową Potokowiczową</strong> o pomówienie na rynku (#94), ks. kaznodzieja <strong>Józef Pałkowski</strong> upomniał się u <strong>M. Frugi</strong> o <code>3 zł</code> za Mszę Św. i <code>2 talary bite</code> od ślubu (#95), a <strong>Grzegorz Jazdzyk</strong> został potrójnie ukarany za pasienie wołów na łąkach wojskowych, znieważenie pocztowego oraz posądzenie żony <strong>Pana Strzygowskiego</strong> o czary pod płotem (#96).</p>
          <p>Niezwykle cennym świadectwem porządku miejskiego jest przypomnienie dekretu delegackiego (<code>17 VII 1746</code>) nakazującego Żydom utrzymywanie przy domach drabin i kadzi na wodę oraz ukaranie chrześcijan za pracę w niedzielę (#97). Ponadto sąd ukarał braci <strong>Okoniów</strong>, <strong>Antoniego Dudka</strong> i <strong>Franciszka Panczyka</strong> za pobicie pachołka skarbowego na instancyję Starszego Synagogi <strong>Icka Jarosławskiego</strong> (z apelacją do Marszałka Sądów Komisarskich <strong>Blumberga</strong>, #97–#98), rozliczył kradzież <code>20</code> snopów żyta przez wagabundę <strong>Grzegorza Grymuzę</strong> (#99) oraz zapisał sprawę <strong>Jakuba Gorayskiego</strong> o <code>85 zł</code> na gruntach <em>Charazoniakowskich</em> (#100).</p>
        </article>"""


analytics_p4 = """
        <div class="card">
            <div class="card-header"><span>Karta 13 • Skany #76–#81 (IV–V 1746)</span><span class="tag">Obedyencyja / Pozew Trybunału</span></div>
            <p><strong>Zakres:</strong> <code>pag. 36–38v</code>. Intromisja ogródka <em>Kowalikowskiego</em> (<code>22 zł</code>), podarcie obedyencyi ks. Wiktora, pozew Ordynata T. A. Zamoyskiego o <code>8</code> kop żyta oraz spór kramarzy (<code>200 zł</code> kosztów S. Grabosa).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 14 • Skany #82–#87 (V 1746)</span><span class="tag">Wyderkafy Bractwa / Osypka</span></div>
            <p><strong>Zakres:</strong> <code>pag. 39–41v</code>. Wykaz długów Bractwa Różańca Św. (<code>1719–1744</code>) i uniwersał Ordynata z <code>1724 r.</code>, procesy młynarza J. Szubartowskiego o osypkę ze wsi Pasieki oraz sprawa Ł. Załęskiego.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 15 • Skany #88–#93 (VI 1746)</span><span class="tag">Obraz bracki / Znak Pancerny</span></div>
            <p><strong>Zakres:</strong> <code>pag. 42–44v</code>. Spór wójta Sz. Marszałka o konia (<code>30 zł</code>), szkoda <code>21</code> sztuk bydła, inkwizycja o obraz bracki, nadanie ćwierci <em>Stasicowskiej</em> oraz intromisja ćwierci <em>Smokowskiej</em> (<code>60 zł</code>).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 16 • Skany #94–#100 (VII 1746)</span><span class="tag">Drabiny i kadzie / Pachołek</span></div>
            <p><strong>Zakres:</strong> <code>pag. 45–48</code>. Dekret delegacki o drabinach, kadziach i święceniu niedzieli (<code>17 VII 1746</code>), pobicie pachołka skarbowego (apelacja do Marszałka Blumberga) oraz sprawa o <code>85 zł</code> na gruntach <em>Charazoniakowskich</em>.</p>
        </div>"""

monograph_html = mono_p1 + monograph_p2 + monograph_p3 + monograph_p4
analytics_html = anal_p1 + analytics_p2 + analytics_p3

main_data_json = json.dumps(main_data, ensure_ascii=False)
gen_data_json = json.dumps(gen_data, ensure_ascii=False)
total_mentions = sum(p.get('liczba_wystapien', len(p.get('wystapienia', []))) for p in gen_data)

tmpl_start = j28_src.index('html_template = ("""__HEAD_PART__') + len('html_template = ("""')
tmpl_end = j28_src.index('"""\n    .replace("__HEAD_PART__"')
raw_tmpl = j28_src[tmpl_start:tmpl_end]

raw_tmpl = (
    raw_tmpl
    .replace(
        "Kompendium Źródłowe Miasta Kraśnika (1742–1743) • Sygn. 35/40/0/1/28z",
        "Kompendium Źródłowe Miasta Kraśnika (1745–1749, 1755) • Sygn. 35/40/0/1/32"
    )
    .replace(
        "Archiwum Państwowe w Lublinie • Zespół 35/40/0/1/28z (Akta miasta Kraśnika)",
        "Archiwum Państwowe w Lublinie • Zespół 35/40/0/1/32 (Akta miasta Kraśnika)"
    )
    .replace(
        "Liber electionum miasta Kraśnika (1708–1768) • Partie 1–10 (100% woluminu • skany 1–237 z 237) • Sygn. 35/40/0/1/28",
        "Księga ogólna wójtowsko-ławnicza (czystopis, 1745–1749, 1755) • Partie 1–4 (skany 1–100 z 306) • Sygn. 35/40/0/1/32"
    )
    .replace(
        "Rozdziały I–XL (Kompletna Monografia)",
        "Rozdziały I–XVI (Partie 1–4)"
    )
    .replace(
        "<span>👥</span> Baza Genealogiczna &amp; Słownik Nazwisk",
        "<span>👥</span> Baza Genealogiczna & Słownik Nazwisk"
    )
    .replace(
        "Wersja kompletna (248 / 248 skanów, Partie 1–10)",
        "Partie 1–4 (100 / 306 skanów)"
    )
    .replace(
        "Archiwum Państwowe w Lublinie • Sygn. 35/40/0/1/28z • Akta miasta Kraśnika (1742–1743)",
        "Archiwum Państwowe w Lublinie • Sygn. 35/40/0/1/32 • Akta miasta Kraśnika (1745–1749, 1755)"
    )
    .replace(
        "Partie 1–10: 237 / 237 skanów (100% woluminu: metryki, oprawa, fol. 1r–119v) • AP Lublin • AP Lublin",
        "Partie 1–4: 100 / 306 skanów (metryki, okładka, pag. 1–48) • AP Lublin"
    )
    .replace(
        "Baza nazwisk (J28z):",
        "Baza nazwisk (J32):"
    )
    .replace(
        "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990228",
        "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990281"
    )
    .replace(
        "krasnik_j28_kompendium_calosc.html",
        "krasnik_j32_kompendium_calosc.html"
    )
    .replace(
        "krasnik_j28_slownik_genealogiczny.csv",
        "krasnik_j32_slownik_genealogiczny.csv"
    )
)

html_out = (
    raw_tmpl
    .replace("__HEAD_PART__", head_part)
    .replace("__MONOGRAPH_HTML__", monograph_html)
    .replace("__ANALYTICS_HTML__", analytics_html)
    .replace("__MAIN_LEN__", str(len(main_data)))
    .replace("__GEN_LEN__", str(len(gen_data)))
    .replace("__TOTAL_MENTIONS__", str(total_mentions))
    .replace("__MAIN_DATA_JSON__", main_data_json)
    .replace("__GEN_DATA_JSON__", gen_data_json)
)

with open('/home/ubuntu/workspace/Gen/krasnik_j32_kompendium_calosc.html', 'w', encoding='utf-8') as f:
    f.write(html_out)

print(f"Wygenerowano krasnik_j32_kompendium_calosc.html (Partie 1-2: {len(main_data)} skanów, {len(gen_data)} profili, {total_mentions} wzmianek).")
