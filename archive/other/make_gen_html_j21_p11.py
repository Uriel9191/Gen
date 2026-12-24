# -*- coding: utf-8 -*-
with open("generate_j21_html_part10_authentic.py", "r", encoding="utf-8") as f:
    src = f.read()

src = src.replace("main_data_j21_part10.json", "main_data_j21_part11.json")
src = src.replace("gen_data_j21_part10.json", "gen_data_j21_part11.json")
src = src.replace("Partie 1–10 (skany 1–250 z 606)", "Partie 1–11 (skany 1–275 z 606)")
src = src.replace("Partie 1–10: skany 1–250 z 606 (fol. 1r–123v) • AP Lublin", "Partie 1–11: skany 1–275 z 606 (fol. 1r–137r) • AP Lublin")

new_chapters = """        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XLI: Wklejona Replika J. Grudzienia, Spór z A. Cymbalistą oraz Sprzedaże Słodowni i Domów z Wyderkafem (skany 251–256)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 124r–126v</code> otwiera wklejona mniejsza kartka z repliką procesową <strong>Jana Grudzienia</strong> oraz wzajemnymi protestacjami <strong>Sobestiana Studzickiego</strong> i <strong>Andrzeja Maciejewskiego alias Cymbalisty</strong> o pobicie w gospodzie i wybicie zębów (<code>#251–#252</code>). Na skanach <code>#253</code> i <code>#255–#256</code> zapisano dwie ważne transakcje nieruchomościami z udziałem ludności żydowskiej: <strong>Walenty Kołodziej</strong> z żoną <strong>Anną</strong> sprzedali słodownię za Bramą Lubelską nad rzeką ku szpitalowi św. Ducha Żydowi <strong>Markowi Chai</strong> za <code>150 złp</code>, natomiast <strong>Wojciech Kofranowic</strong> z żoną <strong>Jadwigą</strong> sprzedali swój dom Żydowi <strong>Heliaszowi Korzennikowi</strong> za <code>250 złp</code> z przejęciem przez nabywcę ciężaru wyderkafowego <code>50 złp</code> (<code>3,5 złp</code> rocznie) na rzecz <strong>Bractwa Różańcowego</strong>.</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XLII: Świadkowie Bójki na Jarmarku, Spór o Łąkę Z. Dzierzbowej i Rozliczenie po Macieju Krawcu (skany 257–262)</h2>
          <div class="chapter-content">
            <p>Na skanie <code>#257</code> czterej świadkowie (Żyd <strong>Berek</strong>, sługa radziecki <strong>Jakub Bobowski</strong>, <strong>Jan Niedźwionek</strong> oraz <strong>Maryna Dukowa</strong>) zeznali z instancji <strong>Benedykta Kowala</strong> o jego kłótni z <strong>Maciejem Pielaszkiewiczem</strong> o skradzione buty i uderzeniu laską na jarmarku. Na <code>#258–#259</code> sąd rozstrzygnął spór wdowy <strong>Zofii Dzierzbowej</strong> z <strong>Pawłem Stankowskim</strong> o łąkę trzymaną w zastawie za <code>40 złp</code>. Z kolei na <code>#260</code> (<code>fol. 129v</code> — brak klatki <code>128v/129r</code> w mikrofilmie) wdowa <strong>Magdalena Soptowa</strong> i córka <strong>Anna Krawcówna</strong> pokwitowały Żyda <strong>Moszka</strong> z wypłaty <code>20 złp</code> po zmarłym <strong>Macieju Krawcu</strong>, a na <code>#262</code> <strong>Piotr Ogonek alias Kołodziej</strong> sprzedał słodownię Żydowi <strong>Markowi Chai</strong> za <code>150 złp</code> z czynszem <code>3 złp 15 gr</code> Bractwu Różańcowemu.</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XLIII: Napaść z Siekierą Jakuba Wardęgi na Brata oraz Proces Bractwa Różańcowego z Walentym Dubielem (skany 263–270)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 131r–134v</code> przynoszą obdukcję ran Żydówki <strong>Baranowej</strong> oraz sprawę <strong>J. C. Siemianowskiego</strong> przeciw czeladzi <strong>Mateusza Ćwikły</strong> o kradzież sukien podczas pożaru (<code>#263</code>). Szczególny wymiar mają trzy zeznania kobiet (<strong>Dorota Jacikowa</strong>, <strong>Jadwiga Jędrzejowska</strong>, <strong>Zofia Mazurkowa</strong>) w sprawie gwałtownego najścia <strong>Jakuba Wardęgi</strong> z siekierą na dom rodzonego brata <strong>Wojciecha Wardęgi</strong> (<code>#264</code>), zakończonego na <code>#270</code> wyrokiem więzienia w wieży, <code>10 grzywien</code> dla sądu i <code>30 grzywien</code> dla poszkodowanego brata. Równolegle na <code>#267–#269</code> rozegrał się wieloetapowy proces <strong>Bractwa Różańcowego</strong> przeciwko <strong>Walentemu Dubielowi</strong> o <code>100 złp</code> wyderkafu na placu w rynku po zmarłym <strong>Michale Dubielu</strong>.</p>
          </div>
        </article>

        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XLIV: Pobicie Dziecka przez J. Babaka oraz Alibi Opolskie W. Karaskiego w Sprawie o Podpalenie (skany 271–275)</h2>
          <div class="chapter-content">
            <p>Końcowe skany Partii 11 (<code>fol. 135r–137r</code>) dokumentują sprawę <strong>Łukasza Cielaka</strong> przeciwko <strong>Józefowi Babakowi</strong> o pobicie małego dziecka na ulicy: na podstawie zeznań <strong>Doroty Szulowej</strong>, służącej <strong>Małgorzaty</strong> i <strong>Piotra Tokarza</strong> (<code>#272</code>) sąd skazał Babaka na 3 niedziele więzienia i <code>3 grzywny</code> pod zakładem <code>20 grzywien</code> (<code>#273</code>). Równocześnie na <code>#271, #274–#275</code> wpisano głośną protestację <strong>Wojciecha Karaskiego</strong> przeciwko Żydowi <strong>Szmulowi</strong> i <strong>Ryfce</strong> o bezpodstawne posądzenie o podłożenie ognia podczas pożaru Kraśnika — pięciu świadków (m.in. wdowa <strong>Maryna Kwiatkowa</strong>, ławnik <strong>Tomasz Pąskowicz</strong>, <strong>Marianna Dąbrowska</strong> i <strong>Wojciech Kogay</strong>) potwierdziło, że Karaski przebywał tego dnia na jarmarku w <strong>Opolu Lubelskim</strong>.</p>
          </div>
        </article>'''"""

assert "        </article>'''\n\nanalytics_html" in src, "Nie znaleziono kotwicy monografii!"
src = src.replace("        </article>'''\n\nanalytics_html", new_chapters + "\n\nanalytics_html", 1)

new_cards = """        </article>

        <article class="analytic-card">
          <h2 class="card-title">⛪ 41. Gospodarka Bractwa Różańcowego: Wyderkafy na Nieruchomościach Żydowskich i Rynkowych (skany #255–#256, #262, #267–#269)</h2>
          <div class="card-content">
            <p>Trzy niezależne wpisy ukazują rolę <strong>Bractwa Różańcowego</strong> przy kościele farnym jako kluczowego wierzyciela hipotecznego: przy sprzedaży domu przez <strong>W. Kofranowica</strong> Żydowi <strong>Heliaszowi Korzennikowi</strong> oraz słodowni przez <strong>P. Ogonka</strong> Żydowi <strong>Markowi Chai</strong> nabywcy żydowscy przejmowali obowiązek płacenia rocznego czynszu wyderkafowego (<code>3 złp 15 gr</code>), a <strong>Walenty Dubiel</strong> został zobowiązany do spłaty prowizji od <code>100 złp</code> na placu w rynku.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🪓 42. Konflikt Braterski i Surowa Ochrona Domu: Najście Jakuba Wardęgi z Siekierą (skany #264, #270)</h2>
          <div class="card-content">
            <p>Sprawa <strong>Wojciecha Wardęgi</strong> przeciwko rodzonemu bratu <strong>Jakubowi</strong> za najście na dom z siekierą ukazuje wysoką wartość zeznań sąsiedzkich kobiet (<strong>D. Jacikowa</strong>, <strong>J. Jędrzejowska</strong>, <strong>Z. Mazurkowa</strong>) oraz surowość wyroku za naruszenie miru domowego (więzienie w wieży, <code>10 grzywien</code> dla sądu i <code>30 grzywien</code> odszkodowania dla brata).</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">👶 43. Ochrona Dzieci w Sądownictwie Miejskim: Wyrok na Józefa Babaka (skany #271–#273)</h2>
          <div class="card-content">
            <p>Proces z powództwa <strong>Łukasza Cielaka</strong> przeciwko <strong>Józefowi Babakowi</strong> o bezpodstawne pobicie małego dziecka na ulicy zakończył się po przesłuchaniu 3 świadków (w tym służącej <strong>Małgorzaty</strong> u P. Tokarza) karą <code>3 niedziel</code> więzienia, <code>3 grzywien</code> dla sądu i wysokim zakładem pokoju <code>20 grzywien</code>.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">🔥 44. Alibi Jarmarczne z Opola Lubelskiego i Posądzenie o Podpalenie Kraśnika (skany #271, #274–#275)</h2>
          <div class="card-content">
            <p>Zeznania pięciu świadków (m.in. ławnika <strong>Tomasza Pąskowicza</strong> i <strong>Wojciecha Kogaya</strong>) oczyszczające <strong>Wojciecha Karaskiego</strong> z zarzutów Żyda <strong>Szmula</strong> i <strong>Ryfki</strong> o podłożenie ognia dokumentują zarówno pamięć wielkiego pożaru Kraśnika i pomoc księży z klasztoru w ratowaniu dobytku, jak i kontakty handlowe mieszczan z jarmarkiem w <strong>Opolu Lubelskim</strong>.</p>
          </div>
        </article>

        <article class="analytic-card">
          <h2 class="card-title">📌 Aneks Badawczy Partii 11 (skany #251–#275, fol. 124r–137r)</h2>
          <div class="card-content">
            <p><strong>Zakres:</strong> <code>25</code> skanów (łącznie <code>275 / 606</code> skanów jednostki; w tym wklejona mniejsza karta <code>fol. 124r–124v</code> na <code>#251–#252</code> oraz brak klatki <code>fol. 128v/129r</code> przed <code>fol. 129v</code> na <code>#260</code>), <code>861</code> unikalnych profili genealogicznych (<code>1773</code> wzmianki), <code>0</code> duplikatów tożsamości, <code>100%</code> synchronizacji wariantów onomastycznych. Wyróżniono warianty paleograficzne (m.in. <em>Maciejewski [Cymbalista]</em>, <em>Gąsiorek [Gąsiorkiewicz?]</em>, <em>Chmielowa [Chaiowa?]</em>, <em>Maśka [Maśko?]</em>, <em>Kofranowic [Kafrankowic?]</em>, <em>Soptowa [Sobkowa?]</em>, <em>Sandomierski [Sandomirski?]</em>, <em>Ćwikła [Cwikła?]</em>, <em>Trybałowa [Trybulka?]</em>, <em>Sławicki [Kielich?]</em>, <em>Cielak [Cieląg?]</em>).</p>
          </div>
        </article>'''"""

assert "        </article>'''\nmain_data_json" in src, "Nie znaleziono kotwicy kart analitycznych!"
src = src.replace("        </article>'''\nmain_data_json", new_cards + "\nmain_data_json", 1)

with open("generate_j21_html_part11_authentic.py", "w", encoding="utf-8") as f:
    f.write(src)

print("Zapisano generate_j21_html_part11_authentic.py")
