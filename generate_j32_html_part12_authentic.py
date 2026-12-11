#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 2 Jednostki 32 (skany #1-#50 z 306) — Generator krasnik_j32_kompendium_calosc.html
Generuje pełne kompendium J32 dla Partii 1-7 (175 skanów, 560 profili genealogicznych, 0 duplikatów).
"""
import json

with open('/home/ubuntu/workspace/Gen/main_data_j32_part12.json', encoding='utf-8') as f:
    main_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/gen_data_j32_part12.json', encoding='utf-8') as f:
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
    .replace("main_data_j28_part10.json", "main_data_j32_part12.json")
    .replace("gen_data_j28_part10.json", "gen_data_j32_part12.json"),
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


monograph_p5 = """
        <article id="rozdzial-17" class="chapter-card">
          <h3>Rozdział XVII. Rozliczenia pogrzebowe, spór o rzeczy zaginione w pożarze i obdukcja tkacza z Rzeczycy (lipiec–wrzesień 1746, #101–#106)</h3>
          <p>Na <code>pag. 48v–51</code> (#101–#106) rozstrzygnięto sprawę <strong>Niewiernej Abelowej</strong> z <strong>Maciejem Frugą</strong> o niwkę przy drodze Jędrzejowskiej od nieboszczyka <strong>Pinkwasa Dawidowicza</strong> (#101), wysłuchano zeznania <strong>Kazimierza Łysaka</strong> o kosztach choroby i pogrzebu <strong>Stanisława Łysaka</strong> wyłożonych przez <strong>Augustyna Piotrowczyka</strong> (<code>1 tynf</code> i <code>5 zł</code>, #102) oraz osądzono spór <strong>Pawła Bieńka</strong> z <strong>Bartłomiejową Łapiną</strong> o wtargnięcie do ogrodu i uderzenie banią (wadium <code>10 grzywien</code>, #103).</p>
          <p>W sprawie rzeczy zaginionych podczas pogorzeliska miasta (<code>4</code> lichtarze mosiężne, kubek, nici, <code>11</code> par haftek srebrnych) <strong>Szymon Jerszowski</strong> z żoną i teściową złożył przysięgę samo trzeci przed <strong>Manellą Abramowiczem</strong> (#103–#104). Zapisano też obdukcję tkacza <strong>Marcina Zdybia</strong> ze wsi Rzeczycy Ziemiańskiej pobitego przez młynarza <strong>Jana Szubartowskiego</strong> w obecności przejeżdżających kupców z Węgier (#105) oraz wyrok obniżający dług <strong>Jakuba Gorayskiego</strong> po <strong>Janie Charazoniaku</strong> do <code>24 zł</code> (#106).</p>
        </article>
        <article id="rozdzial-18" class="chapter-card">
          <h3>Rozdział XVIII. Taksa kwatery Kaczorowskiej, wyrok za cudzołóstwo w stodole i bójka w cechu szewskim (wrzesień–październik 1746, #107–#113)</h3>
          <p>Na <code>pag. 51v–54v</code> (#107–#113) mularz <strong>Jan Gawlik</strong> złożył obdukcję pobicia przez <strong>Mularza Zamoyskiego</strong> (#107), oszacowano kwaterę pola <em>Kaczorowską</em> na Piasku na <code>20 zł</code> (#107) i przyznano z niej <code>15 zł</code> <strong>Maciejowi Jaraszkiewiczowi</strong> po ucieczce jego żony <strong>Katarzyny Kaczorówny</strong> z dwoma żołnierzami (#111–#112). Sąd rozpatrzył też sprawę kuśnierza ze Świeciechowa <strong>Wawrzyńca Łaftowicza</strong> z <strong>Janem Cieślą</strong> o <code>16</code> tynfów za krowę (#108).</p>
          <p>W głośnym procesie obyczajowym z delacji <strong>Szymona Marca</strong> sąd skazał za cudzołóstwo w stodole <strong>Krzysztofa Cieślę</strong> na <code>30</code> plag, żonę Marca na <code>50</code> plag rózgami we dworze, a jej matkę <strong>Wojciechową Jazdzykową</strong> na <code>4</code> grzywny za chodzenie z córką na tańce po gospodach (#108–#109). Rozstrzygnięto też spór między Vice-Cechmistrzem szewskim <strong>Franciszkiem Panczykiem</strong> a <strong>Kazimierzem Młynarskim</strong> o bójkę i rozsypanie pieniędzy na gospodzie (#109–#113).</p>
        </article>
        <article id="rozdzial-19" class="chapter-card">
          <h3>Rozdział XIX. Wielki proces kryminalny o ukradzenie i połamanie krucyfiksu z kościoła w Rzeczycy Księżej (październik 1746, #114–#119)</h3>
          <p>Unikatowy blok dokumentów (#114–#119, <code>pag. 55–57v</code>) stanowi pełny zapis inkwizycji i czterech konfesat w sprawie kradzieży i połamania krucyfiksu z kościoła w Rzeczycy Księżej. Dnia <code>8 X 1746 r.</code> przed wójtem <strong>Szymonem Marszałkiem</strong> i ławnikami zeznali gospodarz dworski <strong>Sebastyan Bandos</strong>, parobek <strong>Maciey Skrzypek</strong> oraz <strong>Franciszek Mazurek</strong>, opisując odnalezienie prawej nogi od krucyfiksu w komorze u siostry <strong>Anny Łyżwiny</strong> oraz niezwykłe zatrzymanie się koni pod górką przy wywożeniu zboża (#114–#116).</p>
          <p>Wobec rozbieżnych zeznań dobrowolnych <strong>Katarzyny Dudkowej</strong> (starej niewiasty), <strong>Anny Łyżwiny</strong>, jej siostry <strong>Maryny</strong> i ojca <strong>Jana Skrzypka</strong> (#116–#118), sąd podał <code>19 X 1746 r.</code> Katarzynę Dudkową i Annę Łyżwinę na <strong>konfesaty poniewolne (tortury)</strong>, w których przyznały się do odłamania i skrobania nogi krucyfiksu w gorzałkę przeciw mężowi Anny, oczyszczając jednak rodziców i Marynę z zarzutu czarów i trucicielstwa (#119).</p>
        </article>
        <article id="rozdzial-20" class="chapter-card">
          <h3>Rozdział XX. Wyrok kryminalny na mocy Prawa Majdeburskiego, klemencja Ordynata T. A. Zamoyskiego oraz spory sąsiedzkie (październik 1746, #120–#125)</h3>
          <p>Dnia <code>20 X 1746 r.</code> sąd miejski kraśnicki z powództwa gromady Rzeczycy Księżej (<strong>Jan Surma</strong>, <strong>Stanisław Bryczek</strong>, <strong>Franciszek Skrzypek</strong>, <strong>Kasper Zigda</strong>, <strong>Jan Liska</strong>, <strong>Jakub i Grzegorz Krupkowie</strong>) skazał na mocy art. 17 Prawa Majdeburskiego <strong>Katarzynę Dudkową</strong> na ucięcie ręki i spalenie żywcem, <strong>Annę Łyżwinę</strong> na ucięcie ręki i ścięcie mieczem, <strong>Marynę Towarzyszową</strong> na <code>200</code> rózg i <code>3</code> niedziele pokuty krzyżem, a <strong>Jana Skrzypka</strong> uwolnił (#120–#121).</p>
          <p>Już następnego dnia (<code>21 X 1746 r.</code> w Wilkołazie) Komisarz Generalny <strong>Franciszek Grzymała Dzierżanowski</strong> z klemencyi Ordynata <strong>Tomasza Antoniego Zamoyskiego</strong> złagodził dekret: Dudkowa miała być ścięta mieczem z wolnymi rękami i dopiero po śmierci spalona, Łyżwina ścięta bez palenia, a Maryna ukarana raz <code>100</code> rózgami i godziną pokuty w kościele (#122). Partię zamykają manifestacja <strong>Saula Wigdorowicza</strong> przeciw <strong>Gerszonowi Aronowiczowi</strong> i kahałowi o zapis na kramnicę (#123–#124), kwitacja <strong>M. Jaraszkiewicza</strong> (#125) oraz skarga <strong>Efferki Nawrotowej</strong> na <strong>Pinkwasa Szmulowicza</strong> o zabudowanie muru po pożarze miasta (#125).</p>
        </article>"""


analytics_p5 = """
        <div class="card">
            <div class="card-header"><span>Karta 17 • Skany #101–#106 (VII–IX 1746)</span><span class="tag">Pożar / Kupcy z Węgier</span></div>
            <p><strong>Zakres:</strong> <code>pag. 48v–51</code>. Przysięga Sz. Jerszowskiego o rzeczy zaginione w pożarze, koszty pogrzebu S. Łysaka (<code>5 zł</code>), obdukcja tkacza z Rzeczycy Ziemiańskiej oraz zeznanie kupców z Węgier.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 18 • Skany #107–#113 (IX–X 1746)</span><span class="tag">Cudzołóstwo / Kaczorowska</span></div>
            <p><strong>Zakres:</strong> <code>pag. 51v–54v</code>. Wyrok <code>30</code> i <code>50</code> plag za cudzołóstwo w stodole, taksa kwatery <em>Kaczorowskiej</em> (<code>20 zł</code>) po ucieczce żony M. Jaraszkiewicza oraz bójka w cechu szewskim.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 19 • Skany #114–#119 (8–19 X 1746)</span><span class="tag">Świętokradztwo / Tortury</span></div>
            <p><strong>Zakres:</strong> <code>pag. 55–57v</code>. Pełne śledztwo w sprawie połamania krucyfiksu z kościoła w Rzeczycy Księżej: zeznania S. Bandosa, M. Skrzypka i F. Mazurka oraz 4 konfesaty (w tym tortury K. Dudkowej i A. Łyżwiny).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 20 • Skany #120–#125 (20–26 X 1746)</span><span class="tag">Klemencja Ordynata / Kramnica</span></div>
            <p><strong>Zakres:</strong> <code>pag. 58–61</code>. Wyrok śmierci wg Prawa Majdeburskiego i złagodzenie przez Komisarza F. Grzymałę Dzierżanowskiego (<code>21 X 1746</code>), spór o kramnicę S. Wigdorowicza oraz mur po pożarze miasta.</p>
        </div>"""


monograph_p6 = """
        <article id="rozdzial-21" class="chapter-card">
          <h3>Rozdział XXI. Wyderkaf z lat 1631 i 1638 na placach Giżycowskich oraz bójka o czapkę z poddanym z Pasieki (listopad 1746, #126–#133)</h3>
          <p>Na <code>pag. 61v–65</code> (#126–#133) rozstrzygnięto spór rodzinny <strong>Jędrzeja Przybylskiego</strong> z zięciem <strong>Józefem Łaską</strong> o chałupę i stajko (#126), obdukcję kowala <strong>Grzegorza Rycyka</strong> i jego żony przeciw <strong>Janowi Pachołkowi</strong> przy Synagodze (#126–#127) oraz roszczenie <strong>Michała Czerepaty [Sklepcarza]</strong> o zastawione przed pięciu laty ubrania po nieboszczce <strong>Maryannie Strzałkowskiej</strong> (#127, #129).</p>
          <p>Niezwykle cennym dokumentem historycznym jest dekret w sprawie wyderkafu od <code>100 zł</code> legowanego jeszcze w <code>1631 r.</code> przez Sławetnego <strong>Wojciecha Giżyca</strong> Janowi Małanowskiemu i Konwentowi Kraśnickiemu, a w <code>1638 r.</code> po sprzedaży spalonego placu <strong>Markowi Moskowiczowi</strong> za <code>1265 zł</code> przeniesionego na ogrody (posiadane w 1746 r. przez Burmistrza <strong>Szymona Szankiewicza</strong>): sąd uwolnił <strong>Szachnę Moskowicza</strong>, <strong>Leybusia Chaimowicza</strong> i <strong>Berka Moskowicza</strong>, nakazując Szankiewiczowi zwrot <code>69 zł 10 gr</code> zaległego czynszu (#127–#129). W tym samym tygodniu rozpatrzono też bójkę o czapkę między <strong>Maciejem Seperą</strong> z Rzeczycy Ziemiańskiej a <strong>Maciejem Frugą</strong> i poddanym ks. Przeora <strong>Kasprem Ablem</strong> z Pasieki (#130–#133).</p>
        </article>
        <article id="rozdzial-22" class="chapter-card">
          <h3>Rozdział XXII. Konotacja miedzi z Wilkołaza (1743), wywód genealogiczny z Budzynia i Leżajska oraz ugoda Szubartowskiego z Frugą (listopad 1746, #134–#140)</h3>
          <p>Na <code>pag. 65v–69</code> (#134–#140) obok bójki w gospodzie o zaginione pieniądze z kieszeni żupana <strong>Mikołaja Nowaczka</strong> (#134, #138–#140) i sprawy o rozlanie półsiódma garnca gorzałki przed <strong>Majerem Eliaszowiczem</strong> (#135–#136) wpisano dwa wyjątkowe dokumenty: rejestr wymiany starej i nowej miedzi gorzałczanej i piwnej z Wilkołaza z listopada <code>1743 r.</code> (#134) oraz uroczysty <strong>wywód genealogiczny</strong> złożony pod przysięgą przez <strong>Mateusza Szapawę</strong> i <strong>Annę Dąbrowczankę</strong> ze wsi Budzynia dla młodziana z Leżajska <strong>Stanisława Szotowicza</strong> i panny <strong>Zofii Dąbrowczanki</strong> (#137–#138).</p>
          <p>Po wyroku w sprawie kolejnej bójki w gospodzie (<code>4</code> i <code>6</code> grzywien na Bractwo Różańca Świętego, #136–#137), <strong>Jan Szubartowski</strong> i <strong>Maciej Fruga</strong> zawarli na <code>pag. 68</code> (#138) uroczystą <strong>ugodę pojednawczą</strong>, znosząc wszystkie dotychczasowe dekrety i apelację do Trybunału Zamoyskiego pod wadium <code>30 grzywien</code>.</p>
        </article>
        <article id="rozdzial-23" class="chapter-card">
          <h3>Rozdział XXIII. Bójka szabelna sługi plebańskiego oraz pchnięcie gnypem w cechu szewskim (listopad–grudzień 1746, #141–#146)</h3>
          <p>Na <code>pag. 69v–72</code> (#141–#146) zapisano zeznanie <strong>Franciszka Panczyka</strong> o bójce na tańcach u Jaskowej, gdzie sługa ks. Proboszcza <strong>Pan Łaski</strong> i <strong>Strzygowski</strong> dobyli szabel i poranili <strong>Grzegorza Jazdzyka</strong> (#141). Od <code>1 XII 1746 r.</code> księgę wypełnia dramatyczna sprawa w cechu szewskim: podczas kolacyi cechowej w domu <strong>Jana Okonia</strong> doszło do awantury, w której Okoń zranił gnypem szewskim <strong>Antoniego Szulcińskiego</strong> pod lewą łopatką (#141–#145).</p>
          <p>Po złożeniu rękojmi przez starszyznę cechową (<strong>Mikołaj Okoń</strong>, <strong>Wojciech Potokowicz</strong>, <strong>Michał Grymuza</strong>, <strong>Franciszek Panczyk</strong> — wszyscy podpisani znakami krzyża, #141–#142) i przesłuchaniu 4 świadków, sąd kompromisoryjny (w tym wójt z Zarzecza <strong>Bartłomiej Rzadkowski</strong>) skazał <code>7 XII 1746 r.</code> Jana Okonia na <code>16</code> grzywien cierpliwości dla Szulcińskiego, <code>5</code> grzywien sądowi, <code>3</code> funty wosku do ołtarza św. Anny i tydzień więzienia (#146).</p>
        </article>
        <article id="rozdzial-24" class="chapter-card">
          <h3>Rozdział XXIV. Zarzut przekupstwa wójta i pisarza, rozliczenie jastki Grymuzińskiej oraz Novus Annus 1747 (grudzień 1746 – styczeń 1747, #147–#150)</h3>
          <p>Na <code>pag. 72v–74</code> (#147–#150) <strong>Maciej Fruga</strong> oskarżył wójta <strong>Szymona Marszałka</strong> i pisarza <strong>Andrzeja Sadłowskiego</strong> o przyjęcie po <code>15 zł</code> od <strong>Berka Markowicza</strong> podczas komplanacyi, powołując się na świadectwo Burmistrza <strong>Szymona Szankiewicza</strong>, <strong>Mateusza Biegaya</strong> i Przeora ks. <strong>Szykowskiego</strong> (#147). Następnie sąd rozdzielił <code>20 zł</code> za jastkę szewską <em>Grymuzińską</em> kupioną przez <strong>Franciszka Panczyka</strong> między <strong>Andrzeja Sadłowskiego</strong> (<code>5 zł</code>), <strong>Michała Grymuzę</strong> (<code>5 zł</code>) i <strong>Marcina Kozę</strong> (<code>10 zł</code>, #147–#148) oraz nakazał przysięgę samo trzeci <strong>Kazimierzowi Ćwiekowi</strong> (#149).</p>
          <p>Wraz z otwarciem <strong>Novus Annus 1747</strong> (<code>pag. 74</code>, #150) oszacowano niebieski kontusz <strong>Wojciecha Żakowskiego</strong> na <code>18 zł</code>, arendarz mazanowski <strong>Sapsza Jakubowicz</strong> (podpis hebrajski) skwitował odbiór skradzionej krowy w obecności leśniczego klucza józefowskiego <strong>Jana Izdebskiego</strong>, a <strong>Samson Markowicz</strong> zaprotestował przeciw <strong>Mośkowi i Jakubowi Moskowiczom</strong> w sporze o arendę borzechowską.</p>
        </article>"""


analytics_p6 = """
        <div class="card">
            <div class="card-header"><span>Karta 21 • Skany #126–#133 (XI 1746)</span><span class="tag">Wyderkaf 1631/1638 / Czapka</span></div>
            <p><strong>Zakres:</strong> <code>pag. 61v–65</code>. Dekret w sprawie wyderkafu z <code>1631/1638 r.</code> (<code>1265 zł</code>, zwrot <code>69 zł 10 gr</code> L. Chaimowiczowi), kwitacja M. Czerepaty (<code>10 zł</code>) oraz bójka o czapkę z K. Ablem z Pasieki.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 22 • Skany #134–#140 (XI 1746; 1743)</span><span class="tag">Wywód z Leżajska / Miedź 1743</span></div>
            <p><strong>Zakres:</strong> <code>pag. 65v–69</code>. Konotacja miedzi z Wilkołaza (<code>1743 r.</code>), wywód genealogiczny z Budzynia i Leżajska (Szapawowie, Dąbrowczanki, Szotowicz) oraz ugoda J. Szubartowskiego z M. Frugą (wadium <code>30 grzywien</code>).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 23 • Skany #141–#146 (XI–XII 1746)</span><span class="tag">Rana gnypem / Cech szewski</span></div>
            <p><strong>Zakres:</strong> <code>pag. 69v–72</code>. Bójka szabelna sługi plebańskiego P. Łaskiego oraz proces o zranienie gnypem A. Szulcińskiego przez J. Okonia (rękojmia starszyzny cechowej, kompromis na <code>16</code> grzywien i <code>3</code> funty wosku).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 24 • Skany #147–#150 (XII 1746 – I 1747)</span><span class="tag">Novus Annus 1747 / Jastka</span></div>
            <p><strong>Zakres:</strong> <code>pag. 72v–74</code>. Zarzut przekupstwa wójta i pisarza (<code>30 zł</code>), podział <code>20 zł</code> za jastkę <em>Grymuzińską</em>, taksa kontusza (<code>18 zł</code>) oraz kwitacja hebrajska arendarza mazanowskiego Sapszy Jakubowicza.</p>
        </div>"""


monograph_p7 = """
        <article id="rozdzial-25" class="chapter-card">
          <h3>Rozdział XXV. Skradziony kielich kościelny, zabójstwo arendarza stróżskiego i kwit kamieniarzy (styczeń–marzec 1747, #151–#155)</h3>
          <p>Na <code>pag. 74v–76v</code> (#151–#155) sąd nakazał <strong>Janowi Okoniowi</strong> zwrot <code>5</code> tynfów <strong>Antoniemu Szulcińskiemu</strong> (#151), oszacował kożuch <strong>Józefa Radziwiła</strong> na <code>15 zł</code> (#152) oraz zapisał manifestację Przeora <strong>ks. Szymkowskiego</strong> przeciw <strong>Leybusiowej Boruchowiczowej Wdowie</strong> i jej synowi <strong>Izraelowi</strong> o przetrzymywanie kielicha kościelnego i <code>8</code>-funtowego talerza cynowego zastawionych przez Organiścinę Kraśnicką (#153). Równolegle <strong>Mortka Józefowicz</strong> zaprotestował przeciw szafarzowi konwentu <strong>Panu Łaskiemu</strong> o rozlanie spustu gorzałki w winiarni w niedzielę (#153–#154).</p>
          <p>Dramatycznym zapisem kryminalnym z dnia <code>14 II 1747 r.</code> jest prezentacja na czterech rogach miasta zwłok arendarza stróżskiego i kraśnickiego <strong>Jankiela Manuszewicza</strong>, zastrzelonego na drodze ze Stróży przez poddanego <strong>Pawła Oleszczyka</strong> (#154). Na <code>pag. 76–76v</code> (#154–#155) zapisano ponadto intromisję sznuru na Rokicinie za <code>24 zł</code>, kwit kamieniarzy na łączną sumę <code>87 zł 15 gr</code> wypłaconą przez Gubernatora <strong>Łozińskiego</strong> przez ręce wójta <strong>Sz. Marszałka</strong> (<code>6 III 1747</code>) oraz kopię listu Gubernatora ze Stróży zakazującego Starszym Synagogi samowolnego przeganiania Żydów.</p>
        </article>
        <article id="rozdzial-26" class="chapter-card">
          <h3>Rozdział XXVI. Długi ratalne Mośka Rzeźnika, Mogiłki Żydowskie i Uniwersał ze Zwierzyńca (marzec 1747, #156–#161)</h3>
          <p>Na <code>pag. 77–79v</code> (#156–#161) sąd rozstrzygnął spór <strong>Wojciecha Skałki</strong> z Pasieki z zięciem <strong>Maciejem Frugą</strong> o wniosek małżeński (#156) oraz rozłożył na raty długi mieszczan wobec <strong>Mośka Rzeźnika</strong> i <strong>Szachny Moskowicza</strong> (#156–#160), w tym wypuszczenie z więzienia <strong>J. Potokowicza</strong>, <strong>A. Dudka</strong> i <strong>W. Pefsoniaka</strong> po złożeniu obligacji ratalnych. Dokonano też intromisji ogrodu <em>Barankowiczowskiego</em> pod <strong>Mogiłkami Żydowskimi</strong> za <code>48 zł</code> (#159).</p>
          <p>W sporze <strong>Kazimierza Barankowicza</strong> (wspominającego dług <code>60 zł</code> swego dziada wobec <strong>Kamyka</strong>) z <strong>Maciejem Łapką</strong> o ćwierć <em>Kondupowską</em> na Piasku sąd wobec konsensu Komisarza <strong>Piotrowskiego</strong> odesłał sprawę do Komisarza Generalnego <strong>Franciszka Dzierżanowskiego</strong> (#160–#161) i wpisał kopię jego Uniwersału ze Zwierzyńca (<code>21 III 1747</code>) nakazującego kierować wszelkie pozwy wyłącznie do Zamku Zamoyskiego (#161).</p>
        </article>
        <article id="rozdzial-27" class="chapter-card">
          <h3>Rozdział XXVII. Testament ustny W. Grzymka, dyspozycja Pawła Jaudrela i pisarz z Urzędowa (marzec–kwiecień 1747, #162–#167)</h3>
          <p>Na <code>pag. 80–82v</code> (#162–#167) zapisano intromisję ogrodu <em>Nowackiego</em> za <code>60 zł</code>, proces <strong>Józefa Kopera</strong> ze wsi Pniowa o parę zabiedzonych wołów (#162), zeznania w sprawie bójki kobiet przy wodzie (#164) oraz wyrok przeciw zięciowi <strong>Walentemu Jordelowi [Lordelowi]</strong> za wybicie okna u teścia <strong>Jana Fissiera</strong> (#164–#165). W obecności Burmistrza <strong>W. Potokowicza</strong> i Ławnika <strong>M. Latoszowicza</strong> spisano ustny testament <strong>Wojciecha Grzymka</strong> (#163–#164) oraz dyspozycję majątkową <strong>Pawła Jaudrela</strong> dzielącego ćwierć z chałupą i piekarnią (<code>90 zł</code>) między zięciów <strong>Jana Marka</strong> i <strong>Michała Pefsoniaka</strong> (#165).</p>
          <p>Niezwykle interesującym aktem jest zaprzysiężone zeznanie i własnoręczny podpis <strong>Wojciecha Kłyszowskiego</strong>, Pisarza przysięgłego Miasta Urzędowa J.K.Mci, wezwanego przez <strong>Oszyię Moszkowicza</strong> i jego żonę <strong>Frandlę</strong> w sprawie przepisania kwitu na <code>1200 zł</code> na jarmarku w Urzędowie (#166–#167).</p>
        </article>
        <article id="rozdzial-28" class="chapter-card">
          <h3>Rozdział XXVIII. Działy gruntowe na Piasku i Górach, tartak w Józefowie i budowa domostwa Icka Jarosławskiego (kwiecień–maj 1747, #168–#175)</h3>
          <p>Na <code>pag. 83–86v</code> (#168–#175) zapisano dług <strong>Macieja Frugi</strong> na rzecz <strong>Wojciecha Busia</strong> i <strong>Łukasza Krzeszowskiego</strong> (<code>34 zł 15 gr</code> na niwce <em>Soleckiej</em>), dyspozycję <strong>Pawła Kudrela</strong> (#168), podział ćwierci na Piasku między <strong>Jakubem Bieleckim</strong> z żoną <strong>Łucyją</strong> a <strong>Kazimierzem Tokarskim</strong> (#168–#169) oraz intromisję ćwierci <em>Skulińskiej</em> na Górach za <code>45 zł</code> (#170).</p>
          <p>Ponadto rozstrzygnięto sprawę <strong>Saula Wigdorowicza</strong> z <strong>Wojciechem Tokarczykiem</strong> o <code>9 zł 29 gr</code> z dekretu z <code>1736 r.</code> (#170–#171), wysłuchano zeznań o rzeczach zaginionych podczas pożaru miasta z powództwa <strong>Judy Szmuklerza</strong> i jego żony <strong>Chawy</strong> (#172–#174), przesłuchano świadków <strong>Sapszyny Lewkowiczowej</strong> o drzewie tartym na tartaku w Józefowie (#173), wydano wyrok w sporze spadkowym dzieci <strong>Jana Kępy</strong> po zaginionym bracie <strong>Jakubie Kępie</strong> (#171–#172, #174–#175) oraz zapisano zeznanie cieśli o budowie domu <strong>Icka Jarosławskiego</strong> z drzewa 18–19-łokciowego (#175).</p>
        </article>"""


analytics_p7 = """
        <div class="card">
            <div class="card-header"><span>Karta 25 • Skany #151–#155 (I–III 1747)</span><span class="tag">Zabójstwo / Kielich / Kamieniarze</span></div>
            <p><strong>Zakres:</strong> <code>pag. 74v–76v</code>. Sprawa skradzionego kielicha kościelnego, prezentacja zwłok zamordowanego arendarza Jankiela Manuszewicza (<code>14 II 1747</code>), kwit kamieniarzy na <code>87 zł 15 gr</code> oraz list Gubernatora Łozińskiego.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 26 • Skany #156–#161 (III 1747)</span><span class="tag">Mogiłki Żydowskie / Zwierzyniec</span></div>
            <p><strong>Zakres:</strong> <code>pag. 77–79v</code>. Ratalne rozliczenia z Mośkiem Rzeźnikiem, intromisja ogrodu pod Mogiłkami Żydowskimi (<code>48 zł</code>) oraz Uniwersał F. Dzierżanowskiego ze Zwierzyńca (<code>21 III 1747</code>).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 27 • Skany #162–#167 (III–IV 1747)</span><span class="tag">Pisarz z Urzędowa / 1200 zł</span></div>
            <p><strong>Zakres:</strong> <code>pag. 80–82v</code>. Spór o woły ze wsi Pniowa, testament W. Grzymka, dyspozycja P. Jaudrela (<code>90 zł</code>) oraz zeznanie Pisarza przysięgłego z Urzędowa W. Kłyszowskiego o kwicie na <code>1200 zł</code>.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 28 • Skany #168–#175 (IV–V 1747)</span><span class="tag">Tartak Józefów / Pożar miasta</span></div>
            <p><strong>Zakres:</strong> <code>pag. 83–86v</code>. Działy gruntowe na Piasku i Górach (ćwierć <em>Skulińska</em> <code>45 zł</code>), inkwizycja o rzeczy z pożaru (J. Szmuklerz), tartak w Józefowie oraz budowa domu I. Jarosławskiego.</p>
        </div>"""


monograph_p8 = """
          <h3>Rozdział XXIX. Sprawa obyczajowa P. Pryczyńskiej i J. Szubartowskiego, bójki i apelacja do Trybunału Zamoyskiego (maj 1747, #176–#185)</h3>
          <p>Na <code>pag. 87–91v</code> (#176–#185) dokończono protestację <strong>Antoniego Szulcińskiego</strong> przeciw <strong>Maciejowi Latoszowiczowi</strong> o kopę żyta (#176), rozstrzygnięto dług <strong>Reiny Jazdzykowej Wdowy</strong> z <strong>Grzegorzem Pilaszkiewiczem</strong> na ogrodzie <em>Kępińskim alias Głowackim</em> (<code>8 zł</code>, #176) oraz dokonano taksy klina na niwkach na <code>50 zł</code> (#177).</p>
          <p>Głównym wątkiem maja <code>1747 r.</code> był gwałtowny spór między ławnikiem <strong>Janem Szubartowskim</strong> a córką burmistrza <strong>Szymona Szankiewicza</strong> — <strong>Petronellą Pryczyńską</strong> (#177–#185) o nocne wywabienie żony Szubartowskiego do chałupy <strong>Macieja Frugi</strong>, gdzie towarzysze <strong>Pan Radliński</strong> i <strong>Pan Modrzycki</strong> zgasili świece. Przesłuchano 11 świadków (m.in. majstra ciesielskiego <strong>Jakuba Słowińskiego</strong>), uniewinniono Pryczyńską, na co <strong>Grzegorzowa Pryczyńska</strong> złożyła kontrprotestację o słowa, że <em>„przez skoczkę poszła za mąż”</em> (#183). Spór przeniósł się na salę sądową, zakończył apelacją burmistrza Szankiewicza do Trybunału Zamoyskiego (#184) i stawieniem się Szubartowskiego <strong>samo siódm</strong> do przysięgi oczyszczającej (#185).</p>
          <h3>Rozdział XXX. Łąka kościelna za Groblą Grzebienną, kradzież owsa w winiarni i Uniwersał Ordynata Zamoyskiego (maj–czerwiec 1747, #186–#190)</h3>
          <p>Na <code>pag. 92–94</code> (#186–#190) zapisano obdukcję <strong>Jana Wiatrka</strong> pobitego przez <strong>Tomasza Rachonia</strong> (#186), wyrok <strong>Kazimierza Barankowicza</strong> przeciw <strong>Antoniemu Tokarczykowi</strong> o zdechłego wołu (<code>20 zł</code>, #187) oraz proces ks. proboszcza <strong>Melaniego Jakuba Matczyńskiego</strong> o wypasienie łąki kościelnej za <em>Groblą Grzebienną</em> (#187–#188).</p>
          <p>Winiarze <strong>Eliasz Moskowicz</strong> i jego żona <strong>Necha</strong> wygrali sprawę przeciw <strong>Stanisławowi Bałassie</strong> i paserowi <strong>Matyaszowi Strazniczkowi</strong> o kradzież owsa (<code>30 zł</code> i <code>8 grzywien</code>, przy taksie żupana, jupki, kożucha i wieprzka na <code>51 zł</code>, #188–#190). Ponadto wpisano <strong>Uniwersał Ordynata Tomasza Antoniego Zamoyskiego</strong> z Michałowa (<code>10 VI 1747</code>) nakazujący wsiom parafii kraśnickiej zwózkę kamienia na murowanie nowego <strong>Kościółka Ducha Przenayświętszego w Kraśniku</strong> (#190).</p>
          <h3>Rozdział XXXI. Bójka mularzy (architekt Kolumbani), dział spadkowy Szubartowskich i kaftan z habitu (czerwiec 1747, #190–#197)</h3>
          <p>Na <code>pag. 94v–97v</code> (#191–#197) rozstrzygnięto bójkę w gospodzie między mularzami (<strong>Pawłem Mularzem</strong>, <strong>Michałem Żołnierzem</strong>, <strong>Janem Mularzem</strong>, <strong>Jakubem Cieślą</strong>) a braćmi <strong>Grzegorzem</strong> i <strong>Antonim Pilaszkiewiczami</strong> oraz <strong>Józefem Radziwiłem</strong> (sprawę Jana Mularza odesłano do <strong>Imć Pana Kolumbaniego Architekta</strong>, #190–#192). Bracia <strong>Jan</strong> i <strong>Wojciech Szubartowscy</strong> wygrali dział majątku po rodzicach i bracie <strong>Tomaszu</strong> przeciw bratu <strong>Adamowi Szubartowskiemu</strong> (po <code>50 zł</code> spłaty przy <code>295 zł</code> wydatków, apelacja do Komisarza, #192–#193).</p>
          <p>Ponadto zapisano rezygnację <strong>Marcina Pawlasa</strong> ze wsi Suchyni ze spadku po wuju <strong>Wawrzyńcu Wiatrku</strong> za <code>50 zł</code> na rzecz <strong>Pawła</strong> i <strong>Jadwigi Bieńków</strong> (podpis krzyżem, #193–#194), wyrok <strong>Semy Sapszynowej</strong> przeciw <strong>Wawrzyńcowi Wróblowi</strong> o <code>11 trąb</code> tartego drzewa (#195), inkwizycję na instancję przeora ks. <strong>Józefa Szymkowskiego</strong> o kaftan z dobrego sukna falendyszowego (habitu) kupiony przez <strong>Szłamę</strong> u krawca <strong>Wulwa</strong> (#196) oraz spór <strong>Franciszka Kosidły</strong> z <strong>Kazimierzem Pilaszkiewiczem</strong> o młot i szynę żelaza (#197).</p>
          <h3>Rozdział XXXII. Kupcy z Jędrzychowa, tumult w Blinowie przeciw ks. Pikulskiemu i manifestacja szewca Przechurskiego (lipiec 1747, #198–#200)</h3>
          <p>Na <code>pag. 98–99</code> (#198–#200) przeor ks. <strong>Józef Szymkowski</strong> prezentował dwa wieprze zakupione w Kraśniku i oświadczył się w Józefowie przed wójtem <strong>Antonim</strong> oraz kupcami <strong>Dąbrowskim</strong> i <strong>Ziobrowskim</strong> w asyście wójta kraśnickiego <strong>Szymona Mayzałka</strong> (#198). Kupcy z obrusami ze wsi Jędrzychowa (podległej kasztelanowi wojnickiemu <strong>Panu Czernemu</strong>): <strong>Stanisław Mleczko</strong>, <strong>Jakub Matecki</strong> i <strong>Józef Matecki</strong> odebrali w Kraśniku od <strong>Jakuba Stachowicza</strong> powierzone płótna, ręczniki i serwety przeworskie oraz fałszywego czerwonego złotego (#198–#199).</p>
          <p>Zapisano także dramatyczną protestację i obdukcję proboszcza urzędowskiego ks. <strong>Franciszka Pikulskiego</strong> oraz urzędników miasta Urzędowa <strong>Bartłomieja Chudego</strong> i <strong>Walentego Gruchalskiego</strong> (z parobkiem <strong>Piotrem Kowalowskim</strong>) przeciw <strong>Bartłomiejowi Kozaczkowi</strong> synowi Starego Kozaczka ze wsi Blinowa o ciężkie pobicie kijmi ku zgorszeniu nacji chrześcijańskiej i żydowskiej (#199–#200), a także manifestację szewca <strong>Jana Przechurskiego</strong> przeciw deputatowi Trybunału Zamoyskiego <strong>Mikołajowi Okoniowi</strong> o niesłuszny zarzut kradzieży czerwonych złotych (#200).</p>
"""

analytics_p8 = """
        <div class="card">
            <div class="card-header"><span>Karta 29 • Skany #176–#185 (V 1747)</span><span class="tag">Sprawa Pryczyńskiej / Samo siódm</span></div>
            <p><strong>Zakres:</strong> <code>pag. 87–91v</code>. Taksa klina (<code>50 zł</code>), proces ławnika J. Szubartowskiego z P. Pryczyńską i burmistrzem Sz. Szankiewiczem (11 świadków), apelacja do Trybunału Zamoyskiego i stawienie się samo siódm.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 30 • Skany #186–#190 (V–VI 1747)</span><span class="tag">Uniwersał Zamoyskiego / Winiarnia</span></div>
            <p><strong>Zakres:</strong> <code>pag. 92–94</code>. Łąka kościelna za Groblą Grzebienną (ks. Matczyński), kradzież owsa w winiarni E. Moskowicza (<code>30 zł</code>) oraz Uniwersał Ordynata T. A. Zamoyskiego o zwózce kamienia na Kościółek Ducha Św.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 31 • Skany #191–#197 (VI 1747)</span><span class="tag">Mularze Kolumbaniego / Kaftan z habitu</span></div>
            <p><strong>Zakres:</strong> <code>pag. 94v–97v</code>. Bójka z mularzami architekta Kolumbaniego, spór spadkowy braci Szubartowskich (<code>295 zł</code> wydatków), rezygnacja M. Pawlasa z Suchyni (<code>50 zł</code>) oraz inkwizycja o kaftan z habitu sukiennego.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 32 • Skany #198–#200 (VII 1747)</span><span class="tag">Jędrzychów / Tumult w Blinowie</span></div>
            <p><strong>Zakres:</strong> <code>pag. 98–99</code>. Odbiór płócien i serwet przeworskich przez kupców z Jędrzychowa (J. Stachowicz), tumult w Blinowie i pobicie ks. F. Pikulskiego oraz urzędników urzędowskich, manifestacja J. Przechurskiego.</p>
        </div>"""


monograph_p9 = """
          <h3>Rozdział XXXIII. Ćwierć Zyśkowska, oczyszczenie J. Przecławskiego przed cechem szewskim i zabójstwo na jarmarku (lipiec–sierpień 1747, #201–#210)</h3>
          <p>Na <code>pag. 99v–105</code> (#201–#210) rozstrzygnięto spór o ćwierć <em>Zyśkowską</em> na Piasku po testamencie <strong>Jakuba Zyśki</strong> między <strong>Tomaszem Młynarczykiem</strong> (z żoną <strong>Ewą de gente Rymarzówną</strong>) a <strong>Józefem Troyczakiem</strong> (taksa gruntu na <code>60 zł</code> i nawozu na <code>28 zł</code>, dopłata <code>30 zł</code> ponad <code>30 zł</code> oddane Bractwu Różańca Świętego i intromisja za łączną sumę <code>70 zł</code>, #201–#204).</p>
          <p>W sprawie pomówienia szewca <strong>Jana Przecławskiego</strong> i jego żony <strong>Maryanny de gente Okoniówny</strong> o kradzież <code>2</code> czerwonych złotych deputowano burmistrza <strong>Antoniego Terykowskiego</strong> i pisarza <strong>Andrzeja Sadowskiego</strong> do Sobieszczan, gdzie szlachcic potwierdził niewinność Przecławskich, dzięki czemu cały cech szewski oczyścił ich z zarzutu (#203–#206). Ponadto zapisano kompromis <strong>Wojciecha Wilczyńskiego</strong> z sierotą <strong>Ewą Tokarzówną</strong> o ćwierć <em>Tokarzowską</em> (#206), manifestacje <strong>Kazimierza Dąbskiego</strong> i pocztowego <strong>Michała Cichońskiego</strong> przeciw <strong>Franciszkowi Potokowiczowi</strong> (#207), zabójstwo <strong>Jacka Kaczyńskiego</strong> ze Stróży podczas jarmarku <code>15 VIII 1747 r.</code> (#208) oraz zapis dożywotni <strong>Maryanny Przecławskiej</strong> na rzecz męża i małoletnich dzieci z drugiego małżeństwa z <strong>Pawłem Zychowskim</strong> (#210).</p>
          <h3>Rozdział XXXIV. Tumult u Rabina, wypłata 1528 zł P. Grabkowskiemu i proces o czarostwo z rusznicą (wrzesień–październik 1747, #211–#215)</h3>
          <p>Na <code>pag. 105v–107v</code> (#211–#215) starszy kraśnicki <strong>Icek Jarosławski</strong> oraz arendarz dzierzkowski <strong>Mortha Izraelowicz</strong> wnieśli protestację przeciw <strong>Leyzorowi Nawrotowiczowi</strong> i jego matce <strong>Esterce Nawrotowej</strong> o znieważenie u Rabina podczas poboru podatku od arendarzy wiejskich (#211). Starsi Synagogi <strong>Berek Abramowicz</strong> i <strong>Icek Jarosławski</strong> wraz z <strong>Saulem Wigdorowiczem</strong> wypłacili w domu wójta <strong>Szymona Marszałka</strong> W. Imć Panu <strong>Grabkowskiemu</strong> sumę <code>1528 zł</code> oraz <code>29</code> czerwonych złotych (#213), a także potwierdzono wykup domostwa przez <strong>Icka Oszyiowicza</strong> od <strong>Leybusia Ayzykowicza</strong> za <code>500 zł</code> (#215).</p>
          <p>Szczególne znaczenie obyczajowe ma proces pracowitego <strong>Jana Skrzypka</strong> z Rzeczycy przeciw <strong>Józefowi Gęsce</strong> o pobicie, zabranie rusznicy i zarzut czarostwa — świadek <strong>Tomasz Łyżwa</strong> zeznał, że podczas polowania na ptaki na polach podleskich Skrzypek po trafieniu do celu w chojce kreślił na niej palcem i szeptał, mówiąc <em>„niechaj tu kto chce strzela to mi nic zrobią”</em> (#213–#215).</p>
          <h3>Rozdział XXXV. Ugoda M. Okonia z zięciem, bójka pocztowego Cichońskiego i prezentacja szkła H. Mickowicza (październik–listopad 1747, #216–#221)</h3>
          <p>Na <code>pag. 108–110v</code> (#216–#221) rozstrzygnięto sprawę <strong>Mośka Rzeźnika</strong> ze <strong>Stanisławem Zdybiem</strong> o skóry (#216), spisano długi zmarłej <strong>Marty Tokarskiej</strong> (#216), sądzono długi <strong>Chaimowej Wdowy</strong> z <strong>Józefem Kozą</strong> (przysięga w bóżnicy na Rodale, #217) oraz <strong>Lewkowej Wdowy</strong> z <strong>Michałem Posoniakiem</strong> (apelacja do Sądów Komisarskich, #218).</p>
          <p>Dnia <code>6 XI 1747 r.</code> deputat <strong>Mikołaj Okoń</strong> zawarł ugodę ze swym zięciem <strong>Janem Przecławskim</strong> i córką <strong>Maryanną</strong> pod wadium <code>10 grzywien</code> (#218). Wpisano także wyrok w bójce pocztowego <strong>Pana Cichońskiego</strong> z <strong>Wojciechem Łukowskim</strong> (odesłanie skargi na pocztowego do <strong>Imć Pana Kapitana</strong>, #219), obdukcję gumiennego ze Stróży <strong>Bartłomieja Błaszczyka</strong> (#220) oraz szczegółowy inwentarz potłuczonego szkła, słoików z lekarstwami (m.in. żywe srebro) i zaginionych towarów kupca <strong>Herszka Mickowicza</strong> (#221).</p>
          <h3>Rozdział XXXVI. Bójka u M. Jabłońskiego, chałupka przy łaźni żydowskiej i pierwsze akty z 1748 r. (listopad 1747 – styczeń 1748, #222–#225)</h3>
          <p>Na <code>pag. 111–112v</code> (#222–#225) oszacowano zastawiony u <strong>Izraela Leybusiowicza</strong> kontusz <strong>Jędrzeja Potokowicza</strong> na <code>6 zł</code>, rozstrzygnięto spór braci <strong>Grzegorza</strong> i <strong>Józefa Jazdzyków</strong> o pas i siekierę (#222) oraz przesłuchano świadków (<strong>Kazimierza Surowiaka</strong> i <strong>Macieja Bryczka</strong>) w bójce u <strong>Macieja Jabłońskiego</strong>, skazując <strong>Wojciecha Ćwieka</strong> na grzywny i dzień w kłódce na nodze za pobicie <strong>Kazimierza Skatki</strong> i żony <strong>Macieja Frugi</strong> (#222–#224).</p>
          <p>W grudniu <code>1747 r.</code> dokonano intromisji <strong>Jana</strong> i <strong>Ewy Cielejów</strong> do ćwierci <em>Rymarzowskiej</em> na Zarzeczu (<code>60 zł</code>) oraz <strong>Michała</strong> i <strong>Agnieszki Posoniaków</strong> do chałupki z ogródkiem za furtką pod miastem przy <em>Łaźni Żydowskiej</em> (<code>50 zł</code>, #224). Pierwsze wpisy z <code>1748 r.</code> (#224–#225) przynoszą kwitację <strong>Antoniego Świetlińskiego</strong> dla macochy <strong>Maryanny Świetlińskiej</strong> oraz wyrok w sprawie pobicia i kradzieży butów chłopów z Dzierzkowic (<strong>Józefa Prasaka</strong> i <strong>Pawła Michałka</strong>) przez <strong>Bartłomieja Zdybia</strong>.</p>
"""

analytics_p9 = """
        <div class="card">
            <div class="card-header"><span>Karta 33 • Skany #201–#210 (VII–VIII 1747)</span><span class="tag">Cech szewski / Zabójstwo na jarmarku</span></div>
            <p><strong>Zakres:</strong> <code>pag. 99v–105</code>. Ćwierć <em>Zyśkowska</em> (<code>70 zł</code>), delegacja do Sobieszczan i oczyszczenie J. Przecławskiego przed cechem szewskim, zabójstwo J. Kaczyńskiego ze Stróży na jarmarku <code>15 VIII 1747 r.</code></p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 34 • Skany #211–#215 (IX–X 1747)</span><span class="tag">1528 zł / Zarzut czarostwa</span></div>
            <p><strong>Zakres:</strong> <code>pag. 105v–107v</code>. Tumult u Rabina, wypłata <code>1528 zł</code> i <code>29</code> cz. zł P. Grabkowskiemu, wykup domostwa za <code>500 zł</code> oraz proces J. Skrzypka z J. Gęską o rusznicę i czarostwo przy strzelaniu do celu.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 35 • Skany #216–#221 (X–XI 1747)</span><span class="tag">Ugoda M. Okonia / Towar H. Mickowicza</span></div>
            <p><strong>Zakres:</strong> <code>pag. 108–110v</code>. Przysięga w bóżnicy na Rodale, ugoda deputata M. Okonia z zięciem J. Przecławskim, bójka pocztowego Cichońskiego oraz inwentarz szkła i lekarstw H. Mickowicza.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 36 • Skany #222–#225 (XI 1747 – I 1748)</span><span class="tag">Łaźnia Żydowska / Przełom 1748 r.</span></div>
            <p><strong>Zakres:</strong> <code>pag. 111–112v</code>. Bójka u M. Jabłońskiego (kłódka na nodze), intromisja przy <em>Łaźni Żydowskiej</em> (<code>50 zł</code>), kwitacja A. Świetlińskiego oraz pierwsze wpisy z <code>1748 r.</code></p>
        </div>"""


monograph_p10 = """
          <h3>Rozdział XXXVII. Egzamin zabójcy Pawła Oszkapa, spory wymiarowe M. Abramowicza i monopol szynku wina (styczeń–kwiecień 1748, #226–#234)</h3>
          <p>Na <code>pag. 113–117</code> (#226–#234) wyjątkową wartość źródłową ma obszerny <strong>egzamin Pawła Oszkapa</strong> z <code>8 II 1748 r.</code> (#227–#229), w którym zabójca arendarza stróżskiego <strong>Jankiela Manuszewicza</strong> opisał krok po kroku narastający konflikt o długi gorzałczane i miodowe (wzm. Żyd <strong>Chełfasz</strong> i <code>8 zł</code> za garnek miodu), egzekucję na wsi, odebranie gorzałki przed chrzcinami chorej żony, bezskuteczną skargę u <strong>Pana Podstarościego</strong> we dworze oraz zasadzkę w tarninie przy gościńcu z fuzją nabitą fleyłuchem.</p>
          <p>Ponadto rozstrzygnięto rozliczenia wymiarowe i miodowe <strong>Mortka Abramowicza</strong> z <strong>Wojciechem Łakowskim</strong> (<code>13 zł 22 gr</code>, #231–#233) i <strong>Janem Cielejem</strong> (<code>18 zł 20 gr</code> przy karcie na <code>45 zł</code> kapitału, #233), sprawę pocztowego <strong>Łukasza Głowackiego</strong> przeciw <strong>Tomaszowi Rachoniowi</strong> o zerwany targ pola za <code>46 zł</code> (decyma <code>1 zł</code> do <em>Kolegiaty Sandomierskiej</em>, #231), protestację <strong>Abela Moskowicza</strong> przeciw <strong>Litmanowi Gutmanowiczowi</strong> o monopol szynku wina pod rygorem <code>500 grzywien</code> (#233–#234) oraz kwitację <strong>Jana Kępy</strong> dla <strong>Franciszka Potokowicza</strong> z połowy niwki <em>Potokowiczowskiej</em> (<code>32 zł 15 gr</code>, #234).</p>
          <h3>Rozdział XXXVIII. Działy spadkowe Russakowej i Wardęzyny, sukcesja Rymarzów i ugoda Łyssaków (kwiecień–maj 1748, #235–#240)</h3>
          <p>Na <code>pag. 117v–120</code> (#235–#240) <strong>Marcin</strong> i <strong>Zofia Ćwiekowie</strong> sprzedali kwaterę <em>Kępińską</em> na Piasku <strong>Michałowi</strong> i <strong>Zofii</strong> za <code>20 zł</code> (#236), a <strong>Kazimierz Młynarski</strong> otrzymał <code>6-letnią</code> libertację od podatków miejskich (#236). W sporach rodzinnych dokonano podziału majątku sióstr <strong>Katarzyny Russakowej Wdowy</strong> i <strong>Agnieszki Wardęzyny</strong> (#236–#238), rozstrzygnięto sprawę <strong>Macieja Łyssaka</strong> przeciw <strong>Wawrzyńcowi Starobracikowi</strong> o ćwierć <em>Starobratowską</em> (#237) oraz spisano ugodę <strong>Teresy Łyssakowej Wdowy</strong> z pasierbem <strong>Maciejem Łyssakiem</strong> o ogród <em>Kępiński</em> na Podzamczu (#240).</p>
          <p>Ważnym dokumentem genealogicznym jest także komplanacja spadkowa po <strong>Sebastyanie Rymarzu</strong> (ojcu Pawła, Bartłomieja i Marcina) między <strong>Marcinem Rymarczykiem</strong> a bratową <strong>Gertrudą Rymarzową Wdową</strong> (<code>15 zł</code> dopłaty przy kwaterze na Zarzeczu, #238–#239) oraz wyrok <strong>Ewy Potokowiczowej Wdowy</strong> przeciw <strong>Agnieszce Insłowińskiej Wdowie</strong> o przekazanie <code>18 zł 22 gr</code> Przeorowi ks. <strong>Józefowi Szymkowskiemu</strong> na Msze św. (#235).</p>
          <h3>Rozdział XXXIX. Postrzelenie poddanej z Popkowic przez czeladnika z Bełżyc i kontrakt cyrulika (maj 1748, #241–#245)</h3>
          <p>Na <code>pag. 120v–122v</code> (#241–#245) przeprowadzono dział majątku <strong>Zofii Dubajowej Wdowy</strong> z synami <strong>Sebastyanem</strong> (<code>120 zł</code>) i <strong>Józefem</strong> (#241). Podczas jarmarku <code>13 V 1748 r.</code> wędrowny czeladnik szewski z Bełżyc <strong>Jan Woytowicz</strong>, próbując rusznicy z Rzeczycy Księżej, postrzelił w plecy poddaną ze wsi Popkowic <strong>W. Imć Pana Woronicza</strong> Stolnika Bracławskiego; za zgodą administratora <strong>Antoniego Zatorszewskiego</strong> czterej mieszczanie kraśniccy poręczyli za niego z więzienia, a rodzice <strong>Maciej</strong> i <strong>Jadwiga Woytowiczowie</strong> wystawili obligację (#243–#244).</p>
          <p>Wpisano również unikatowy <strong>kontrakt cyrulika żydowskiego</strong> (podpis hebrajski, #244–#245), który podjął się wykurowania postrzelonej kobiety do gruntu za <code>54 zł</code> (<code>27 zł</code> zaliczki i <code>27 zł</code> po wygojeniu, plus <code>6 zł</code> na wikt). Ponadto rozstrzygnięto sprawę żołnierza skarbowego <strong>Pana Grabowskiego</strong> i <strong>Saula Wigdorowicza</strong> przeciw <strong>Jadwidze Tokarczykowej Wdowie</strong> za dwukrotne naplucie w twarz Saulowi (#245).</p>
          <h3>Rozdział XL. Sprawa Cechu Płócienniczego, kwitacja szlachcica K. Trzcińskiego i bójka u Mortka Żyda (maj–czerwiec 1748, #246–#250)</h3>
          <p>Na <code>pag. 123–125</code> (#246–#250) wydano wyrok w bójce pocztowego <strong>Antoniego Krzewskiego</strong> z <strong>Wojciechem Ćwiekiem</strong>, synami <strong>Marcina Ćwieka</strong> i <strong>Maciejem Latoszowiczem</strong> (zakład <code>5 grzywien</code> na nocne hałasy przedmieszczan, #245–#246) oraz wpisano manifestację arendarza <strong>Hendrela Leyzorowicza</strong> przeciw <strong>Ablowi Moskowiczowi</strong> o odbicie kłódki ze sklepu zamkniętego przez żołnierzy (#246–#247).</p>
          <p>Cechmistrz kunsztu płócienniczego <strong>Maciej Latoszowicz</strong> zaskarżył braci cechowych o bezprawne złożenie go z urzędu i próbę odebrania przywilejów cechu (#248–#249), szlachcic <strong>Kazimierz Trzciński</strong> skwitował <strong>Kisiela Lewkowicza</strong> na <code>32 zł</code> z zagubionego membranu (#249), a inkwizycja z <code>7 VI 1748 r.</code> ujawniła szczegóły bójki w gospodzie <strong>Mortka Żyda</strong> między <strong>Wojciechem Pełką</strong>, <strong>Maciejem Latoszowiczem</strong> i <strong>Ćwiekami</strong> (#250).</p>
"""

analytics_p10 = """
        <div class="card">
            <div class="card-header"><span>Karta 37 • Skany #226–#234 (I–IV 1748)</span><span class="tag">Egzamin P. Oszkapa / Monopol wina</span></div>
            <p><strong>Zakres:</strong> <code>pag. 113–117</code>. Pełne zeznanie zabójcy P. Oszkapa (sprawa arendarza J. Manuszewicza), rozliczenia miodowe M. Abramowicza oraz protestacja A. Moskowicza o monopol wina (<code>500 grzywien</code>).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 38 • Skany #235–#240 (IV–V 1748)</span><span class="tag">Działy spadkowe / Libertacja</span></div>
            <p><strong>Zakres:</strong> <code>pag. 117v–120</code>. Dział Russakowej i Wardęzyny, komplanacja po S. Rymarzu (<code>15 zł</code>), ugoda T. Łyssakowej z pasierbem oraz <code>6-letnia</code> libertacja K. Młynarskiego.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 39 • Skany #241–#245 (V 1748)</span><span class="tag">Postrzelenie w Popkowicach / Cyrulik</span></div>
            <p><strong>Zakres:</strong> <code>pag. 120v–122v</code>. Dział Dubajów (<code>120 zł</code>), wypadek z rusznicą na jarmarku (czeladnik J. Woytowicz z Bełżyc) oraz kontrakt cyrulika żydowskiego na leczenie postrzelonej (<code>54 zł</code>).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 40 • Skany #246–#250 (V–VI 1748)</span><span class="tag">Cech Płócienniczy / K. Trzciński</span></div>
            <p><strong>Zakres:</strong> <code>pag. 123–125</code>. Złożenie cechmistrza M. Latoszowicza przez Cech Płócienniczy, kwitacja szlachcica K. Trzcińskiego (<code>32 zł</code>) oraz bójka u Mortka Żyda.</p>
        </div>"""


monograph_p11 = """
          <h3>Rozdział XLI. Sprawa o bezprawne zamknięcie w domu, ugoda Bąków po postrzeleniu i kłótnia praczek nad rzeką (czerwiec 1748, #251–#257)</h3>
          <p>Na <code>pag. 125v–128v</code> (#251–#257) skazano <strong>Antoniego Zanieckiego</strong> za bezprawne zamknięcie żony <strong>Marcina Ćwieka</strong> na skobel w swoim domu (#251–#252), rozstrzygnięto sprawę spadkową <strong>Marcina Rymarza</strong> przeciw bratowej <strong>Gertrudzie Rymarzowej Wdowie</strong> (ustępując wdowie <code>5 zł</code> z <code>15 zł</code>, #252–#253) oraz wpisano kopię ugody z <code>31 V 1748 r.</code> w domu wójta <strong>Szymona Marszałka</strong>, mocą której <strong>Szczepan Bąk</strong> i jego postrzelona żona <strong>Zofia</strong> ze wsi Popkowic (przy administratorze <strong>Antonim Zakrzewskim</strong>) skwitowali czeladnika <strong>Jana Woytowicza</strong> za <code>50 zł</code> odszkodowania (#253).</p>
          <p>Barwny obraz obyczajowy przynosi inkwizycja z powództwa <strong>Wojciecha Busia</strong> (zeznania <strong>Katarzyny Tokarzowej Wdowy</strong> i <strong>Agnieszki Boguciny</strong>, #254–#255) o kłótnię praczek nad rzeką między żoną Busia <strong>Ewą</strong>, <strong>Ćwiekównami</strong> i <strong>Pawlicką</strong>. Ponadto <strong>Mosiek Abramowicz</strong> z synem <strong>Wulwem Moskowiczem</strong> zaprotestował przeciw byłemu zięciowi bakałarzowi <strong>Wulwowi Ickowiczowi</strong> o sfałszowanie karty na plac po pożarze (#255–#256), a <strong>Franciszek Potokowicz</strong> wygrał spór z <strong>Piotrem Potokowiczem</strong> o zastaw klina <em>Kossykowskiego</em> (<code>10 zł 22 gr</code>, #256–#257).</p>
          <h3>Rozdział XLII. Chłosta za grzech, areszt domu Chaji Jaskowej i spory cechowe (czerwiec–sierpień 1748, #258–#265)</h3>
          <p>Na <code>pag. 129–132v</code> (#258–#265) odnotowano serię obdukcji i sporów: <strong>Jankiela Abramowicza</strong> z <strong>Janem Wiatrkiem</strong> (#258), służącej <strong>Pana Dąbrowskiego</strong> z <strong>Franciszkiem Barankowiczem</strong> (#258), <strong>Agnieszki Insłowińskiej Wdowy</strong> z <strong>Grzegorzem Pilaszkiewiczem</strong> (#258) oraz bójkę w gospodzie <strong>Wawrzyńca Posoniaka</strong>, w której żona Pilaszkiewicza pobiła własnego męża kijem (#259–#260). Sąd odnotował także apelację szlachcianki <strong>Pani Błażejowskiej</strong> do Trybunału w sporze z pannami <strong>Heleną</strong> i <strong>Maryanną Strzałkowskimi</strong> o <code>6</code> talarów bitych (#260).</p>
          <p>Dnia <code>6 VII 1748 r.</code> wydano surowy wyrok obyczajowy przeciw parobkowi <strong>Szymona Szankiewicza</strong> <strong>Matyaszowi</strong> i służącej <strong>Katarzynie</strong> za 4-letnie pożycie, skazując oboje na chłostę po <code>100</code> rózg (#261). <strong>Ayzyk Jaskowicz</strong> i <strong>Wulw Moskowicz</strong> zaaresztowali dom matki <strong>Chaji Jaskowej Wdowy</strong> (#261), <strong>Łucya Młynarka</strong> sądziła bójkę świąteczną u Mordka (#261–#262), <strong>Mortha Józefowicz</strong> odzyskał <code>26 zł</code> za narowistą krowę od <strong>Jędrzeja Rzadkowskiego</strong> (#263), <strong>Jakub Rzeźnik</strong> dochodził <code>32 zł 15 gr</code> od <strong>Jana Wiatrka</strong> (#263–#264), a cechmistrz płócienniczy <strong>Łukasz Krzeszowski</strong> zaprotestował przeciw <strong>Maciejowi Bryczkowi</strong> o znieważenie całego cechu (#264).</p>
          <h3>Rozdział XLIII. Wyrok plag za kradzież siana, sprawa skóry ze zdechłej krowy i droga do Rzeczycy (sierpień–wrzesień 1748, #266–#270)</h3>
          <p>Na <code>pag. 133–135</code> (#266–#270) w sprawie <strong>Pana Plitańskiego</strong> przeciw <strong>Tomaszowi Rachoniowi</strong> o nocną kradzież siana przez syna (rozpoznanego po porzuconej czapce) sąd skazał młodocianego sprawcę na <strong>30 plag publicznie na śród miasta</strong>, a ojca na grzywny do Kaplicy Matki Najświętszej Różańcowej i sądowi za zaparcie się czapki (#266).</p>
          <p>Ponadto rozstrzygnięto sprawę <strong>Jędrzeja Stolarza</strong> z <strong>Łukaszem Macalem</strong> (#267), dług <strong>Leybusia Chaimowicza</strong> wobec <strong>Wawrzyńca Jazdzyka</strong> z karty sprzed <code>15</code> lat (<code>32 zł</code> + <code>8 zł</code> prowizji, #267–#268), szkodę <code>50</code> snopów w tatarce <strong>Grzegorza Jazdzyka</strong> (#268–#269), dochodzenie <strong>Cechu Kunsztu Szewskiego</strong> przeciw żonie <strong>Wawrzyńca Posoniaka</strong> o zdejmowanie skóry ze zdechłej krowy (#268), bójkę <strong>Kazimierza Ćwieka</strong> z <strong>Szymonem Marcem</strong> i <strong>Józefem Jazdzykiem</strong> (#269–#270) oraz wyrok na <strong>Wawrzyńca Wróbla</strong> za zastąpienie drogi publicznej administratorowi Rzeczycy Księżej <strong>Józefowi Żołędziowi</strong> (#270).</p>
          <h3>Rozdział XLIV. Sprzedaż ławki w Bóżnicy Białogłowskiej i kompromis Grzymków (wrzesień–październik 1748, #270–#275)</h3>
          <p>Na <code>pag. 135v–137v</code> (#271–#275) odnotowano sprzedaż ławki w <strong>Bóżnicy Białogłowskiej Kraśnickiej</strong> przez <strong>Kicię de gente Adama Moskowicza</strong> (w asystencji opiekuna <strong>Giersyna Catowicza</strong>) Niewiernym <strong>Szachnie Moskowiczowej</strong> i <strong>Peszli de gente Faywłównie Nisinowiczównie</strong> za <code>190 zł</code> (#270–#271). <strong>Mosiek Rzeźnik</strong> wygrał <code>12 zł</code> za zaginioną krowę od <strong>Jazdzykowej Wdowy</strong> (#271–#272), wicecechmistrz <strong>Marcin Morel</strong> zaskarżył <strong>Lewka Piekarza</strong> o najście na dom (#272), a towarzysz <strong>Imć Pan Malanowski</strong> apelował w sprawie obmowy ze strony <strong>Anny Zdybiówny</strong> (#272).</p>
          <p>Rozstrzygnięto również spór <strong>Franciszka Potokowicza</strong> z <strong>Józefem Gęską</strong> i <strong>Sebastyanem Pawlickim</strong> o <code>35</code> snopów żyta (#273), skazano <strong>Szymona Jerszowskiego</strong> na <code>3 zł</code> za zabitego wieprzaka <strong>Antoniego Szulcińskiego</strong> (#274), spisano szczegółowy kompromis spadkowy <strong>Katarzyny Grzymkowej Wdowy</strong> z pasierbem <strong>Grzegorzem Grzymkiem</strong> co do ćwierci <em>Groszkowskiej</em> i ogrodu na Błoniu (#274–#275) oraz sądzono spory <strong>Jana Szubartowskiego</strong> z <strong>Szymonem Jerszowskim</strong> (#273, #275) i <strong>Pana Strzygowskiego</strong> z <strong>Katarzyną Kępiną</strong> (#275).</p>
"""

analytics_p11 = """
        <div class="card">
            <div class="card-header"><span>Karta 41 • Skany #251–#257 (VI 1748)</span><span class="tag">Ugoda Bąków / Kłótnia praczek</span></div>
            <p><strong>Zakres:</strong> <code>pag. 125v–128v</code>. Zamknięcie żony M. Ćwieka na skobel, ugoda Szczepana i Zofii Bąków po postrzeleniu w Popkowicach (<code>50 zł</code>), kłótnia praczek nad rzeką oraz spór Mośka Abramowicza z bakałarzem W. Ickowiczem.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 42 • Skany #258–#265 (VI–VIII 1748)</span><span class="tag">100 rózg / Chaja Jaskowa</span></div>
            <p><strong>Zakres:</strong> <code>pag. 129–132v</code>. Kara <code>100</code> rózg za grzech parobka Matyasza i Katarzyny, areszt domu Chaji Jaskowej Wdowy, sprawa o narowistą krowę (<code>26 zł</code>) oraz protestacja Cechu Płócienniczego przeciw M. Bryczkowi.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 43 • Skany #266–#270 (VIII–IX 1748)</span><span class="tag">30 plag / Cech Szewski</span></div>
            <p><strong>Zakres:</strong> <code>pag. 133–135</code>. Kara <code>30</code> plag na śród miasta za nocną kradzież siana (P. Plitański vs T. Rachoń), dług z karty sprzed <code>15</code> lat (L. Chaimowicz), inkwizycja Cechu Szewskiego i zastąpienie drogi J. Żołędziowi.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 44 • Skany #271–#275 (IX–X 1748)</span><span class="tag">Ławka w bóżnicy / Grzymkowie</span></div>
            <p><strong>Zakres:</strong> <code>pag. 135v–137v</code>. Sprzedaż ławki w Bóżnicy Białogłowskiej (<code>190 zł</code>), najście L. Piekarza na M. Morela, sprawa towarzysza Malanowskiego z A. Zdybiówną oraz kompromis spadkowy K. Grzymkowej z G. Grzymkiem.</p>
        </div>"""


monograph_p12 = """
          <h3>Rozdział XLV. Zamiana gruntów na Piasku, sprawa spadkowa Cielejów i ugoda na Zarzeczu (październik–grudzień 1748, #276–#285)</h3>
          <p>Na <code>pag. 138–142v</code> (#276–#285) rozstrzygnięto protestacje <strong>Jana Szubartowskiego</strong> z <strong>Szymonem Krzeszowskim [Jerszowskim]</strong> (#276) oraz dokonano dobrowolnej zamiany gruntów między <strong>Katarzyną Russakową Wdową</strong> (z bratem <strong>Jakubem Zimniakiem</strong>) a <strong>Agnieszką Wardęzyną</strong> (z mężem <strong>Joachimem Karabułem</strong>) wg dekretu komisarskiego z <code>28 VI 1747 r.</code> (#276–#277). Arendarka kraśnicka <strong>Wechowa Janklo Wdowa</strong> wniosła manifestację przeciw zięciowi <strong>Lipce Zysmanowiczowi</strong> z Zamościa o kradzież <code>400 zł</code> ze skrzyni po śmierci jej córki i syna (#277).</p>
          <p>Obszerny cykl wpisów dotyczy sukcesji po braciach <strong>Cielejach</strong> i wuju <strong>Szymonie Szczygle</strong> (kwatery w ćwierci <em>Szczygłowskiej</em>, chałupa za <code>30 zł</code>, stodoła i <code>50</code> dni orania) między <strong>Janem</strong> i <strong>Maciejem Cielejami</strong>, <strong>Anną Cielejówną</strong> (z matką <strong>Zofią Rodzenkową</strong>) a <strong>Wojciechem Ćwiekiem</strong>, zakończony kompromisem z <code>16 XI 1748 r.</code> (#278–#280, #282–#283). Ponadto <strong>Paweł Biegay</strong> ustąpił dożywocia <strong>Jakubowi Rzadkowskiemu</strong> (#281), <strong>Wojciech Kępka</strong> wygrał <code>14 zł</code> zasług od <strong>Grzegorza Rycerza</strong> (#284), a <strong>Maciej Łyssak</strong> zawarł ugodę z <strong>Katarzyną Tokarczykową Wdową</strong> o ćwierć <em>Starobratowską</em> na Zarzeczu (#283–#285).</p>
          <h3>Rozdział XLVI. Pełne akta kryminalne i wyrok śmierci w sprawie zabójstwa arendarza Jankiela Manuszewicza (8–9 II 1748, #286–#300)</h3>
          <p>Na końcu księgi (<code>pag. 143–150</code>, #286–#300) wpisano w całości bezcenny zespół dokumentów kryminalnych z procesu <strong>Pawła Oszkapa [Oszkapka]</strong> ze Stróży o zamordowanie arendarza stróżskiego i kraśnickiego <strong>Jankiela Manuszewicza</strong> (z dnia <code>8–9 II 1748 r.</code>):</p>
          <ul>
            <li><strong>Trzy dobrowolne konfessaty oskarżonego</strong> (#286–#290): szczegółowy życiorys sprawcy (bartnik u teścia <strong>Wawrzyńca Dyaka</strong>, syn <strong>Macieja/Józefa Oszkapka</strong>), narastający konflikt o długi gorzałczane i miód u <strong>Chełfasza</strong>, odebranie wódki po chrzcinach, bezskuteczna skarga u <strong>Pana Łozińskiego</strong> we dworze, odmowa kul u kowala <strong>Szymka/Szymona Rycerza</strong> i zasadzka w tarninie przy gościńcu.</li>
            <li><strong>Inkwizycje obu stron i Examen cyrulika</strong> (#291–#295): zeznania żony <strong>Maryanny</strong>, matki <strong>Anny</strong>, teścia <strong>Wawrzyńca Dyaka</strong>, młynarza <strong>Kazimierza Krzyżaka</strong>, kowala <strong>Szymona Rycerza</strong>, drwala <strong>Krzysztofa Morawskiego</strong>, poranionego miernika <strong>Lewka Abramowicza</strong>, <strong>Sdala Berkowicza</strong>, <strong>Wawrzyńca Starobranta</strong> oraz cyrulika <strong>Jakuba Synaja</strong> (kula za kością pod prawą piersią, zgon po <code>14</code> dniach).</li>
            <li><strong>Sentencja ostateczna</strong> (#295–#300): obszerny wywód prawny cytujący <em>Praxis rerum criminalium</em> <strong>Jodoka Damhoudera</strong>, <em>Porządek</em> <strong>Bartłomieja Groickiego</strong>, <em>Speculum Saxonum</em> i <em>Jus Municipale</em> — sąd podkreśla równość ochrony życia Żyda jako bliźniego (<em>„non occides”</em>) i skazuje <strong>Pawła Oszkapa</strong> na <strong>ścięcie mieczem sprawiedliwości</strong> przez kata (<em>S. Sprawiedliwości Exekutor</em>), uwalniając całkowicie jego teścia <strong>Wawrzyńca Dyaka</strong>.</li>
          </ul>
          <h3>Rozdział XLVII. Nowy Rok 1749, ostatnie sprawy z 1755 r., nota Sądu Pokoju z 1827 r. i metryka końcowa (1748–1959, #301–#306)</h3>
          <p>Końcowe karty woluminu (<code>pag. 153–155</code>, #301–#306) otwierają wpisy z <code>XII 1748 r.</code> i <strong>Nowego Roku 1749</strong> (#301–#303): skarga o pobicie idących z kolędy w św. Szczepan (#301), ugoda <strong>Wechny Chaimowej</strong> z zięciem <strong>Lipką Zysmanowiczem</strong> przy depozycie u starszego synagogi <strong>Pinkwasa Szmulowicza</strong> (#301–#302), manifestacja <strong>Sierka Leybusiowicza</strong> przeciw <strong>Mortkowi Abramowiczowi</strong> o podstępny areszt na jarmarku w Zaklikowie (#302) oraz sprzedaż sznura na <em>Rokicinie</em> przez wójta <strong>Szymona Marszałka</strong> i <strong>Małgorzatę</strong> <strong>Andrzejowi Piotrowskiemu</strong> za <code>29 zł</code> (#303).</p>
          <p>Na <code>pag. 154–154v</code> (#303–#304) wpisano późniejszy wyrok z <code>12 XI 1755 r.</code> (podpisany przez pisarza <strong>Konopackiego</strong>) w sprawie <strong>Jakuba Cieślaka</strong> z Rybit przeciw <strong>Eliaszowi Izraelowiczowi</strong> o pobicie i pomówienie o kradzież konia. Tom zamyka urzędowa nota rewizyjna <strong>Sądu Pokoju Powiatu Kraśnickiego</strong> z <code>14 VII 1827 r.</code> (podpis sędziego <strong>J. Dolińskiego</strong>, #305) oraz metryka końcowa mikrofilmu nr <code>110365</code> z <strong>AP Lublin</strong> z <code>26 X 1959 r.</code> (#306).</p>
          <h3>Rozdział XLVIII. Aneks Badawczy i Podsumowanie Całości Woluminu J32 (100% — 306/306 skanów)</h3>
          <p>Pełna edycja cyfrowa <strong>Jednostki 32</strong> (<em>Księga ogólna wójtowsko-ławnicza [czystopis]</em>, nr tomu <code>16</code>, sygn. <code>35/40/0/1/32</code>, <code>306</code> skanów) przyniosła łącznie <strong>865 unikalnych profili genealogicznych</strong> (<code>0</code> duplikatów, <code>100%</code> pokrycia onomastycznego w <code>2505</code> wzmiankach źródłowych). Księga dokumentuje życie prawne, gospodarcze i społeczne Kraśnika oraz okolicznych wsi (Stróża, Popkowice, Rzeczyca, Dzierzkowice, Wilkołaz, Suchynia, Rybite, Blinów) w latach <code>1745–1749, 1755</code> — od uniwersałów Ordynata Tomasza Antoniego Zamoyskiego i budowy kościółka Ducha Św. przez architekta Kolumbaniego, przez spory cechowe, inwentarze majątkowe i kontakty handlowe z Józefowem, Zaklikowem, Urzędowem i Jędrzychowem, aż po kompletny proces kryminalny z <code>1748 r.</code> oparty na prawie magdeburskim i traktatach Jodoka Damhoudera.</p>
"""

analytics_p12 = """
        <div class="card">
            <div class="card-header"><span>Karta 45 • Skany #276–#285 (X–XII 1748)</span><span class="tag">Sukcesja Cielejów / 400 zł Wechowej</span></div>
            <p><strong>Zakres:</strong> <code>pag. 138–142v</code>. Zamiana gruntów Russakowej i Wardęzyny, manifestacja Wechowej o <code>400 zł</code> przeciw L. Zysmanowiczowi, kompromis Cielejów z W. Ćwiekiem oraz ugoda M. Łyssaka na Zarzeczu.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 46 • Skany #286–#294 (8–9 II 1748)</span><span class="tag">Konfessaty P. Oszkapa / Cyrulik J. Synay</span></div>
            <p><strong>Zakres:</strong> <code>pag. 143–147</code>. Pełne zeznania zabójcy Pawła Oszkapa, przesłuchania rodziny, kowala Sz. Rycerza, młynarza K. Krzyżaka, miernika L. Abramowicza oraz cyrulika Jakuba Synaja.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 47 • Skany #295–#300 (9 II 1748)</span><span class="tag">Wyrok śmierci / Prawo Magdeburskie</span></div>
            <p><strong>Zakres:</strong> <code>pag. 147v–150</code>. Sentencja ostateczna skazująca P. Oszkapa na ścięcie mieczem sprawiedliwości z powołaniem na <em>Speculum Saxonum</em> i Jodoka Damhoudera; uniewinnienie W. Dyaka.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 48 • Skany #301–#306 (1749–1959)</span><span class="tag">1749, 1755, 1827 • 100% Woluminu</span></div>
            <p><strong>Zakres:</strong> <code>pag. 153–155</code> i metryka końcowa. Kolęda <code>1749 r.</code>, sprawa J. Cieślaka z Rybit (<code>1755 r.</code>), nota Sądu Pokoju J. Dolińskiego (<code>1827 r.</code>) oraz metryka AP Lublin (<code>1959 r.</code>).</p>
        </div>"""

monograph_html = mono_p1 + monograph_p2 + monograph_p3 + monograph_p4 + monograph_p5 + monograph_p6 + monograph_p7 + monograph_p8 + monograph_p9 + monograph_p10 + monograph_p11 + monograph_p12
analytics_html = anal_p1 + analytics_p2 + analytics_p3 + analytics_p4 + analytics_p5 + analytics_p6 + analytics_p7 + analytics_p8 + analytics_p9 + analytics_p10 + analytics_p11 + analytics_p12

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
        "Księga ogólna wójtowsko-ławnicza (czystopis, 1745–1749, 1755) • Partie 1–12 (100% woluminu • skany 1–306 z 306) • Sygn. 35/40/0/1/32"
    )
    .replace(
        "Rozdziały I–XL (Kompletna Monografia)",
        "Rozdziały I–XLVIII (Kompletna Monografia)"
    )
    .replace(
        "<span>👥</span> Baza Genealogiczna &amp; Słownik Nazwisk",
        "<span>👥</span> Baza Genealogiczna & Słownik Nazwisk"
    )
    .replace(
        "Wersja kompletna (248 / 248 skanów, Partie 1–10)",
        "Wersja kompletna (306 / 306 skanów, Partie 1–12)"
    )
    .replace(
        "Archiwum Państwowe w Lublinie • Sygn. 35/40/0/1/28z • Akta miasta Kraśnika (1742–1743)",
        "Archiwum Państwowe w Lublinie • Sygn. 35/40/0/1/32 • Akta miasta Kraśnika (1745–1749, 1755)"
    )
    .replace(
        "Partie 1–10: 237 / 237 skanów (100% woluminu: metryki, oprawa, fol. 1r–119v) • AP Lublin • AP Lublin",
        "Partie 1–12: 306 / 306 skanów (100% woluminu: metryki, okładka, pag. 1–155) • AP Lublin"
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
