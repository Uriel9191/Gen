#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 31 (skany #751-#775) — Pełna transkrypcja dyplomatyczna Jednostki 26
(fol. 368r-380r, lata 1732, 1736-1737).
Tworzy main_data_j26_part31.json na bazie main_data_j26_part30.json.
"""

import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990198"

with open("main_data_j26_part30.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

assert len(main_data) == 750, f"Oczekiwano 750 skanów, jest {len(main_data)}"

part31_scans = [
    {
        "nr_skanu": 751,
        "pagina": "fol. 368r",
        "data_rok": "1732",
        "osoby_i_podmioty": "[Szymon Szankiewicz / Szymon Szankiewicz], [Maryanna Piaseczanka / Maryanna de gente Piaseczonka], [Jan Fijałkowski / Jasiowi Fijałkowiczowi], [Stanisław Myśliwiec / Stanisława Mysliwca], [Augustyn Piotrowczyk / Augustyna Piotrowczyka], [Marcinowa Kępina / Marcinowa Kepina]",
        "kategoria": "Kwitacja / Inkwizycja",
        "opis_pozycji": "Wszyta karta z 1732 r.: kwitacja Jana Fijałkowicza (z podpisem i znakiem krzyża) dla burmistrza Szymona Szankiewicza i Maryanny Piaseczanki z odbioru 20 zł (10 zł według testamentu ojca i 10 zł po macosze dla dwojga dzieci) oraz kasacja karty u Stanisława Myśliwca; poniżej inkwizycja z instancji Augustyna Piotrowczyka (zeznanie Marcinowej Kępiny o wynoszeniu w nocy przez jej męża i syna Jakuba z stodoły Augustyna worków ze zbożem i mieszaniu pszenicy z tatarką).",
        "kwoty": "20 zł (10 zł + 10 zł)",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "lat kilkanascie temu w Roku Ninieyszym 1732 [lub 1736?]...\n"
            "Sukcessorow Sławetny Szymon Szankiewicz Burmistrz Kr[a]\n"
            "snicki y Maryanna de gente Piaseczonka Małżonkowie\n"
            "do tey że Niwki pomienioney Niwki Piaseckiey Temuż po\n"
            "mienionemu Jasiowi Fijałkowiczowi Summę Wyrażoną Oddali\n"
            "to iest Jemu Według Testamentu Oyca iego Złotych\n"
            "10 a Macosze na dwoie dzieci pozostałych Złotych 10\n"
            "Z ktorego Odebrania pomienionego Sław: Szymona Szan\n"
            "kiewicza y Maryannę Małżonkę iego y Sukcessorow iego\n"
            "Kwituie kartę zas ktorą miał w Zastawie u Ucciwego\n"
            "Stanisława Mysliwca ktorego w Oddaniu co wziął był\n"
            "we wszystkim uspokoił y wprowizyi ktora to karta żadnego\n"
            "Waloru miec niepowinna Na co iako się mu stało Zado\n"
            "syc y Macosze iego Swą ręką własną iako pisac nieumieię\n"
            "tny Znak Krzyża Swiętego położył +\n"
            "Jan Fijałkowicz\n\n"
            "Actum Crasnicij Coram Officio Consulari Feria\n"
            "Quinta ante Dominicam Laetare Proxima 1732 Anno\n"
            "Na Affektacyą Ucciwego Augustyna Piotrowczyka Wysłuchana iest\n"
            "Inkwizycyia Ktorey Inkwizycyi iest tenor takowy\n"
            "1mus Testis Ucciwa Marcinowa Kepina tacto pectore recognovit Że\n"
            "Widziała w Jesieni co Jeiey Mąż z Synem Swym Jakubem Wyniesli\n"
            "od Stodoły Augustynowey Obadwa niesli w Workach ale niewiem\n"
            "co niesli czyli Zyto czyli inne zboże Z ktoremi Workami szli\n"
            "drogą ku Miastu com to widziała gdyz na ten czas noc była\n"
            "Widoczna y Miesiąc swicił także y o tym wiem że po dwa razy\n"
            "siejąc Pszenicę y Tatarkę to w bruzdy tego Zboża powsypował y lor\n"
            "ce zarosił\n\n"
            "Sub Eodem Actu\n"
            "Po Wysłuchaney Inkwizycyi pomieniony Augustyn Piotrowczyk"
        ),
    },
    {
        "nr_skanu": 752,
        "pagina": "fol. 368v",
        "data_rok": "1732",
        "osoby_i_podmioty": "[Augustyn Piotrowczyk / Augustyn], [Józef Szymański / Jozef], [Agnieszka Powązkówna / Agnieszka de gente Powązowna?], [Stanisław Myśliwiec / Stanisławowi Mysliwcowi], [Anna Tokarzówna / Annie de gente Tokarzownie], [Szymon Szankiewicz / Szymon Szankiewicz], [Szymon Marszałek / Szymon Marszałek], [Andrzej Zdybiowicz / Andrzey Zdybiowicz], [Mikołaj Okuń / Mikołay Okun], [Andrzej Sadowski / Andrzey Sadowski], [Andrzej Gawlik / Andrzeia Gawlika], [Adamowa Wilczyńska / Adamową Wilczynską], [Wojciech Wilczyński / Woyciecha], [Antoni Wilczyński / Antoniego]",
        "kategoria": "Protestacja / Intromisja / Dekret",
        "opis_pozycji": "Dokończenie protestacji Augustyna Piotrowczyka z 1732 r. (wzmianka o ziarnie w korcu); intromisja połowy niwki zwanej Szlachecka (na Przedmieściu, wedle drugiej połowy i Służyńskiej) sprzedanej przez sławetnego Józefa [?] i Agnieszkę Powązkównę Stanisławowi Myśliwcowi i Annie Tokarzównie za 50 zł (obecni Szymon Szankiewicz, Szymon Marszałek, Andrzej Zdybiowicz burmistrzowie, Mikołaj Okuń deputat Trybunału Zamojskiego, Andrzej Sadowski pisarz, Andrzej Gawlik sługa miejski); poniżej wyrok w sprawie wdowy Adamowej Wilczyńskiej o podział gruntów i dobytku między synów Wojciecha i Antoniego oraz dwie córki Zofię i Mariannę/Katarzynę.",
        "kwoty": "50 zł (połowa niwki Szlacheckiej)",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "protestował się ... ... ...\n"
            "po Złotych 19 Pszenicę y Tatarkę po Zło: 10 ...\n"
            "w Korcu poradzić ... protestant pamiętaiąc ...\n"
            "szat aż ... ... ... zeby mogł byc z niemi ...\n\n"
            "Actum Crasnicij Coram Officio Consulari Feria\n"
            "Tertia post Dominicam Laetare Proxima 1732do Anno\n"
            "Intromissya do Połowy Niwki nazwaney Szlacheckiey leżącey na Przedmiesciu\n"
            "z iedney drugiej połowy teyże Niwki Szlacheckiey z drugiey Strony ...\n"
            "Służynskiey Ktorą to Połowę Niwki przedał Sławetny Jozef ...\n"
            "y Agnieszka de gente Powązowna Małżonka iego Ucciwemu Stanisła\n"
            "wowi Mysliwcowi y Annie de gente Tokarzownie Małżonkom y ich\n"
            "Sukcessorom Czasy Wiecznemi za Summę Złotych Pięćdziesiąt\n"
            "y z kosztem przedali dali darowali y wiecznemi Czasy rezygnowali\n"
            "Na ktorey Intromissyi byli Sławetni Mężowie Szymon Szankiewicz\n"
            "Szymon Marszałek, Andrzey Zdybiowicz Burmistrze Krasniccy\n"
            "Mikołay Okun Deputat Naywyższych Sądow Trybunału Zamoyskiego\n"
            "Andrzey Sadowski Pisarz ktorzy według Prawa Maydeburskiego\n"
            "po trzy kroc Obwoławszy przez Opatrznego Andrzeia Gawlika Sługę\n"
            "Mieyskiego pod Zieloną ruzgą Oddali\n\n"
            "Actum Crasnicij Coram Officio Consulari Jurato Crasni\n"
            "censi Feria Quarta post Dominicam Laetare Proxima\n"
            "1732do Anno\n"
            "W sprawie y Akcyi między Sławetną Adamową Wilczynską po[zo]\n"
            "stałą Wdową Aktorką Sprawy ktora niemogąc Synow dwoch\n"
            "Woyciecha y Antoniego także y Corek dwoch Zofii ... ...\n"
            "tudziesz po Nieboszczyku Oycze swoim z pierwszego małżeństwa\n"
            "ich za Zywota Swego podzielic pozostałemi tako Gruntami iako\n"
            "y dobytkiem y innemi rzeczami taż pomieniona Aktorka upraszała\n"
            "pomienionego Urzędu Radzieckiego aby między niemi podział uczy\n"
            "nił Co Urząd pomieniony Dekretem nakazał Sub Actu Feria 4ta\n"
            "ante Dominicam Oculi aby tak Aktorka iako y Synowie wzięli\n"
            "sobie po dwoch ludzi na Uwagę tudziesz y Taxę tychże rzeczy"
        ),
    },
    {
        "nr_skanu": 753,
        "pagina": "fol. 369r",
        "data_rok": "1736",
        "osoby_i_podmioty": "[Krzysztofowa Barankowiczowa / Krzysztofowej Barankowiczowej], [Janowa Garczyńska / Janowej Garczyńskiej], [Jan Jajczyk / Jan Jayczyk], [Jakub Bielecki / Jakubowi Bieleckiemu]",
        "kategoria": "Dekret / Protestacja",
        "opis_pozycji": "Powrót do października 1736 r.: dokończenie wyroku w sprawie wdowy Krzysztofowej Barankowiczowej przeciw Janowej Garczyńskiej z #750 (rozliczenie kobyły za 24 zł, kosztów pogrzebu męża 5 zł, zapłaty 2 zł 24 gr oraz zwrot chust); poniżej protestacja Jana Jajczyka (synowca Antoniego Jajczyka) przeciw komplanatorom i Jakubowi Bieleckiemu młynarzowi grzebiennemu o niedotrzymanie ugody z cyrulikiem i brak zadośćuczynienia za ciężkie okaleczenie stryja.",
        "kwoty": "24 zł, 16 zł, 5 zł, 4 zł, 2 zł 24 gr, 2 zł 6 gr, 6 gr",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "rek breczkę pułtorakorca y Słomiankę a do tego pretenduie sobie Aktor\n"
            "ka u pozwaney Złotych Dziewięc od Kobyły ktorą przedała za Zło\n"
            "tych Nro 24 a nie dała iey tylko Zło: 16. Pozwana sobie preten\n"
            "duie u Aktorki Złotych pięc ktore są wydane na pogrzeb Męża\n"
            "Aktorki oraz y Męża pozwaney na ktore Złotych pięc Oddała Aktor\n"
            "ka Zło 4 Na te zas Złotych dziewięc lubo ich pozwana Sąd mię\n"
            "dzy Stronami Sprawy Wyrozumiawszy nakazuie aby pozwana\n"
            "Aktorce Oddała Złotych Dwa y gr 24 z tych pieniędzy to iest\n"
            "Złotych na kobyle co iey się należało Złotych pięc z ktorych\n"
            "pięciu wytrąca się Złotych dwa y groszy 6 ktory ieden od płutna\n"
            "co niedodała Aktorka pierwszej drugi Złoty za Cwierc Jęczmie\n"
            "nia gr 6 za Ser. Ktore to Zło: 2 y gr 24 aby Oddane były\n"
            "po Jarmarku blisko przyszłym a Chusty aby zaraz dnia Oddała\n\n"
            "Actum Crasnicij Coram Officio Consulari Feria\n"
            "Tertia ante Festum Sancti Francisci Confessoris 1736 Anno\n"
            "Przed tenże Urząd personaliter Stanąwszy Ucciwy Jan Jayczyk syno\n"
            "wiec Ucciwego Antoniego Jayczyka ktory niemogąc sam Swoią\n"
            "Osobą stanąc uczynić protestacyą przeciw Komplanatorom y Ucciwe\n"
            "mu Jakubowi Bieleckiemu Młynarzowi Grzebiennemu ktory to po\n"
            "mieniony Jan Jayczyk jako Plenipotent Solennie protestuie się\n"
            "iz Według Ugody Cyrulikowi do tych czas nic dał pomieniony Jakub\n"
            "Bielecki tudziesz y oto się protestuie ze w tak ciężkim Okalicze\n"
            "niu cisz Komplanatorowie nic nieprzysądzili Stryiowi Jego tak na\n"
            "bołu tudziesz iakiey pomocy w Gospodarstwie a do tego cisz Kompla\n"
            "natorowie niezważyli tak Obliczney rany ze Ciało odbite rzną po\n"
            "trzebie od Kosci, ktory żadnego iak Wiktu niema ani za Jego\n"
            "cierpliwosc y w Niwecz Obrocenie się w Gospodarstwie żadney na\n"
            "grody nieznazcyli Ktorą Komplanacyą niekontentuie się gdyz\n"
            "na tey Komplanacyi tylko iednego z swoiey Strony miał a z stro\n"
            "ny Jakuba Bieleckiego było trzech między ktorymi był taki\n"
            "wy ktory ma gniew na Okaliczonego"
        ),
    },
    {
        "nr_skanu": 754,
        "pagina": "fol. 369v",
        "data_rok": "1736",
        "osoby_i_podmioty": "[Łukasz Wójcik / Łukaszem Wuycikiem], [Paweł Kudrel / Pawłem Kudrelem], [Stanisław Swiechowski / JMci Pana Swiechowskiego]",
        "kategoria": "Dekret / Wizja śledcza",
        "opis_pozycji": "Wyrok w sprawie Łukasza Wójcika przeciw Pawłowi Kudrelowi o okaleczenie dwóch świń zajętych w marchwi (zasądzono półtorej ćwierci marchwi dla Kudrela, 8 zł dla Wójcika za świnie, 1 grzywna sądowi i 1 dzień i noc więzienia za nieposłuszeństwo); poniżej wizja śledcza na instancję JP Stanisława Swiechowskiego w sprawie skradzionych z stodoły zza pługa żelaz: urząd zlustrował ślady butów z podkówkami i trzewików prowadzące do domu Pawła Kudrela i jego żony/córki, rewidując dom i znajdujący się tam rynsztunek.",
        "kwoty": "8 zł (za świnie), 1 grzywna (sądowi)",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "Actum Crasnicij Coram Officio Consulari\n"
            "Die Sabbathi post Festum Sancti Fran\n"
            "cisci Confessoris Proxima 1736 Anno\n"
            "W sprawie y Akcyi między Ucciwym Łukaszem Wuycikiem Aktorem\n"
            "Sprawy a Pozwanym Ucciwym Pawłem Kudrelem ato ratione Okali\n"
            "czenia dwoyga Swini Aktorowi ktore Swinie pozwanego Małżon\n"
            "ka z Swey Marchwi zaięła y zamknięte w Swym Chliwie pota\n"
            "liczyła to iest nogi poprzetrącała o ktorym kaliczeniu pozwany u\n"
            "dał gdyz na swą Małżonkę z Stodoły wołał biy dobrze. O\n"
            "ktorey szkody w Marchwi na Instancyą Aktora z Urzędu deputo\n"
            "wani chodzili oraz y Swini Okaliczonych ktorzy Szkody w Marchwi\n"
            "czas uznali pułtorey Cwierci Oraz y te Swinie Otaxowali Zło:\n"
            "Osmo Sąd między Stronami Sprawy wyrozumiawszy y One skrutynio\n"
            "wawszy stosuiąc się do Uwagi z Urzędu deputowanych tak w Marchw[i]\n"
            "Szkody tudziesz y Taxy Swini Według teyże Uwagi nakazuie\n"
            "Aktorowi aby Oddał pozwanemu pułtorey Cwierci Marchwi\n"
            "pozwanemu zas Sąd nakazuie aby Oddał Według taxy za Swini\n"
            "Złotych Osmo a Swinie aby iako Swe Własne wziął y Koszta Pra\n"
            "wne aby Aktorowi Oddał Za nieposłuszeństwo zas ze za Pozwa\n"
            "mi stanąc do Sądu niechciał za ktore nieposłuszeństwo Sądowi\n"
            "ma dac Grzywnę iedną y Więzienia ma dzień y noc za kłotką\n"
            "siedziec z ktorego nie wynidzie inquantum się niezareczy iako uspokoi ta[k]\n"
            "Aktora iako y Sąd\n\n"
            "Actum Crasnicij Coram Officio Consulari Feria Tertia\n"
            "ante Festum Victoriae Turcarum 1736 Anno\n"
            "Na Instancyą JM Pana Swiechowskiego Wychodząc Urząd na Visię\n"
            "Skladu dwoistego Męskiego y Niewiesciego maiąc porozumienie\n"
            "na Pawła Kudrela y na Zonę czyli na Corkę iego ktory Sklad Drug[i]\n"
            "Widzieli iako w butach zakrawanych z podkuwkami na srodku\n"
            "na kształt Garbow lnanemi y trzewiki Według miary zda\n"
            "ły się temusz pomienionemu Panu Swiechowskiemu zginęły Zela\n"
            "za płużne z Stodoły ktorych Zelaz Urząd kazał Quaerendo\n"
            "wac w domu Pawła Kudrela a nieznaleziono tylko tegosz Pa"
        ),
    },
    {
        "nr_skanu": 755,
        "pagina": "fol. 370r",
        "data_rok": "1736",
        "osoby_i_podmioty": "[Stanisław Swiechowski / Stanisławem Swiechowskim], [Łukasz Wójcik / Łukasza Wuycika], [Paweł Kudrel / Pawłem Kudrelem], [Berko Markowicz / Berkiem Markowiczem], [Benedykt Strzałkowski / Benedyktem Strzałkowskim]",
        "kategoria": "Wizja / Dekret",
        "opis_pozycji": "Dokończenie rewizji u Pawła Kudrela; wyrok w sprawie JP Stanisława Swiechowskiego i Łukasza Wójcika przeciw Pawłowi Kudrelowi o kradzież żelaz płużnych i trzech ćwierci żyta (na podstawie zgodności śladów butów z podkówkami i trzewików sąd nakazał Kudrelowi przysięgę z dwoma sąsiadami); poniżej dekret w sprawie Żyda Berka Markowicza przeciw Benedyktowi Strzałkowskiemu o konia wziętego za 2 talary bite przed półtora rokiem (zasądzono zapłatę w dwóch ratach po 8 zł).",
        "kwoty": "2 talary bite, 16 zł (dwie raty po 8 zł)",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "wła Kudrela ktore Zelaza Urząd kazał wziąc y Oddac Panu Swiechows[kie]\n"
            "mu aby tym Czasem do rozprawy kazał sobie podowac gdysz Czas tera\n"
            "żni do Zasiewu ktore Zelaza biorąc deklarował iakom ich powi\n"
            "nien nazad Oddac do rozsądku\n\n"
            "Actum Crasnicij Coram Officio Consulari Feria Sexta post\n"
            "Festum Victoriae Turcarum Proxima 1736 Anno\n"
            "W sprawie y Akcyi między JM Panem Stanisławem Swiechowskim y Ucci: Łuk[a]\n"
            "szem Wuycikiem Aktorami a Pozwanym Pawłem Kudrelem ato ratione Zelaz płużnych Pana\n"
            "Swiechowskiego y trzech Cwierci Zyta Łukasza Wuycika co iedney no\n"
            "cy ukradziono tak Zelaza iak y Zyta Cwierci trzy. O ktorą kra\n"
            "dziez maią Aktorowie porozumienie na pozwanego gdysz iedno ie\n"
            "dney nocy ukradziono a drugie iest nasladowany w takowych bo\n"
            "tach z takowemi podkuwkami w iakich pozwany chodził ktore bu\n"
            "ty będące przymierzone Według Skladu zdawały się y trzewiki według miary\n"
            "Sąd między Stronami przesłuchawszy nakazuie pozwanemu aby po\n"
            "zwany da Bog doczekac przysiągł w Poniedziałek blisko przyszły\n"
            "ze dwiema Sąsiadami iako tego nie iest uczynięc iak Pszenice w\n"
            "Snopach y Zelaz Swiechowskiego tak Zyta trzech Cwierci Łukasza\n"
            "Wuycika inquantum by zas pozwany niestanął według Terminow naznaczon[ych]\n"
            "do przysięgi y z Sąsiadami powinien będzie Aktorom tę Szkodę pła\n"
            "cic y koszta prawne wrucic oraz Godnemi ludzmi przeprosic\n\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Starozakonnym Berkiem Markowiczem\n"
            "Aktorem a Pozwanym Sław: Benedyktem Strzałkowskim\n"
            "ato ratione Konia ktorego wziął pozwany od Aktora targią\n"
            "we dwoch Talerach bitych już temu pułtora Lata co się pozwa\n"
            "ny wymawia ze przez ciężkie zruinowanie y rozne plagi do tych\n"
            "Czas niemogł oddac Sąd między Stronami Sprawy wyrozumiawszy\n"
            "nakazuie pozwanemu aby bez Wszelkiey retursyi y Prawnych\n"
            "dalszych Terminow Oddał Aktorowi po Swiętym Łukaszu\n"
            "w Niedzielę blisko przyszłą Złotych Osm drugie Złotych Osm\n"
            "aby Oddał po Swięcie Sw: Marcina nazaiutrz pod Wolnym"
        ),
    },
    {
        "nr_skanu": 756,
        "pagina": "fol. 370v",
        "data_rok": "1736",
        "osoby_i_podmioty": "[Benedykt Strzałkowski / Benedykta Strzałkowskiego], [Ozya Moszkowicz / Ozyi Moskowicza], [Katarzyna Boroniówna / Katarzyna de gente Boroniowna], [Jan Chudzik / Jana Chudzika], [Maciej Fruga / Mathyaszowi Frudze], [Zofia Chruścielówna / Zofii de gente Chruscielownie], [Szymon Szankiewicz / Szymon Szankiewicz], [Szymon Marszałek / Szymon Marszałek], [Andrzej Zdybiowicz / Andrzey Zdybiowicz], [Józef Latoszowicz / Jozef Latoszowicz], [Andrzej Sadowski / Andrzey Sadowski], [Andrzej Gawlik / Andrzeia Gawlika], [Janowa Barankowiczowa / Janowey Barankowiczowey], [Szapsa Lewkowicz / Szapsy Lewkowicza]",
        "kategoria": "Dekret / Intromisja / Taksa zastawów",
        "opis_pozycji": "Dokończenie dekretu Berka Markowicza przeciw Benedyktowi Strzałkowskiemu; intromisja chałupy i ogródka pod Sadem Szpitalnym i Koźlego Ducha przy Błoniu (między winiarnią Ozyi Moszkowicza a chałupą Nowackiego), sprzedanych przez Katarzynę Boroniównę (wdowę po Janie Chudziku) Maciejowi Frudze i Zofii Chruścielównie za 75 zł (obecni Szymon Szankiewicz, Szymon Marszałek, Andrzej Zdybiowicz burmistrzowie, Józef Latoszowicz ławnik, Andrzej Sadowski pisarz, Andrzej Gawlik woźny); poniżej początek taksy zastawów wdowy Janowej Barankowiczowej u Żyda Szapsy Lewkowicza (jupa niebieska luzinkowa z lisem na 12 zł, spódnica kramrazowa na 10 zł).",
        "kwoty": "75 zł (chałupa z ogródkiem); 12 zł (jupa), 10 zł (spódnica)",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "Zagrabieniem pozwanego inquantum by Czas naznaczony nie Oddał\n\n"
            "Actum Crasnicij Coram Officio Consulari Feria Tertia\n"
            "ante Festum Sancti Simonis et Judae Apostolorum\n"
            "Proxima 1736 Anno\n"
            "Intromissya Chałupy y Ogrodka leżących pod Sadem Szpitalnym\n"
            "Koźlego Ducha przy Błoniu z iedney Strony Winiarni Starozakon\n"
            "nego Ozyi Moskowicza z drugiey Strony Chałupki Ucciwego Mi[kolaja?]\n"
            "niego Nowackiego ktorą Chałupkę y Ogrodek przedała Ucciwa\n"
            "Katarzyna de gente Boroniowna Wdowa niegdy Zmarłego Jana Chudzik[a]\n"
            "pierwszego Małżenstwa Małżonka, Ucciwemu Mathyaszowi\n"
            "Frudze y Zofii de gente Chruscielownie Małżonce iego y ich Sukcessorom\n"
            "za Summę Złotych Polskich Siedmdziesiąt y Pięc monety y licz\n"
            "by w Koronie idącey nic sobie Prawa ani Własnosci do pomienio\n"
            "ney Chałupy y Ogrodka niezostawuiąc ani Swym Sukcessorom a\n"
            "na pomienionych Kupcow Swych y ich Sukcessorow wlewaiąc Do\n"
            "puszczaiąc im do pomienioney Chałupy y Ogrodka realney Urzędu\n"
            "Intromissyi na ktorą Intromissyą Kondescendowali Sławetni Mężo\n"
            "wie Szymon Szankiewicz, Szymon Marszałek, Andrzey Zdybiowicz\n"
            "Burmistrze Krasniccy Jozef Latoszowicz Ławnik, Andrzey\n"
            "Sadowski Pisarz ktorzy Według Prawa Maydeburskiego po trzy\n"
            "kroc Obwoławszy przez Opatrznego Andrzeia Gawlika Woznego\n"
            "Mieyskiego pod Zieloną ruzgą Oddali\n\n"
            "Actum Crasnicij Coram Officio Consulari\n"
            "Feria Sexta ante Festum Sancti Simonis\n"
            "et Judae Proxima 1736 Anno\n"
            "Taxa Jupy Niebieskiey Luzinkowey Kożuchem przedni plecy y rę\n"
            "kawy podszyte w tyle od spodu niepodszyta z Sznurkiem Gdanskim\n"
            "Wąszyta po przodkach y koło rękawow Otaxowana Złotych Dwa\n"
            "nascie ta Jupka Sław: Janowey Barankowiczowey Wdowy Zasta\n"
            "wiona u Niewiernego Szapsy Lewkowicza\n"
            "U tegosz Zastawnych zastawow tey Spodnica Kramrazowa prze\n"
            "Pilsni Otaxowana Zło: Dziesięc, Koralikow drobnych z koteczkam[i]"
        ),
    },
    {
        "nr_skanu": 757,
        "pagina": "fol. 371r",
        "data_rok": "1736",
        "osoby_i_podmioty": "[Józefowa Wilkowa / Jozefowey Wilkowey Wdowy], [Majer Eliaszowicz / Majer Eliaszowicz], [Cyprza Hendzlowa / Cyprza Hendzlowna], [Lewek Eliaszowicz / Lewkiem Eliaszowiczem], [Mirla Markówna / Mirla Markowna], [Toruchowa wdowa / Toruchowey Wdowy], [Dawid Toruch / Dawida Toruchowicza], [Eliasz Pinkwasowicz / Eliasza Pinkwasowicza Cyrulika], [Zelman Herckowicz / Zelman Herckowicz], [Dawid Herckowicz / Dawidem Bratem Swym], [Dobra / Dobrą], [Sulka / Sulką], [Cypra / Cyprą]",
        "kategoria": "Taksa zastawów / Kwitacja / Intromisja",
        "opis_pozycji": "Dokończenie taksy zastawów (koraliki 3 zł, kapik atłasowy 1 zł 8 gr — zastawy wdowy Józefowej Wilkowej); zeznanie Żyda Majera Eliaszowicza z żoną Cyprzą Hendzlówną o odbiorze całej sumy od brata Lewka Eliaszowicza i jego żony Mirli Markówny za spłacony plac Baszkiewiczowski kupiony od Toruchowej wdowy i Dawida Toruchowicza w 1735 r. za 800 zł; intromisja domostwa przy ul. Lubelskiej blisko Rynku (między Eliaszem Pinkwasowiczem cyrulikiem a Lewkiem Eliaszowiczem) sprzedanego przez Zelmana Herckowicza z bratem Dawidem i siostrą Dobrą, Sulką i Cyprą za 500 zł plus 381 zł 15 gr długów (razem 881 zł 15 gr) Majerowi Eliaszowiczowi i Cyprze Hendzlównie.",
        "kwoty": "3 zł, 1 zł 8 gr, 800 zł, 500 zł + 381 zł 15 gr = 881 zł 15 gr",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "dwoma małemi nitek Cztery Otaxowane Złotych Trzy, Kapik Bintay\n"
            "owski niebieski Atłasowy nicowany przybrużany Otaxowany Złoty Jeden\n"
            "y groszy Osmo te trzy Zastawy są Ucciwey Jozefowey Wilkowey Wdowy\n\n"
            "Actum Crasnicij Coram Officio Consulari Feria\n"
            "Tertia ante Festum Omnium Sanctorum Proxima\n"
            "1736 Anno\n"
            "Przed tenże Urząd personaliter Stanąwszy Niewierny Majer Eliaszowicz\n"
            "Obywatel Krasnicki y Cypra Hendzlowna Małżonka Zdrowi będące\n"
            "na Ciele y Umysle nieprzymuszeni ani żadnym błędem uwiedzeni\n"
            "ale iasnie iawnie y dobrowolnie zeznali y Wyrażliwemi Słowy wyzna\n"
            "li iż Oni Kupiwszy Plac Baszkiewiczowski zwany wespól z\n"
            "Niewiernym Lewkiem Eliaszowiczem y Mirlą Markowną Małżon\n"
            "ką Jego od Niewierney Toruchowey Wdowy y Dawida Torucho\n"
            "wicza Syna iey Za Summę Złotych Polskich Osmset iako ich\n"
            "Zapis Swiadczy Sub Actu Feria Quarta post Festum San\n"
            "ctae Luciae Virginis et Martiris Anno 1735to\n"
            "Ze zas temusz pomienionemu Majerowi Eliaszowiczowi y Cy\n"
            "prze Hendzlownie Małżonce iego trafiło się Kupic Domostwo\n"
            "gotowe Więc odbiera swą Własną Summę co do grosza iednego\n"
            "od pomienionego Lewka Brata Swego Rodzonego y Mirlli Hen\n"
            "dzlowney Małżonkow Ktorych Kwituie Czasy Wiecznemi tak\n"
            "już żadney pretensyi mieć niepowinni do pomienionego\n"
            "Lewka Eliaszowicza y Mirlli Małżonkow ani do Sukcessorow\n"
            "ich\n\n"
            "Sub Actu Eodem\n"
            "Intromissya Domostwa leżącego w Ulicy Lubelskiey blisko Ryn\n"
            "ku Między Domami z iedney Strony Niewiernego Eliasza\n"
            "Pinkwasowicza Cyrulika z drugiey Strony Niewiernego Lewka\n"
            "Eliaszowicza Ktore Domostwo przedali Zelman Herckowic\n"
            "z Dawidem Bratem Swym rodzonym y z Siostrami Swemi\n"
            "Trzema iako to Dobrą, Sulką, y Cyprą, Niewiernemu Ma\n"
            "ierowi Eliaszowiczowi y Cyprze Hendzlownie Małżon\n"
            "ce Jego za Summę Złotych Polskich gotowych pieniędzy\n"
            "Pięcset okrom długow Ktorych iest roznych do Wypłacenia\n"
            "Zło: 381 gr 15 facit Summy Wszystkiey Zło: 881 gr 15"
        ),
    },
    {
        "nr_skanu": 758,
        "pagina": "fol. 371v",
        "data_rok": "1736",
        "osoby_i_podmioty": "[Szymon Szankiewicz / Szymon Szankiewicz], [Szymon Marszałek / Szymon Marszałek], [Andrzej Zdybiowicz / Andrzey Zdybiowicz], [Franciszek Kosiołta / Franciszek Kosiolto], [Józef Latoszowicz / Jozef Latoszowicz], [Andrzej Sadowski / Andrzey Sadowski], [Andrzej Gawlik / Andrzeia Gawlika], [Ozya Moszkowicz / Ozyi Moskowicza], [Maciej Wilczek / Maciey Wilczek], [Jan Cwieka / Jana Cwieki], [Paweł Pastucha / Paweł Pastucha], [Szymon / z Szymonem], [Zelman Jelenkowicz / Zelmanem Jelenkowiczem], [Kazimierz Pilaszkiewicz / Kazimirzem Pilaszkiewiczem], [Tomasz Ptasikowicz / Thomaszem Ptasikowiczem]",
        "kategoria": "Intromisja / Inkwizycja / Spór sądowy",
        "opis_pozycji": "Dokończenie intromisji domostwa przy ul. Lubelskiej z #757 (obecni Szymon Szankiewicz, Szymon Marszałek, Andrzej Zdybiowicz burmistrzowie, Franciszek Kosiołto, Józef Latoszowicz ławnicy, Andrzej Sadowski pisarz, Andrzej Gawlik woźny); inkwizycja z instancji Żyda Ozyi Moszkowicza (zeznanie Macieja Wilczka o tym, jak Jan Cwieka chwalił się przed Pawłem Pastuchą, że podczas pożaru miasta wziął stolik sprzed domu Rochli); poniżej początek sprawy Zelmana Jelenkowicza przeciw Kazimierzowi Pilaszkiewiczowi i Tomaszowi Ptasikowiczowi o kradzioną krowę.",
        "kwoty": "brak",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "do ktorego Domostwa żadnego Prawa ani Własnosci sobie nieżąda\n"
            "ią pomienieni przedawcy ale na pomienionych Kupcow y Ich Su\n"
            "kcessorow wlewaią Dopuszczaiąc im realney Urzędney Intromissyi\n"
            "na ktorą Intromissyą Kondescendowali Sławetni Mężowie Szymon\n"
            "Szankiewicz, Szymon Marszałek, Andrzey Zdybiowicz Bur\n"
            "mistrze Franciszek Kosiolto, Jozef Latoszowicz Ławnicy\n"
            "Andrzey Sadowski Pisarz ktorzy Według Prawa Maydebur\n"
            "skiego po trzy kroc Obwoławszy przez Opatrznego Andrzeia\n"
            "Gawlika Woznego Mieyskiego pod Zieloną ruzgą Oddali\n\n"
            "Actum Crasnicij Coram Officio Consulari Feria\n"
            "Sexta post Festum Sancti Martini Episcopi 1736\n"
            "Na Instancyą Starozakonnego Ozyi Moskowicza wysłuchana iest\n"
            "Inkwizycyia Ktorey Inkwizycyi Sequitur tenor talis\n"
            "Ucciwy Maciey Wilczek Sub Juramento pectorali recognovit in\n"
            "hanc Juramenti rotham Iz mieszkaiąc komorą u Jana Cwieki\n"
            "imieniem nazwany Paweł Pastucha młocił umnie y powiadał\n"
            "to ze się Jan Cwieka chwalił przed tymże Pawłem zem pod czas\n"
            "palenia się Miasta wziął Stolik przed Rochlą y pytał się\n"
            "go iakim zes cie Wy sposobem wzięli ten Stolik a On odpo\n"
            "wiedział ze wziąwszy z Szymonem z nim poszedłem Sadam\n"
            "A ia powadziwszy się z Janem Cwieką y powiedziałem to\n"
            "Ozyiowey o tym Stoliku ale o czym Więcey niepowiadałem\n"
            "gdysz niewiem y niesłyszałem\n\n"
            "Actum Crasnicij Coram Officio Consulari Jurato\n"
            "Crasnicensi Feria Secunda ante Festum Sanctae\n"
            "Catharinae Virginis et Martiris 1736 Anno\n"
            "W sprawie y Akcyi między Niewiernym Zelmanem Jelenkowiczem Akto\n"
            "rem Sprawy A Pozwanemi Kazimirzem Pilaszkiewiczem\n"
            "y Ucciwym Thomaszem Ptasikowiczem ato ratione Krowy Zydo"
        ),
    },
    {
        "nr_skanu": 759,
        "pagina": "fol. 372r",
        "data_rok": "1736",
        "osoby_i_podmioty": "[Kazimierz Pilaszkiewicz / Kazimirza Pilaszkiewicza], [Tomasz Ptasikowicz / Thomaszowi Ptasikowiczowi], [Wojciech Czostkowicz / Woyciech Czostkowicz], [Mateusz Pilaszkiewicz / Mathaeuszem Pilaszkiewiczem]",
        "kategoria": "Dekret",
        "opis_pozycji": "Wyrok w sprawie Zelmana Jelenkowicza przeciw Kazimierzowi Pilaszkiewiczowi i Tomaszowi Ptasikowiczowi o skradzioną krowę: Ptasikowicz skazany na zwrot innej krowy, 8 zł kosztów i grzywny (1 ćwierć kamienia łoju do kaplicy Różańcowej, po 2 grzywny dworowi i sądowi; wycena krowy 32 zł + 14 zł 12 gr = 46 zł 12 gr); z powodu ubóstwa Kazimierza Pilaszkiewicza Ptasikowicz otrzymuje połowę niwki Pilaszkiewiczowskiej przy Wojciechu Czostkowiczu (26 zł) w posesję aż do spłaty sumy przez braci lub Mateusza Pilaszkiewicza, a Kazimierz skazany na chłostę (plagami).",
        "kwoty": "8 zł, 1/4 kamienia łoju, 2 grzywny dworowi, 2 grzywny sądowi, 32 zł + 14 zł 12 gr = 46 zł 12 gr, 26 zł",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "wskiey Aktorowey Sposobem skradzionym iako się z Inkwizycyi pokazało ze\n"
            "lubo Małoletni syn Poskopka nie maiąc doskonałego rozumu ale do Kradziezi na\n"
            "wet w Oczy Kazimirzowi Pilaszkiewiczowi zem u ciebie zastał ubieraiąc\n"
            "y garnek coś w nion Ognia przyniosł. A ze zas Ucciwy Thomasz Pta\n"
            "sikowicz lubo mało by winien w tey Krowie iako się z Inkwizycyi po\n"
            "kazało ale ze się ważył chodzić Obdzierać iey przez co Swoy podci\n"
            "wosci na Sławie nietraci y niepowinna mu będzie tego nikt za\n"
            "Złodzieystwo poczytać. Sąd między Stronami sprawy przesłuchawszy\n"
            "nakazuie U. Thomaszowi Ptasikowiczowi aby Aktorowi za Jego kro\n"
            "wę inną krowę dał y za koszta Złotych Osm Okrom Grzywien kto\n"
            "rych Grzywien ma dac nie Odpuszczonych naprzod do Kaplice Nay\n"
            "swiętszey Panny Rozancowey Łoju Cwierc Kamienia Dwo\n"
            "rowi Grzywien dwie Sądowi Grzywien dwie Co zkomputowawszy\n"
            "siłę to wynosi Krowa Zło: 32 kosztow potocznych y z Grzywna\n"
            "mi Złotych Czternascie y gr 12 Okrom Łoju ktore koszta takim\n"
            "Sposobem odbierac ma to iest Złotych Czterdziesci Szesc y groszy\n"
            "12 Ponieważ niemasz na czym innym patrzyc Kazimirza Pila\n"
            "szkiewicza ze niema czym płacic iako Krowy tako y kosztow Za\n"
            "czym Sąd nakazuie Thomaszowi Ptasikowiczowi aby się w to\n"
            "ia Kontentował do Oddania pieniędzy to iest połową Niwki\n"
            "Pilaszkiewiczowskiey Okrom tego Staia od Ogroda na ktore Stai[e] dał\n"
            "Ucciwy Woyciech Czostkowicz Złotych Dwadziescia y Szesc\n"
            "Ktore Pole ma dzis dnia wziąc w Swą Opiekę pod Wolną Urzę\n"
            "dną Intromissyą do Połowy drugiey zas Niwki ktora przypada\n"
            "na Mathaeusza Pilaszkiewicza ażeby żadne z nich nie Interesso\n"
            "wał tako Kazimirz Pilaszkiewicz iako Ucciwy Woyciech Czost\n"
            "kowicz iako y Tomasz Ptasikowicz y ażeby się nikt nie\n"
            "ważył na tę połowę Niwki żadnych pieniędzy pod utratą ich\n"
            "gdyby miał dac takiey summy Kazimirzowi Pilaszkiewiczowi\n"
            "na Bratnie pole Sąd zas zabiegaiąc takowym kontuzyom aż[e]\n"
            "by się nieważono krow rznąc kradzionym sposobem iako się\n"
            "powazył Kazimirz Pilaszkiewicz ktory ma byc plagami bi[ty]"
        ),
    },
    {
        "nr_skanu": 760,
        "pagina": "fol. 372v",
        "data_rok": "1736",
        "osoby_i_podmioty": "[Tomasz Ptasikowicz / Thomaszowi Ptasikowiczowi], [Adamowa Wilczyńska / Adamową Wilczynską Wdową], [Kazimierz Słomkowski / Kazimirzem Słomkowskim], [Maciej / Maciejem Parobkiem], [Wojciech Żakowski / Woyciecha Zakowskiego], [Ozya Moszkowicz / Ozyią Moskowiczem], [Jan Cwieka / Janem Cwieką]",
        "kategoria": "Dekret",
        "opis_pozycji": "Dokończenie dekretu z #759 (zakład przeciw zarzucaniu złodziejstwa Ptasikowiczowi); wyrok w sprawie wdowy Adamowej Wilczyńskiej przeciw Kazimierzowi Słomkowskiemu i parobkowi Maciejowi (u kowala Wojciecha Żakowskiego) o sprzedanie żołnierskiej drużynie kół i osi z wozu zabranego na podwody (nakaz zwrotu i przysięgi, że sprzedali pod przymusem żołnierzy); poniżej początek wyroku w sprawie Ozyi Moszkowicza z synem przeciw Janowi Cwiece o kradzież stolika i pary kół okutych od budki małego wozu.",
        "kwoty": "brak",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "ny. Thomaszowi Ptasikowiczowi gdyby miał kto zadawać Złodziey\n"
            "stwo na takowego Zakłada się Grzywna nie Odpuszczonych Grzy\n"
            "wien Szesc per medium parti et Judicio y Więzienia za\n"
            "kłotką tydzien siedziec czego niepowinien się Ptasikowicz\n"
            "upominac o swą konfuzyą ale Oświadczyszy powinien będzie\n"
            "Urzędowi dac znac\n\n"
            "Actum Crasnicij Coram Officio Consulari Feria\n"
            "Quarta ante Festum Sanctae Catharinae V et M: 1736\n"
            "W sprawie y Akcyi między Sławetną Adamową Wilczynską Wdową\n"
            "Aktorką a Ucciwym Kazimirzem Słomkowskim y Maciejem\n"
            "Parobkiem Ucciwego Woyciecha Zakowskiego Pozwanemi ato ra\n"
            "tione przedania wozu Aktorki y Osiow Zołnierzowi ktorych to\n"
            "pozwanych zabrano było na podwody y tak Wielu innych pozabie\n"
            "rano było ktorym Wozy y Konie poprzepadały a nie płacono\n"
            "Sąd między Stronami Sprawy przesłuchawszy y One dobrze wyro\n"
            "zumiawszy iz podczas takowych razow nakazuie pozwanemu\n"
            "Kazimirzowi Słomkowskiemu aby dał Bog w Piątek przyszły\n"
            "po Odbierawszy od tych ktorym to dał y swoię Złoty co wziął\n"
            "Oddał Aktorce za iey trzy koła y Osi Oraz ma na to Ju\n"
            "rament wykonać iako Swą Wolą tego wozu nieprzedawał tyl\n"
            "ko z przymusu tego Towarzystwa Szlas zas ktory przedali to\n"
            "ma między niemi przepadac ponieważ pozwani powiadaią\n"
            "ze klacz zywili Aktorkową po wykonanym Juramencie\n"
            "aby Aktorka pozwanego zaniechała oraz y ci co wzięli aby\n"
            "bez żadney turbacyi Słomkowskiemu Oddali\n\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Starozakonnym Ozyią Moskowiczem z Synem\n"
            "Aktorami Sprawy a Pozwanym Janem Cwieką ato ratione\n"
            "ukradzinia Stolika y pary Koł przednich Kowanych od\n"
            "Małego Woza to iest od Budki O ktory Stolik y Koła posądza\n"
            "ią Aktorowie ze nie kto inny wziął tylko pozwany po[nie]\n"
            "waż się Stolik u niego znaiduje ktory Stolik powiada"
        ),
    },
    {
        "nr_skanu": 761,
        "pagina": "fol. 373r",
        "data_rok": "1736",
        "osoby_i_podmioty": "[Jan Cwieka / Jan Cwieka], [Jan Slosarczyk / Jana Slosarczyka], [Samuel Wierzbowski / Samuela Wierzbowskiego Miecznika Żytomierskiego], [Janowa Małborska / Janowey Małborskiey Wdowy], [Jakub Lejbowicz / Izkowicza?], [Jan Garczyński / Janem Garczynskim], [Krzysztofowa Nowaczkowa / Krzysztofową Nowaczkową], [Kazimierz Łyszczak / Kazimirz Łyszak], [Tomasz Młynarczyk / Tomasz Młynarczyk]",
        "kategoria": "Dekret / Apelacja / Taksa zastawów / Dylacja",
        "opis_pozycji": "Dokończenie dekretu w sprawie Ozyi Moszkowicza przeciw Janowi Cwiece o stolik i parę kół (nakaz oddania stolika, 2 grzywny aktorom, 2 dworowi, 4 sądowi, 16 zł za koła w dwóch ratach po 8 zł i areszt — pozwany apeluje do Samuela Wierzbowskiego miecznika żytomierskiego); taksa niebieskiego kontusza wdowy Janowej Małborskiej zastawionego u Żyda (12 zł); dylacja między Janem Garczyńskim z żoną a Krzysztofową Nowaczkową o klacz po zmarłych (ugoda u Symy Żydówki przy świadkach Kazimierzu Łyszczaku i Tomaszu Młynarczyku).",
        "kwoty": "2 grzywny aktorom, 2 grzywny dworowi, 4 grzywny sądowi, 16 zł (2 raty po 8 zł); 12 zł (taksa kontusza)",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "pozwany że go kupił u Nieboszczyka Jana Slosarczyka a Strony koł\n"
            "powiada pozwany że ich niebrał. Sąd między Stronami Sprawy prze\n"
            "słuchawszy y One dobrze zwazywszy ponieważ się pokazało na po\n"
            "zwanego ze się Stolik u niego wynalazł ktoremuby Wiara była da\n"
            "na ze kupił gdyby niebył podeyrzanym y to by niepowinien był mieć\n"
            "z Złodziejem przewodni y owszem powinno był Aktorom donieśc\n"
            "Za ktore czyli Kupienie czyli ukradzenie pozwany winę popada\n"
            "Ktorą Sąd nakazuie aby publice Stolik Aktorom Oddał\n"
            "y Grzywien Aktorom aby dał Dwie Dworowi Kroskiemu Grzywien\n"
            "Dwie. Sądowi Cztery. Za Koła zas ma pozwany dac Aktorom\n"
            "Złotych 16 unikaiąc Obrazy Bozkiey na dwie ratie Złotych Osm\n"
            "co instanti drugie zas Złotych Osm po Swięcie Swiętych Trzech\n"
            "Krolow w Roku da Bog przyszłym 1737mym po przeczytanym\n"
            "Dekrecie ma pozwany Więzienie zasięsc z ktorego nie wyni\n"
            "dzie poko się niezareczy Godnemi ludzmi iako według Dekre\n"
            "tu Wszystko uspokoi Aktorowie tym Dekretem kontentowali się\n"
            "a tym bardziey kontenci ze pozwana Strona appellowała do\n"
            "Wielmoznego JMci Pana Samuela Wierzbowskiego Miecznika\n"
            "Zytomierskiego\n\n"
            "Actum Coram Officio Consulari Feria Tertia\n"
            "ante Festum Sancti Andreae Apostoli 1736\n"
            "Taxa Kontusza Niebieskiego Zastawnego u Starozakonnego Iskow[icza?]\n"
            "kowicza Ucciwey Janowey Małborskiey Wdowy ktory Kontusz duzo\n"
            "przechodzony y przecierany iest Otaxowany Złotych Nro 12\n\n"
            "Actum Crasnicij Coram Officio Consulari Feria Tertia\n"
            "ante Festum Sancti Nicolai Episcopi Proxima 1736\n"
            "W sprawie y Akcyi między Janem Garczynskim y Małżonką iego Akto\n"
            "rami a Pozwaną Ucciwą Krzysztofową Nowaczkową Wdową ato\n"
            "ratione Klaczy ktorą Klacz słychac było od ludzi iako by\n"
            "mieli Nieboszczycy o tę Klacz pogodzic się siedząc na Gospodzie\n"
            "u Symy Zydowki przy ktorey Ugodzie byli Ucciwi Kazimirz\n"
            "Łyszak y Tomasz Młynarczyk ktorym dla lepszey infor\n"
            "macyi Sądu aby Pozwana Wydała pozwy na Dzień"
        ),
    },
    {
        "nr_skanu": 762,
        "pagina": "fol. 373v",
        "data_rok": "1736",
        "osoby_i_podmioty": "[Naftali Lejzorowicz / Nawtoli Zięcia Majerowego], [Antoni Gajczyk / Antonim Gayczykiem], [Antoni Szulciński / Antoni Szulcinski]",
        "kategoria": "Dekret / Obligacja długu",
        "opis_pozycji": "Dokończenie dylacji z #761; wyrok w sprawie Żyda Naftalego (zięcia Majerowego) przeciw Antoniemu Gajczykowi o różne długi (1 zł 15 gr, 5 zł 10 gr, 3 zł — po potrąceniu zostaje 3 zł 17 gr oraz prowizja 5 zł do spłaty po jarmarku); poniżej dobrowolne przyznanie długu przez Antoniego Szulcińskiego wobec Naftalego Lejzorowicza (10 zł na zastaw i 12 zł 15 gr za skóry z prowizją do spłaty w trzech ratach aż do jarmarku kwietniowego 1737 r.).",
        "kwoty": "1 zł 15 gr, 5 zł 10 gr, 3 zł, 3 zł 17 gr, 5 zł; 10 zł + 12 zł 15 gr",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "Jutrzeyszy dla Zeznania lepszego y sami pod temi Terminami aby\n"
            "bez pozwow Stawali iak Aktorowie tako y Pozwana\n\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Starozakonnym Nawtolim Zięciem\n"
            "Majerowym Aktorem a Pozwanym Ucciwym Antonim Gay\n"
            "czykiem ato ratione długu Aktorowego u Pozwanego na\n"
            "przod Złoty 1 y gro: 15 na ktory Złoty y gr 15 powiada pozwa\n"
            "ny ze dał tynfa to iest Złoty y gr 8 ittem pożyczanych pie\n"
            "niędzy na prowizyą Zło: 5 y gr 10 na ktore dał pozwany Akto\n"
            "rowi Zło: 3 Item dał Aktor za pozwanego w Jozefowie\n"
            "Złoty ieden co się Zostaie długu Aktorowego Złotych\n"
            "trzy y gr 17 Sąd między Stronami Sprawy Wyrozumia\n"
            "wszy unikaiąc Obrazy Bozkiey bez Juramentu Kapitału Zło\n"
            "tych y z prowizyą Złotych pięc po Jarmarku blisko przy\n"
            "szłym Urzędowskim nazaiutrz bez żadney Odwłoki y\n"
            "dalszego Prawa pod Exekucyą Urzędową gdyby nie uspokoił\n"
            "według Terminu naznaczonego pozwany Aktora\n\n"
            "Sub Eodem Actu\n"
            "Przed tenże Urząd personaliter Stanąwszy U: Antoni Szulcin\n"
            "ski y Starozakonnym Nawtolim Leyzorowiczem do\n"
            "browolnie przyznał pomieniony Antoni Szulcinski Ze\n"
            "winien Nawtolemu Leyzorowiczowi długu Złotych Dzie\n"
            "sięc na ktore Zło: 10 ma Zastaw item także Winien\n"
            "temuż Nawtolemu za Skory Zło: 12 gr 15 Od tych zaś\n"
            "Złotych Dziesięciu z prowizyą Obligował wypłacic po\n"
            "Swiętym Tomaszu połowę prowizyi a po Swięcie Swię\n"
            "tych Trzech Krolach drugą połowę prowizyi bez Za\n"
            "dnego Prawa. Złotych zas pułtrzynasta za Skory Obli\n"
            "gował wypłacic nic Więcey Czasu niezakładaiąc\n"
            "tylko do Kwiatow to iest po Jarmarku Kwietniowym\n"
            "w Roku da Bog przyszłym 1737mym inquantum"
        ),
    },
    {
        "nr_skanu": 763,
        "pagina": "fol. 374r",
        "data_rok": "1736",
        "osoby_i_podmioty": "[Antoni Szulciński / Szulcinski], [Krzysztofowa Nowaczkowa / Krzysztofowey Nowaczkowey], [Kazimierz Łyszczak / Kazimirz Łyszak], [Krzysztof Nowaczek / Krzysztofem Nowaczkiem], [Tomasz Młynarczyk / Tomasz Młynarczyk], [Sebastyan Bartoszek / Sebastyan Bartoszek], [Jan Czelej / Jan Czeley], [Jan Garczyński / Janem Garczynskim]",
        "kategoria": "Obligacja długu / Inkwizycja / Spór sądowy",
        "opis_pozycji": "Dokończenie obligacji Antoniego Szulcińskiego (2 grzywny sądowi i tydzień więzienia w razie niewypłaty Naftalemu); zeznania świadków z instancji wdowy Krzysztofowej Nowaczkowej (1. Kazimierz Łyszczak o sprawie pary szkap między Krzysztofem Nowaczkiem a Szymonem Zimowitem; 2. Tomasz Młynarczyk o biesiadzie u Symy z Sebastyanem Bartoszkiem i Nowaczkiem; 3. Jan Czelej o bitych talarach od Bartoszka); poniżej początek wyroku w sprawie Jana Garczyńskiego z żoną przeciw Krzysztofowej Nowaczkowej o kobyłę.",
        "kwoty": "2 grzywny (sądowi)",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "by zas nieuspokoił według Czasu naznaczonego pomieniony\n"
            "Szulcinski powinien będzie Więzienie zasięsc na Tydzień\n"
            "z ktorego nie Wynidzie aż odda y Grzywien Sądowi dwie\n"
            "tudziesz y Koszta ktore by miał pomieniony Nawtoli\n\n"
            "Actum Crasnicij Coram Officio Consulari Jurato\n"
            "Crasnicensi Feria Quarta ante Festum Sancti\n"
            "Nicolai Episcopi Proxima 1736 Anno\n"
            "Na Instancyą Ucciwey Krzysztofowey Nowaczkowey Wdowy\n"
            "Wysłuchana iest Inkwizycyia Ktorey Inkwizycyi iest tenor\n"
            "takowy\n"
            "1mus Testis Ucciwy Kazimirz Łyszak zeznał iż będąc u Si\n"
            "niow z Nieboszczykiem Krzysztofem Nowaczkiem zgadalismy\n"
            "się strony Zimowitow ze mam ia parę Szkap a niewiem ich czym za\n"
            "mowac a Nieboszczyk odpowiedział ze mi dał Szkapę Szwa\n"
            "gier gdysz mam czym zimowac gdyby się Obaczyła to bym potrzeb[o]\n"
            "ba za nię co dac ale niepowiadał czy ią targiem wziął był\n"
            "czyli darowanym sposobem\n"
            "2dus Testis Ucciwy Tomasz Młynarczyk zeznał zem był w tar\n"
            "gowił nas u Symy nazabawic gdzie byli także y Nieboszczykow[ie]\n"
            "iak Sebastyan Bartoszek tak y Krzysztof Nowaczek y zgadali\n"
            "się Strony Kobyły ze mi a Kobyłę z Starey młodą uczynił bom iey Zo\n"
            "by powypalał z czegos my się smiali ale tego niewiem czy ią dar[o]\n"
            "wał czyli mu ią w pieniądzach dał\n"
            "3tius Testis Ucciwy Jan Czeley zeznał zem od Nieboszczyka Barto\n"
            "szka w Domu moim słyszał co mowił Bartoszek zem dał Swa\n"
            "growi Swemu w Talerze bitym ale niewiem kiedy mi go Odda za\n"
            "tę Kobyłę\n\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Ucciwym Janem Garczynskim y Mał\n"
            "żonką Jego z pierwszego Małżeństwa Małżonki niegdy Zmarłe\n"
            "go Sebastyana Bartoszka Aktorami a Pozwaną Ucciwą\n"
            "Krzysztofową Nowaczkową ato ratione Kobyły ktorą kobyłę [dał]\n"
            "był Nieboszczyk Sebastyan Bartoszek Mąż Aktorki Pozwa"
        ),
    },
    {
        "nr_skanu": 764,
        "pagina": "fol. 374v",
        "data_rok": "1736",
        "osoby_i_podmioty": "[Jan Garczyński / Jan Garczyński], [Krzysztofowa Nowaczkowa / Krzysztofowa Nowaczkowa], [Eliasz Moszkowicz / Eliasza Moskowicza], [Michał Grymuza / Michała Grymuzy], [Wojciech Grząbka / Woyciech Grząbka], [Brudny Winiarz / Brudny Winiarz]",
        "kategoria": "Dekret / Taksa zastawów / Taksa szkody",
        "opis_pozycji": "Dokończenie dekretu między Janem Garczyńskim a Krzysztofową Nowaczkową o kobyłę (nakaz zapłaty 3 zł aktorom i spłaty Żyda za 1 zł 24 gr 2 szelągi, po przysiędze Żyda na podstawie rejestru); taksa niebieskiego kontusza myszego Michała Grymuzy zastawionego od trzech lat u Żyda Eliasza Moszkowicza (13 zł); taksa dwóch małych świń pobitych przez Brudnego Winiarza (3 zł 20 gr) oraz wieprzka zabitego przez Wojciecha Grząbkę (5 zł i 20 gr na wizję i taksę).",
        "kwoty": "3 zł, 1 zł 24 gr 2 szel., 2 zł 8 gr, 40 gr; 13 zł (kontusz); 3 zł 20 gr (dwie świnie), 5 zł (wieprzek)",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "ney Mężowi a Szwagrowi Swemu w Talarze bitym iako się z In\n"
            "kwizycyi pokazało a ze zas pozwana powiada ze na tę koby\n"
            "łę dał Nieboszczyk iey Mąż Złotych dwa y gr 8 y iakoby mi[a]\n"
            "odrobic czego iey Aktorka nieprzyznaie mowiąc ze po dwie\n"
            "tynfa Odebrała nazad kiedy mu dziecię pomarło y trunku u\n"
            "niego wyliczył naczynia Czworo y gotowych pieniędzy gr 40\n"
            "iako Zyd Swym regestrem produkował Sąd między Stronam[i]\n"
            "Sprawy wyrozumiawszy niemogąc pewnego dokumentu dojsc\n"
            "między Stronami Więc unikaiąc Obrazy Bozkiey aby o tak\n"
            "małe rzeczy Boga nieobrażac więc Sąd nakazuie aby pozwan[a]\n"
            "dała Aktorom po Jarmarku Urzędowskim blisko przyszłym\n"
            "to iest w poniedziałek przyszły Złotych trzy. bez żadnego\n"
            "dalszego Prawa pod Sadzkiem Tygodniowym gdyby nie Oddała\n"
            "Złotych trzech Aktorom. Także Zydowi aby się starała\n"
            "o Złoty 1 y gr 24 Szelągow 2 aby Zyda uspokoiła a Zyd\n"
            "ma nato Jurament wykonac iako było dał a nato nic niebr[ał]\n"
            "ani od Nieboszczyka Bartoszka tak y Od Męża pozwany\n"
            "ktorym uspokojeniu niema się Zyd o ten dług upominac Aktor[o]\n"
            "ce\n\n"
            "Actum Crasnicij Coram Officio Consulari\n"
            "Feria Secunda ante Festum Sanctae Luciae\n"
            "Virginis et Martiris 1736 Anno\n"
            "Taxa Kontusza Niebieskiego Myszy y mole duzo poprzeiadali\n"
            "z sznurkiem Gdanskim we srodku nici Ktory Kontusz w Zasta\n"
            "wie od Trzech Lat u Starozakonnego Eliasza Moskowicza\n"
            "ten Kontusz iest Sław: Michała Grymuzy iest Otaxo\n"
            "wany 13 Złotych\n\n"
            "Sub Eodem Actu\n"
            "Taxa dwoyga Swini małych ktore Swinie Brudny Winiarz po\n"
            "bijał tych dwoie Swini Otaxowano są Złotych Trzy y gr 20 Ten\n"
            "zas wieprzek co wziąt był Ucciwy Woyciech Grząbka temuż\n"
            "Brudnemu za te Swini dwoie otaxowany Złotych pięc z ktorych pię\n"
            "ciu Złotych dał Woyciech Grząbka od Vizyi y Taxy y tego Zbro\n"
            "dniarza nakazał Urząd dac gr 20"
        ),
    },
    {
        "nr_skanu": 765,
        "pagina": "fol. 375r",
        "data_rok": "1736",
        "osoby_i_podmioty": "[Wojciech Grząbka / Woyciechowi Grząbce], [Łukasz Wójcik / Łukaszem Wuycikiem], [Walek / Nieboszczykowi Walkowi], [Józef Latoszowicz / Jozef Latoszowicz], [Andrzej Sadowski / Andrzey Sadowski], [Michał / Zmarłego Michała parobka], [Paweł Biegaj / Pawła Biegaja], [Krzysztof Czelec / Krzysztofa Czelcia]",
        "kategoria": "Dekret / Oględziny zmarłego",
        "opis_pozycji": "Wyrok w sprawie Wojciecha Grząbki z żoną przeciw Łukaszowi Wójcikowi o sukmanę (9 zł), pół korca żyta, korzec owsa i pożyczony złoty po zmarłym pierwszym mężu Walku (nakaz zwrotu zboża nazajutrz po św. Trzech Królach 1737 r., potrącenia 6 zł za dwie pary płótna); poniżej oględziny urzędowe (ławnik Józef Latoszowicz i pisarz Andrzej Sadowski) zmarłego parobka Michała (od Pawła Biegaja), który pojechał zdrowy po drwa do lasu jednym koniem, a wrócił zamarznięty przywiązany na saniach przed wrotami stodoły Krzysztofa Czelcia.",
        "kwoty": "9 zł (sukmana), 6 zł (za płótno), 1 zł",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "Actum Crasnicij Coram Officio Consulari Feria Quarta\n"
            "ante Festum Sanctae Luciae Virginis et Mar: 1736\n"
            "W sprawie y Akcyi między Ucciwym Woyciechem Grząbką y Małżonką\n"
            "Jego Aktorami ato ratione A Pozwanym Ucciwym Łukaszem\n"
            "Wuycikiem ato ratione Sukmany, puł korca Żyta, y Korca Owsa\n"
            "y Złoty pieniędzy pożyczonego ktory to Sukmanę został Winnym\n"
            "Nieboszczykowi Walkowi Mężowi Aktorkinemu pierwszego Małżen\n"
            "stwa na ktorą Sukmanę powiada pozwany ze dał Wieprzaka Nie\n"
            "boszczykowi Ktorego Wieprzaka Aktorka niezapiera iednak powia\n"
            "da że iako by pozwany miał dac w żyto Zboże zas pożyczo\n"
            "ne już po smierci Męża Swego y Złoty pieniędzy. Sąd między\n"
            "Stronami Sprawy Wyrozumiawszy nakazuie aby pozwany Aktorom\n"
            "oddał pułkorca Żyta y Korzec Owsa zaraz nazaiutrz po Jarmar\n"
            "ku Krasnickim blisko przyszłym po Swiętych Trzech Krolach\n"
            "w Roku 1737mym Aktor zas Odebrawszy Swe Zboże od pozwa\n"
            "nego powinien będzie złoty oddac od tych pieniędzy ktore miał\n"
            "dac pozwanemu za Wełnę gdyż Sąd wytrąca Złotych 6 za dwie\n"
            "prządki a Sukmanę Szacuie Zło: 9 co Zostaie od Sukmany złotych\n"
            "trzy y Złoty pożyczany ktore Zboże aby pozwany aby Oddał\n"
            "bez dalszego Prawa y bez żadney retursyi\n\n"
            "Actum Crasnicij Coram Officio Consulari Die Sab\n"
            "bathi post Festum Sanctae Luciae V. et Mar: 1736 Ano\n"
            "Będąc z Urzędu deputowani Sławetni Mężowie Jozef Latoszowicz\n"
            "Ławnik y Andrzey Sadowski Pisarz na Oglądanie Zmarłego\n"
            "Michała parobka Ucciwego Pawła Biegaja ktorego to parobka\n"
            "posłał Dnia wczorayszego to iest w Dzień Piątkowy pomieniony\n"
            "Paweł Biegay do Lassa iednym koniem tamże w lesie niewie\n"
            "dząc Okazyi Smierci gdyż Zdrowo poiechał, Zamiast drew wiozą\n"
            "cy z przywiązanym tymczasem do Sani umarłym przyszła Szkapa\n"
            "przed wrota przy Stodole Ucciwego Krzysztofa Czelcia. Ktory dał znać\n"
            "ze przed iego wrotami z Umarłym parobkiem Szkapa stoi Na\n"
            "ktorym parobku żadnego Uderzonego ani bitego razu niebyło tyl\n"
            "ko na ramieniu lewym raz ieden sini ale znac było co od olega"
        ),
    },
    {
        "nr_skanu": 766,
        "pagina": "fol. 375v",
        "data_rok": "1736",
        "osoby_i_podmioty": "[Tomasz Czelej / Tomasz Czeley], [Stanisław Pyzik / Stanisław Pyzik], [Michał Grymuza / Michał Grymuza], [Jadwiga Gizińszczanka / Jadwiga Gizinszczanka], [Szymon Bania / Szymonowi Bani z Budzynia], [Jadwiga Grzędzanka / Jadwidze Grzędzonce], [Andrzej Pilaszkiewicz / Antoniego Pilaszkiewicza], [Szymon Marszałek / Szymon Marszałek], [Józef Latoszowicz / Jozef Latoszowicz], [Andrzej Sadowski / Andrzey Sadowski], [Andrzej Gawlik / Andrzeia Gawlika]",
        "kategoria": "Oględziny zmarłego / Intromisja",
        "opis_pozycji": "Dokończenie oględzin zmarłego parobka Michała (świadkowie Tomasz Czelej i Stanisław Pyzik, którzy go w koszulę oblekli); intromisja z grudnia 1736 r. połowy niwki zwanej Łowczycką na Podlesiu (między niwką Antoniego Pilaszkiewicza a gościńcem sandomierskim), sprzedanej przez Michała Grymuzę i Jadwigę Gizińszczankę małżonkom Szymonowi Bani z Budzynia i Jadwidze Grzędzance za 90 zł (obecni Szymon Marszałek burmistrz, Józef Latoszowicz ławnik, Andrzej Sadowski pisarz, Andrzej Gawlik sługa miejski).",
        "kwoty": "90 zł (połowa niwki)",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "odgnieciony iako y Sąsiedzie powiadali imieniem na dwor Tomasz\n"
            "Czeley y Stanisław Pyzik ktorzy go w Koszulę Obleczyli Tego\n"
            "zas niewiedziec kto by takowy miłosierny uczynek uczynił co\n"
            "do Sani przywiązano na Łażykach\n\n"
            "Actum Crasnicij Coram Officio Consulari Jurato\n"
            "Crasnicensi Feria Secunda ante Festum Circumci\n"
            "sionis Jesu Christi Proxima 1736 Anno\n"
            "Intromissya Połowy Niwki nazwaney Łowczyckiey wedle miedze\n"
            "Niwki Ucciwego Antoniego Pilaszkiewicza na Podlesiu leżącey\n"
            "ciągnącey się wzdłuż troygi stay od Goscinca Sandomir\n"
            "skiego do Scieszki przez wszystkie Niwki ktorą Połowę Niwki\n"
            "przedał Sławetny Michał Grymuza y Jadwiga Gizinszczanka\n"
            "Małżonka iego Ucciwemu Szymonowi Bani z Budzynia\n"
            "y Jadwidze Grzędzonce Małżonkom y Ich Sukcessorom Cza\n"
            "sy Wiecznemi za Summę Złotych Polskich Dziewięcdziesiąt\n"
            "dali darowali y Wiecznemi Czasy rezygnowali Na ktorą In\n"
            "tromissyą Wychodzili Sław: Mężowie Szymon Marszałek Bur\n"
            "mistrz Kra: Jozef Latoszowicz Ławnik, Andrzey Sadowski\n"
            "Pisarz ktorzy Według Prawa Maydeburskiego po trzy kroc Obwoławszy\n"
            "przez Opatrznego Andrzeia Gawlika Sługę Mieyskiego pod\n"
            "Zieloną ruzgą Oddali\n\n"
            "Actum Crasnicij Coram Officio Consulari\n"
            "Feria Secunda post Epiphaniam"
        ),
    },
    {
        "nr_skanu": 767,
        "pagina": "fol. 376r",
        "data_rok": "1737",
        "osoby_i_podmioty": "[Adam Posoniacki / Adam Possoniacki], [Stanisław Kidacki / Stanisław Kidacki], [Piotr Poskowicz / Piotrowi Poskowiczowi], [Grzegorz Ryszkiewicz / Grzegorza Ryszkiewicza], [Jan Borzechowski / Jana Borzechowskiego]",
        "kategoria": "Protestacja / Intromisja",
        "opis_pozycji": "Uroczyste otwarcie roku 1737 ('NOVUS ANNUS 1737mus'): protestacja starszego i młodszego cechmistrza szewskiego Adama Posoniackiego i Stanisława Kidackiego przeciw Piotrowi Poskowiczowi i jego żonie o niewypłacenie kary cechowej za złodziejstwo po upływie terminu na św. Tomasza i obelgi żony; poniżej początek intromisji opuszczonego ogródka z sadkiem za furtą miejską ku Podlesiu za mogiłkami żydowskimi (między miedzą Jana Fokowskiego a Grzegorzem Ryszkiewiczem i chałupą Jana Borzechowskiego).",
        "kwoty": "brak",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "NOVUS ANNUS 1737mus\n"
            "Actum Crasnicij Coram Officio Consulari Jurato Crasnicensi Fe\n"
            "ria Secunda post Festum Trium Regum Anno 1737mo\n"
            "Przed tenże Urząd personaliter Stanąwszy Sławetni Mężowie\n"
            "Adam Possoniacki y Stanisław Kidacki Starszy y Młodszy\n"
            "Cechmistrze Konsztu Szewskiego z Wielkim Zalem Solennie\n"
            "się protestowali przeciw Ucciwemu Piotrowi Poskowiczowi\n"
            "ktorzy protestantowie z Całą Kongregacyą Braci Cechowey A[k]\n"
            "Osądziwszy pomienionego Piotra Poskowicza w Cechu o pewne\n"
            "Złodzieystwo ktoremu to dali Frysztu do Dwoch Niedziel\n"
            "iako miał zadosyc uczynic Według Dekretu Cechowego\n"
            "ktorym Dekretem Strona pozwana Kontentowała się po Wy\n"
            "sciu tych Dwoch Niedziel prosił do Swiętego Tomasza iako\n"
            "miał zadosyc uczynic od Swiętego Tomasza prosił się powtor\n"
            "nie iako miał uspokoic po Jarmarku Krasnickim na Swięto\n"
            "SSS Trzech Krolow po Jarmarku protestant Starszy Cechmistrz\n"
            "upominał się ktorego protestanta zamiast uspokoienia Ma[ł]\n"
            "żonka pomienionego Piotra Poskowicza Słowy nieucciwe[mi]\n"
            "zbeształa Wołaiąc takowi Synowie każąc się Całowac y\n"
            "tylko sélina iey do gęby przyniosła na co protestantowie\n"
            "Swiadectwo\n\n"
            "Sub Eodem Actu\n"
            "Intromissya Ogrodka y Sadkiem quondam nazwanego P...\n"
            "sczynska leżący za Furtą Mieyską ku Podlessiu Drogi\n"
            "za Mogiłkami Zydowskiemi między miedzami z iedney S[tro]\n"
            "ny Fokowskiego z drugiey Strony Sławetnego Grzegorza [Ry]\n"
            "szkiewicza poczynaiący się od Drogi pospolitey od M[iasta]\n"
            "ku Podlessiowi a konczący się po Chałupę Jana Borze\n"
            "chowskiego do ktorego Ogrodka y Sadku Wyżey Wyrażone[go]\n"
            "Kilkadziesiąt Lat żadnego Sukcessora niemasz y miedzy Krz[a]\n"
            "kami Często gęsto pusto leżał Z ktorego Ogrodka y Sad[ku]"
        ),
    },
    {
        "nr_skanu": 768,
        "pagina": "fol. 376v",
        "data_rok": "1737",
        "osoby_i_podmioty": "[Mateusz Latoszowicz / Mathyaszowi Latoszowiczowi], [Katarzyna Piechowiczówna / Katarzynie de gente Piechowiczownie], [Szymon Marszałek / Szymon Marszałek], [Andrzej Zdybiowicz / Andrzey Zdybiowicz], [Franciszek Kosiołta / Franciszek Kosiolto], [Józef Latoszowicz / Jozef Latoszowicz], [Piotr Poskowicz / Piotra Poskowicza], [Andrzej Błażejowski / Andrzejem Błazejowskim], [Józefowa Wilkowa / Jozefowey Wilkowey Wdowy]",
        "kategoria": "Intromisja / Reprotestacja / Spór sądowy",
        "opis_pozycji": "Dokończenie intromisji opuszczonego ogródka z sadkiem z #767 nadanego przez urząd (przy braku wójta, który umarł) z ławą Mateuszowi Latoszowiczowi i Katarzynie Piechowiczównie pod warunkiem płacenia czynszu dworskiego i podatków miejskich (obecni Szymon Marszałek, Andrzej Zdybiowicz burmistrzowie, Franciszek Kosiołto, Józef Latoszowicz ławnicy); reprotestacja Piotra Poskowicza przeciw cechmistrzom; początek procesu szlachcica Andrzeja Błażejowskiego przeciw zbiegłemu parobkowi złodziejowi (ukradł kontusz granatowy, żupan, czapkę, guzik srebrny, 2 worki serowe, 3 kałamaje szklane i kanaczek z szyi) oraz wdowom Józefowej Wilkowej i komornicy z olbięckiej karczmy.",
        "kwoty": "brak",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "tako czynsz Dworski tudziesz Wszelkie powinności y podatki Mieyskie\n"
            "Więc Urząd Ninieyszy przysięgły Radziecki in defectu naten Czas\n"
            "Wuyta Mieyskiego ktory umarł był pomieniony Urząd zabiegaiąc\n"
            "wespól z Całą Ławicą aby Wszelkie nieginęły podatki tako Mieyskie\n"
            "iako y Dworskie czynsze tenże pomieniony Ogrodek z Sadkiem w\n"
            "possessyą Czasy Wiecznemi na budowanie się Ucciwemu Mathyaszo\n"
            "wi Latoszowiczowi y Katarzynie de gente Piechowiczownie Małżon\n"
            "ce iego y Ich Sukcessorom Saluę iednak Urząd Radziecki\n"
            "y z Całą Ławicą Zostawuią ze gdyby się kto napotym z Sukcesso\n"
            "row odezwał do tego Ogrodka y Sadku to powinien będzie pomieniony\n"
            "Latoszowicz z nimi się pogodzic na ktorey Intromissyi byli Sław Mężowie\n"
            "Szymon Marszałek Andrzey Zdybiowicz Bur: Franciszek Kosiolto Jozef\n"
            "Latoszowicz Ławnicy ktorzy Według Prawa Maydeburskiego pod Zieloną ruzgą\n"
            "oddali\n\n"
            "Sub Eodem Actu\n"
            "Reprotestacya Ucciwego Piotra Poskowicza iż Panowie Cech\n"
            "mistrze kazali wmnie Grad zabrac powiadaiąc ze kiedy zaczeli\n"
            "Prawnie ze mną na co mi terminu niedali o zadosyc nieuczy\n"
            "nic Według Dekretu oco iterum atq[ue] iterum Reprotestant repro\n"
            "testował się\n\n"
            "Actum Crasnicij Coram Officio Consulari Feria\n"
            "Quarta post Epiphaniam Proxima 1737 Anno\n"
            "W sprawie y Akcyi między Slachetnie Urodzonym JM Panem Andrzeiem\n"
            "Błażejowskim Aktorem ktory to Parobek okradł nocnym Sposobem\n"
            "tenże Złodziey iako się będąc złapanym w Drodze Niedzielney\n"
            "przy ktorym Złodzieiu Odebrano Kontusz Granatowy Koruck\n"
            "Czapkę, Guzik Srebrny, y Agnuszek, w Kieszeni znaleziono u niego\n"
            "y siekierę także inne drobiazgi odebrane Worczkow dwa serowych\n"
            "Skopce y Kałamanow Szklanych trzy Z ktoremi rzeczami przy\n"
            "szedł w Sobote Rano tenże Złodziey do Jozefowey\n"
            "Wilkowey Wdowy iako się z Inkwizycyi przesłuchaney pokazało ze Sobie\n"
            "Kazał gotowac kluski y pęcak co z sobą przyniosł także za dwa\n"
            "ce Chleba dał Skuplerz Złotym przyszywany w Zastaw zasta\n"
            "wił za Garniec u Komornicy ktorą Oddała przy ktorych rze\n"
            "czach wyżey Wyrażonych tenże Złodziey iako pomieniony JM Pan\n"
            "Błażejowski z Imością Swoią powiadaią ze Wziął Kanaczek z Szyi\n"
            "ktorego to Złodzieia po Odbierawszy związanego do Więzienia"
        ),
    },
    {
        "nr_skanu": 769,
        "pagina": "fol. 377r",
        "data_rok": "1737",
        "osoby_i_podmioty": "[Andrzej Błażejowski / Ich Mciow Panstwa Błazejowskich], [Józefowa Wilkowa / Wilkowa Wdowa], [Lejbuś Boruchowicz / Leybusiem Boruchowiczem], [Grzegorz Kępka / Grzegorzem Kepką], [Jan Rodzenek / Jan Rodzenek]",
        "kategoria": "Dekret / Dylacja",
        "opis_pozycji": "Dokończenie wyroku w sprawie Andrzeja Błażejowskiego i pani Błażejowskiej przeciw ubogim wdowom (Józefowej Wilkowej i jej komornicy): złodziej po ujęciu uciekł z więzienia, a szkatułę z listami i papierami zostawił w karczmie olbięckiej; sąd nakazał wdowom złożyć przysięgę, że nie wiedzą o kanaczku ani nic więcej nie przyjęły, z karą aresztu do piątku za nocowanie złodzieja; poniżej sprawa Żyda Lejbusia Boruchowicza przeciw Grzegorzowi Kępce o 7 spustów gorzałki i 2 korce pszenicy (dylacja na powołanie świadka Jana Rodzenka).",
        "kwoty": "brak",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "wsadzono iako w Więzieniu Imosc Pani Błażejowska gadała y konw...\n"
            "rzecze y zburo w Wyrzuwali ani nie znaleziono a Osobliwie tego Kanaczka\n"
            "y przyznać się niechciał gdzieby go podział, iako tylko prętko po odje\n"
            "dzie IMci Panow Błażejowskich z Więzienia uciekł. Sąd między Stronami Sprawy Wyrozumiawszy że Ich Panstwo\n"
            "Błażejowscy koniecznie powiadaią iako nie kto inny wziął tylko taż\n"
            "Wilkowa Wdowa albo iey Komornica do ktorego Kanaczka przyznać\n"
            "się niechcą niemogąc inszego Sposobu znalesc gdysz Są Ubogie Wdowy\n"
            "płacic czym niemaią a do tego ze żadnego podejrzenia na nich nie\n"
            "masz y w tym ma Sąd reflexyą ze ten Złodziey Zostawił Szkatułę\n"
            "w Olbięckiey Karczmie y papierami w ktorey Szkatule był ten Ka\n"
            "naczek a do tego kiedy był trzesiony żadnych pieniędzy ani Szeląga nie\n"
            "naleziono Więc tym Wdowom nakazuie przysiądz in hanc Juramenti rotam w Piątek da\n"
            "Bog przyszły iako z tym Złodzieiem żadney przechował nie mie\n"
            "li ani temu dawać znali ani też bynamnieyszy rzeczy niemaią\n"
            "Ich Mciow Panstwa Błażejowskich ani o takowym wiedzą gdzie\n"
            "by miały byc a Osobliwie ten Kanaczek Zato zas ze się Ważyły no\n"
            "cowac Złodzieia a znac nie dały iako już w Więzieniu siedziały o[d]\n"
            "Poniedziałku tak y teraz maią isc na Więzienie w ktorym maią sie\n"
            "dziec aż do Piątku\n\n"
            "Actum Crasnicij Coram Officio Consulari\n"
            "Feria Tertia ante Festum Sancti Fabiani\n"
            "et Sebastiani Martirum Proxima 1737mo Anno\n"
            "W sprawie y Akcyi między Niewiernym Leybusiem Boruchowiczem\n"
            "Aktorem Sprawy a Pozwanym Ucciwym Grzegorzem Kepką ato ra\n"
            "tione pretensyi Aktora do pozwanego iako sobie pretenduie Gorzał\n"
            "ki Spustow Siedm co pozwany nieprzyznaie tylko Cztery\n"
            "także sobie pretenduie Pszenice dwa Korca ktorych pozwany nie\n"
            "przyznaie przy ktorym porachunku był Ucciwy Jan Rodzenek kto\n"
            "remu ma dac Aktor pozew na Swiadectwo dla lepszej inform[a]\n"
            "cyi Sądu Sami zas pod temi terminami aby Stawali na Dzień\n"
            "Jutrzeyszy do Sprawy bez pozwow"
        ),
    },
    {
        "nr_skanu": 770,
        "pagina": "fol. 377v",
        "data_rok": "1737",
        "osoby_i_podmioty": "[Lejbuś Boruchowicz / Leybusiem Boruchowiczem], [Grzegorz Kępka / Grzegorzem Kępką], [Józef Godowski / Jozefa Godowskiego], [Dominik Młynarczyk / Dominikowi Młynarczykowi], [Maryasz Kępa / Maryaszowi Kepie], [Adam Posoniak / Adama Possoniaka], [Franciszek Poskowicz / Franciszkowi Poskowiczowi], [Grzegorz Barankowicz / Grzegorz Barankowicz], [Kazimierz Barankowicz / Kazimirzowi Barankowiczowi]",
        "kategoria": "Dekret / Pretensje i protestacje",
        "opis_pozycji": "Wyrok w sprawie Lejbusia Boruchowicza przeciw Grzegorzowi Kępce o gorzałkę (uznano 4 spusty na 15 zł do spłaty w 3 ratach po 5 zł: od ręki, po kwietniowym jarmarku i na św. Serwacy) oraz odrzucono żądanie pszenicy wobec odrobku 20 zł; poniżej rejestr pretensji burmistrza/sławetnego Józefa Godowskiego przeciw Dominikowi Młynarczykowi i Maryaszowi Kępie o zjedzone świnie, skradziony prosiak (wraz z pretensjami Adama Posoniaka, Franciszka Poskowicza oraz braci Grzegorza i Kazimierza Barankowiczów o wybrane z dołu warzywa i prosięta).",
        "kwoty": "20 zł, 15 zł (3 raty po 5 zł)",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "Actum Crasnicij Coram Officio Consulari Feria\n"
            "Quarta ante Festum Sancti Sebastiani Mar: 1737mo\n"
            "W sprawie y Akcyi między Niewiernym Leybusiem Boruchowiczem Ak\n"
            "torem a Pozwanym Ucciwym Grzegorzem Kepką ato ratione Gorzałki\n"
            "Spustow Siedm y Pszenice korcy dwa skoro Spustow y pszenicy Aktor\n"
            "powiada że mu pozwany winien został z ktorych Spustow Siedmiu\n"
            "pozwany nieprzyznaie tylko Cztery Spusty y to powiada ze te\n"
            "Cztery Spusty w lasy. W spusty Gorzałki gdyz karał Aktor po dwo\n"
            "razy nabijać aby pod krechę zawsze Gorzałka była y to powiada\n"
            "nad innych Korek Wielki ma. Pszenice pozwany nieprzyznaie\n"
            "gdysz powiada ze nigdy razem niedawał tylko po pułkorcu\n"
            "albo po cwierci z czego bym miał mu zostać tak wiele pszenice\n"
            "także powiada ze pułtora Korca Słodu nabrał ktorego Słodu w po\n"
            "rachunek żaden niewszedł y to także pozwany powiada ze mu\n"
            "był Winien od roboty Złotych Dwadziescia ktore mu tylko lico\n"
            "manną wyrachował. Sąd między Stronami Sprawy wyrozu\n"
            "miawszy nakazuie pozwanemu unikaiąc Obrazy Bozkiey aby z tych\n"
            "Czterech Spustow przyznanych zapłacił pozwany Aktorowi Zło\n"
            "tych pietnascie aby dał trzema ratami co instanti aby dał Zło\n"
            "tych pięc drugie Zło: pięc po Kwietniowym Jarmarku trzecią ratę na\n"
            "Swiętym Serwacym Złotych pięc\n\n"
            "Actum Crasnicij Coram Officio Consulari Jurato\n"
            "Crasnicensi Feria Quarta ante Festum Conuersio\n"
            "nis Sancti Pauli Proxima 1737mo Anno\n"
            "Pretensye Sław: Jozefa Godowskiego przeciw Dominikowi Młynar\n"
            "skiemu y przeciw Maryaszowi Kepie ktory komorą siedzi u pomienio\n"
            "nego Dominika Młynarskiego. Ktore pretensye takowe Swini pięc[io]\n"
            "ra iednego Gniazda, Baniakow Korcy trzy iako się Chłopiec Domini\n"
            "kow przyznał, Do tych że pomienionych Młynarskiego y Kępy Sław\n"
            "Adama Possoniaka pretensye Wieprzkow trzy ktorym było Więcey\n"
            "iak po pułtalerka Franciszkowi Poskowiczowi Warzywo z dołu wybrali\n"
            "także Janowey Barankowiczowey Swinię. Kazimirzowi Barankowiczo\n"
            "wi także Warzywo wybrali"
        ),
    },
    {
        "nr_skanu": 771,
        "pagina": "fol. 378r",
        "data_rok": "1737",
        "osoby_i_podmioty": "[Józef Godowski / Jozefa Godowskiego], [Augustyn Pasiecki / Augustynowi Pasieckiemu], [Adam Posoniak / Adama Possoniaka], [Janowa Barankowiczowa / Janowey Barankowiczowey], [Maryasz Kępa / Maryasza Kępy], [Franciszek Poskowicz / Franciszkowi Poskowiczowi], [Dominik Młynarski / Dominika Młynarskiego]",
        "kategoria": "Pretensje / Ugoda / Inkwizycja",
        "opis_pozycji": "Dalszy ciąg rejestru pretensji Józefa Godowskiego przeciw Augustynowi Pasieckiemu o kradzież 70 snopów grochu ze stodoły, 3 czapek tynfów (5 zł 10 gr), czapki barankowej (1 zł 26 gr), 5 koszul, fartucha i butów; ugoda Godowskiego z Augustynem Pasieckim w sprawie grochu; zeznania pasierba Maryasza Kępy (pod karą rózg) potwierdzające kradzież i zjedzenie świń Godowskiego, Adama Posoniaka i Janowej Barankowiczowej oraz warzyw z dołów przy udziale żony Dominika Młynarskiego.",
        "kwoty": "5 zł 10 gr, 1 zł 26 gr",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "Sub Eodem Actu\n"
            "Item pretensye Sław: Jozefa Godowskiego przeciw Augustynowi Pasiecki[e]\n"
            "mu ktory pomienionemu Godowskiemu ukradł nocnym Sposobem\n"
            "z Stodoły niewianego na to Wymłocił Snopkow Nro 70 Temusz Godowski[e]\n"
            "mu rzeczy ze Stodoły zginęło było Czapka tynfow trzy Valoris, zaś\n"
            "pułiodwabszy Valoris Złotych 5 gr 10. Czapka krawcowa y z pierscieniem\n"
            "Złoty 1 gr 26, Koszul pięc nowych konopnych, fartuch kołysty\n"
            "zgrzebny, buty podszycie\n\n"
            "Actum Crasnicij Coram Officio Consulari Feria\n"
            "Quinta ante Festum Conuersionis Sancti Pauli Apo\n"
            "stoli Proxima 1737 Anno\n"
            "Między Sławetnym Jozefem Godowskim w sprawie iego ratione Grochu co\n"
            "był kradzionym sposobem wziął Augustyn Pasiecki tę Sprawę ugodził\n"
            "według uznania ludzkiego. Pomieniony zas Jozef Godowski zostawił\n"
            "Saluę strony innych rzeczy pokradzionych wyżey Opisanych do dalsze\n"
            "go Czasu aż się mogą te rzeczy u kogo innego wynalesc\n\n"
            "Sub Eodem Actu\n"
            "Na Instancyą Sławetnego Jozefa Godowskiego, Adama Possoniaka y Ja\n"
            "nowey Barankowiczowey y innych do tey Sprawy należących ktorym\n"
            "pokradzione są Wieprzki y Swinie tudziesz Warzywo z dołu powybrane\n"
            "Wysłuchana iest Inkwizycyia Ktorey Inkwizycyi iest tenor takowy Będąc\n"
            "dobrowolnie pytanym Pasierb Maryasza Kępy ktory dobrowolnie powie\n"
            "dział ze Swini Godowskiego troie Oyczym zabił Adama Possonia\n"
            "ka dwoie y Janowey Barankowiczowey iedno y Warzywa tako Godo\n"
            "wskiemu wybrał tako y Franciszkowi Poskowiczowi O ktorych Wie\n"
            "przkach y Swiniach pięciorgu wiedziała Dominowa Zona gdyz\n"
            "będąc chorą na poł się dzielili iako iey y w oczy mowił tenże Pasierb\n"
            "Kępin ze kiedy ci mało dał Oyczym tos uskała. Co tenże Pasierb\n"
            "y powtornie będąc rozgami bitym toż samo zeznał iako y dobro\n"
            "wolnie zeznawał\n\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Sławetnemi Jozefem Godowskim, Ada\n"
            "mem Possoniakiem y Janową Barankowiczową Wdową Aktora\n"
            "mi a Pozwanemi Maryaszem Kępą y Dominikiem Młynarskim"
        ),
    },
    {
        "nr_skanu": 772,
        "pagina": "fol. 378v",
        "data_rok": "1737",
        "osoby_i_podmioty": "[Józef Godowski / Jozefowi Godowskiemu], [Adam Posoniak / Adamowi Possoniakowi], [Janowa Barankowiczowa / Janowey Barankowiczowey], [Maryasz Kępa / Maryasza Kępy], [Dominik Młynarski / Dominikowi Młynarskiemu], [Jan Jazdzyk / Jana Jazdyka], [Michał Kępa / Michała Kępy], [Adamowa Głowacka / Adamowa Głowacka], [Szymon Marszałek / Szymon Marszałek], [Andrzej Zdybiowicz / Andrzey Zdybiowicz], [Franciszek Kosiołta / Franciszek Kosiolto], [Andrzej Sadowski / Andrzey Sadowski]",
        "kategoria": "Dekret / Intromisja",
        "opis_pozycji": "Wyrok w sprawie Józefa Godowskiego, Adama Posoniaka i Janowej Barankowiczowej przeciw Maryaszowi Kępce i Dominikowi Młynarskiemu o zjedzone świnie i warzywo (Dominik Młynarski skazany za żonę na 14 zł Godowskiemu, 4 zł Posoniakowi, 4 zł Barankowiczowej — razem 22 zł oraz 3 grzywny sądowi; za resztę sumy puszczono powodom niwkę Maryasza Kępy w intromisję aż do spłaty); poniżej początek intromisji niwki Cwiklińskiej za Starym Zamczyskiem (między Janem Jazdykiem a Michałem Kępą).",
        "kwoty": "14 zł + 4 zł + 4 zł = 22 zł, 3 grzywny (sądowi)",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "y Małżonką iego ato ratione Wieprzkow y Swinie Szesciorga tudzie[sz]\n"
            "y Warzywa wybranego Jozefowi Godowskiemu to iest Baniakow\n"
            "Korcy trzech Do ktorego pobicia z Inkwizycyi pokazało się na\n"
            "Maryasza Kępę tudziesz y Warzywa wybrania o ktorym pobiciu\n"
            "wiedziała Zona Dominowa iako się z Inkwizycyi pokazało że\n"
            "w spuł pięcioro Swini a Szostego nieiadła Ktorych to Swini zie\n"
            "dli Jozefa Godowskiego troie, Adama Possoniaka dwoie Jano\n"
            "wey Barankowiczowey iedno Sąd między Stronami Sprawy\n"
            "wyrozumiawszy nakazuie aby Dominik Młynarski lubo o tym\n"
            "niewiedział ani iadł tych Swini gdyż goscinną w domu bywał\n"
            "ale ze iego Zona w spuł iadła Więc ma zanię płacic to iest\n"
            "Godowskiemu lubo sobie pięcioro zakładał ale ze się z Inkwizy\n"
            "cyi pokazało tylko troie za ktore ma dac według Taxy tu\n"
            "udesię za Warzywa Korcy trzy y za koszta tudziesz Omieszka\n"
            "nia Złotych Nro 14 Adamowi Possoniakowi ma dac za\n"
            "dwoie prosiukow Złotych 4 Także Janowey Barankowiczo\n"
            "wey za swinię Złotych Cztery co Uczyni Summy co ma dac\n"
            "Aktorom Zło: 22 Sądowi Grzywien Trzy nieodpuszczonych\n"
            "Temu zas Dominikowi Młynarskiemu widząc Sąd zeby był\n"
            "tylko połowę powinien dac teyże Wyrażoney Summy ponieważ\n"
            "o niczym niewiedział tylko Zona Jego iako mu nikt napotym zadawac albo\n"
            "wywoływac na niego niepowinien pod Grzywnami 10 ktory by na\n"
            "niego wywoływał Więc w tych pieniądzach puszcza Sąd Niwkę\n"
            "Maryasza Kępy pod Wolną Intromissyą ktorey Wolen będzie za\n"
            "wać dotąd poko mu Summa Oddana niebędzie co kolwiek\n"
            "Spendować będzie\n\n"
            "Actum Crasnicij Coram Officio Consulari Jurato\n"
            "Crasnicensi Feria Sexta ipso Festo Conuersionis\n"
            "Sancti Pauli Apostoli Proxima 1737 Anno\n"
            "Intromissya Niwki Cwiklinskiey leżącey za Starym Zamczy\n"
            "skiem między Miedzami z iedney Ucciwego Jana Jazdyka"
        ),
    },
    {
        "nr_skanu": 773,
        "pagina": "fol. 379r",
        "data_rok": "1737",
        "osoby_i_podmioty": "[Michał Kępa / Michała Kępy], [Adamowa Głowacka / Adamowa Głowacka], [Maryasz Kępa / Maryasza Kępy], [Dominik Młynarski / Dominikowi Młynarskiemu], [Maryanna / Maryannie Małżonce iego], [Józef Godowski / Jozefowi Godowskiemu], [Adam Posoniak / Adamowi Possoniakowi], [Janowa Barankowiczowa / Janowey Barankowiczowey], [Szymon Marszałek / Szymon Marszałek], [Andrzej Zdybiowicz / Andrzey Zdybiowicz], [Franciszek Kosiołta / Franciszek Kosiolto], [Andrzej Sadowski / Andrzey Sadowski], [Andrzej Gawlik / Andrzeia Gawlika], [Grzegorz Pilaszkiewicz / Grzegorza Pilaszkiewicza], [Antoni Pilaszkiewicz / Antonim Pilaszkiewiczem], [Wawrzyniec Pilaszkiewicz / Wawrzynca Pilaszkiewicza]",
        "kategoria": "Intromisja / Dekret",
        "opis_pozycji": "Dokończenie intromisji niwki Cwiklińskiej (3 staje i czworo za stajami, między Michałem Kępą a Adamową Głowacką i Maryaszem Kępą) oddanej Dominikowi Młynarskiemu i jego żonie Maryannie za zapłacone 35 zł (22 zł Godowskiemu, Posoniakowi i Barankowiczowej za wieprzki i warzywa oraz koszty, obecni Szymon Marszałek, Andrzej Zdybiowicz burmistrzowie, Franciszek Kosiołto ławnik, Andrzej Sadowski pisarz, Andrzej Gawlik sługa miejski); poniżej początek procesu ławnika Grzegorza Pilaszkiewicza przeciw młodzianowi Antoniemu Pilaszkiewiczowi (synowi zmarłego wójta Wawrzyńca Pilaszkiewicza) o wyderkaf ze sumy 100 zł (7 zł rocznie z niwki i łąki Ptasińskiej).",
        "kwoty": "35 zł (intromisja); 100 zł (wyderkaf: 7 zł rocznie, po 3 zł 15 gr)",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "z drugiey Strony Ucciwego Michała Kępy ktorey Niwki iest stay Czworo\n"
            "na pierwszym Staiu od Scieszki do dołu pierwszego, ma stay Ucciwa\n"
            "Adamowa Głowacka, Troie zas Stay Maryasza Kępy, Urząd Radzie\n"
            "cki Wespoł z Ławicą puszczaią w długu Ucciwemu Dominikowi Mły\n"
            "narskiemu y Maryannie Małżonce iego y Ich Sukcessorom do Odda\n"
            "nia Summy Złotych Trzydziesci pięc ktore pomieniony Dominik Młynarski\n"
            "z Dekretu nakazanego Sub Actu Feria Quinta ante Festum Conuersio\n"
            "nis Sancti Pauli anno praesenti 1737mo Wydał iako to Sławetnym\n"
            "Jozefowi Godowskiemu, Adamowi Possoniakowi y Janowey\n"
            "Barankowiczowey Wdowie za Wieprzki y Swinie Szescioro tudzie[sz]\n"
            "za Warzywo z dołu powybierane ktore Wieprzki y Swinie y Warzy\n"
            "wo Maryasz Kępka pokradł y poiadł. Ktorey Niwki Troyga Stay pomie\n"
            "niony Dominik Młynarski mocen będzie zażywać lub komu inne\n"
            "mu w tych że pieniądzach puscie do tąd poko Summa Wyżey Wyra\n"
            "zona Oddana temuż Dominikowi Młynarskiemu lub Sukcessorom\n"
            "iego nie będzie na ktorą Intromissyą Kondescendowali Sławetni\n"
            "Mężowie Szymon Marszałek Andrzey Zdybiowicz Burmistrze\n"
            "Krasniccy Franciszek Kosiolto Ławnik Andrzey Sadowski Pisarz\n"
            "Ktorzy Według Prawa Maydeburskiego po trzy kroc Obwoławszy przez\n"
            "Opatrznego Andrzeia Gawlika Sługę Mieyskiego pod Zieloną ruzgą\n"
            "Oddali\n\n"
            "Actum Crasnicij Coram Officio Consulari Jurato\n"
            "Crasnicensi in Vigilia Purificationis Gloriosissimae\n"
            "Mariae Virginis Proxima 1737mo Anno\n"
            "W sprawie y Akcyi między Sławetnym Grzegorzem Pilaszkiewiczem Sza\n"
            "farzem Regestrowym przysięgłym Mieyscim Aktorem. A Pozwa\n"
            "nym Ucciwym Antonim Pilaszkiewiczem Młodzianem a Synem\n"
            "Sławetnego Nieboszczyka Wawrzynca Pilaszkiewicza Wuyta Krasni\n"
            "ckiego Ato ratione do Wyderkaffu przykładania się od Summy\n"
            "Złotych Sta po złotych Trzy y po groszy 15 per medyum z Niwy Ptasińskiey\n"
            "od ktorych Złotych Sta płacił pomieniony Nieboszczyk Wawrzy\n"
            "niec Pilaszkiewicz Wyderkaffu co Rocznie po Złotych Siedm\n"
            "tudzież y z Łąki Ptasińskiey drugie Złotych Siedm Od lat"
        ),
    },
    {
        "nr_skanu": 774,
        "pagina": "fol. 379v",
        "data_rok": "1737",
        "osoby_i_podmioty": "[Grzegorz Pilaszkiewicz / Grzegorza Pilaszkiewicza], [Antoni Pilaszkiewicz / Antoniego Pilaszkiewicza], [Szymon Kuna / Szymona Kuny?], [Piotr Dzierski / Piotra Dzierskiego?], [Berek Moszkowicz / Berek Moskowicz], [Kazimierz Barankowicz / Kazimirzowi Barankowiczowi], [Franciszek Poskowicz / Franciszkowi Poskowiczowi]",
        "kategoria": "Dekret / Protestacja",
        "opis_pozycji": "Dokończenie wyroku w sprawie Grzegorza Pilaszkiewicza przeciw Antoniemu Pilaszkiewiczowi o wyderkaf z niwy i łąki Ptasińskiej (zapisy świadczą, że Grzegorz kupił trzecią część niwy od Szymona Kuny za 86 zł bez długu, natomiast niwka Ptasińska kupiona od Piotra Dzierskiego za 270 zł jest obciążona kościelnym długiem 7 zł, w związku z czym sąd uwalnia Antoniego od dokładania się do wyderkafu); poniżej protestacja Żyda Berka Moszkowicza przeciw Kazimierzowi Barankowiczowi i Franciszkowi Poskowiczowi o bezprawne zabranie z komory dwóch poduszek bez rewizji sądu.",
        "kwoty": "86 zł, 270 zł, 7 zł (dług kościelny)",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "kilkudziesiąt Lat a z tey Niwy Ptasińskiey niepociągał do przykłada\n"
            "nia się Nieboszczyka Oyca Aktorowego, tylko sam płacił iako ten\n"
            "ze Wyderkaffem nabył, Jako Zapisy Swiadczą ze na tey trzeciey Czę\n"
            "sci Niwki ktorą Aktor trzyma żadnego zaciągnionego długu nie\n"
            "masz, gdysz ta trzecia Częsc Niwki iest Kupiona u Szymona Kuny [Fury?]\n"
            "Za Złotych Osmdziesiąt y Szesc. Ta zas Niwka Ptasińska ktory po\n"
            "dwie części iest Kupiona od Piotra Dzierskiego [Mierka?] za Złotych Nro 270\n"
            "Ktora iest Onerowana długiem Koscielnym Złotych Siedm Sąd\n"
            "między Stronami Sprawy wyrozumiawszy y One dobrze Skrutynowa\n"
            "wszy tudziesz z Zapisow się przetrawszy nakazuie pozwanemu\n"
            "aby do Aktora y do iego Sukcessorow teraz y napotym będących\n"
            "żadney pretensyi niemał ani do żadnego Wyderkaffu przykła\n"
            "dania się niepociągał Gdysz wiadomo dobrze Sądowi że Ociec\n"
            "Nieboszczyk pozwanego do żadnego przykładania się do Wyderkaf\n"
            "niepociągał Nieboszczyka Oyca Aktorowego ani też Aktora\n"
            "ale sam iako mógł wypłacał iako z tey że Niwy Ptasińskiey\n"
            "po Złotych Siedm tako y z Łąki Ptasińskiey drugie Złotych\n"
            "Siedm\n\n"
            "Actum Crasnicij Coram Officio Consulari\n"
            "Jurato Crasnicensi Feria Tertia ante Festum\n"
            "Sancti Valentini Proxima 1737mo Anno\n"
            "Przed tenże Urząd personaliter Stanąwszy Starozakonny Berek\n"
            "Moskowicz Solennie się z Wielkim Zalem protestował się prze\n"
            "ciw Ucciwemu Kazimirzowi Barankowiczowi y Franciszkowi\n"
            "Poskowiczowi Iż będąc protestant kilka groszy Winien Kazimi\n"
            "rzowi Barankowiczowi o ktore się protestant starał aby był\n"
            "uspokoił ale tego w Domu Zyda niebyło ktory także protestan\n"
            "towi winien Cisz pomienioni Barankowicz y Poskowicz\n"
            "przyszedłszy w Dom gdzie protestant Komorą siedzi Pos\n"
            "kowicz od Okna zasłonił a Barankowicz nie opowiedzie\n"
            "wszy się wziął poduszek dwie bez żadney rewi\n"
            "zyi ani Sądu o ktorych poduszkach niewiedział protestant\n"
            "ani nikt gdyby była niepowiedziała prawda ze On wziął"
        ),
    },
    {
        "nr_skanu": 775,
        "pagina": "fol. 380r",
        "data_rok": "1737",
        "osoby_i_podmioty": "[Berek Moszkowicz / Berka Moszkowicza], [Jan Fissier / Jana Fissiera Kotlarza], [Jan Skrzypek / Jan Skrzypek ze Wsi Rzeczyce Xiężey], [Michał Mazurek / Michałem Mazurkiem], [Adamowa Poskowiczowa / Adamową Poskowiczową Wdową]",
        "kategoria": "Protestacja / Inkwizycja / Proces o czary",
        "opis_pozycji": "Dokończenie protestacji Żyda Berka Moszkowicza (między poduszkami były dwie rąbki i chustka); inkwizycja z instancji Jana Fissiera kotlarza (zeznanie pracowitego Jana Skrzypka ze wsi Rzeczycy Księżej o rozmowie w kościele w Boże Narodzenie: Fissier skarżył się na chudą krowę bez mleka, podejrzewając o czary swoją komornicę); poniżej początek głośnej sprawy wdowy Adamowej Poskowiczowej przeciw Janowi Fissierowi kotlarzowi o zadanie czarostwa.",
        "kwoty": "brak",
        "link_swa": LINK_SWA,
        "transkrypcja": (
            "między temi poduszkami było Rąbkow dwa y Chustka Wąska y rękawi\n"
            "ce Oco iterum atq[ue] iterum protestował się\n\n"
            "Actum Crasnicij Coram Officio Consulari Feria\n"
            "Quarta ante Festum Sancti Valentini\n"
            "Martiris Proxima 1737mo Anno\n"
            "Na Instancyą Ucciwego Jana Fissiera Kotlarza Wysłuchana iest\n"
            "Inquisitia Ktorey Inquisityi iest tenor takowy\n"
            "1mus Testis Pracowity Jan Skrzypek ze Wsi Rzeczyce Xiężey tacto\n"
            "pectore haec formalia recognovit Iż ia siedząc w Kosciele w Boże Na\n"
            "rodzenie przyszedł do mnie Jan Fissier Kotlarz y mo\n"
            "wił te Słowa ze mi się Krowa Ocieliła y Chuda y cielę chude y\n"
            "mleka niechce dawac y pytał się mnie coby to z nią robic na\n"
            "com mu odpowiedział że iey mało ieść daiesz to Chuda a On\n"
            "znowu odpowiedział ze iey Siano co dzień kupuię potym zno\n"
            "wu rzekł do mnie ze u mnie siedzi Komornica krowę ma tłustą\n"
            "y Cielę tłuste ma od niey masła dosyć y Sery przedaie Na co mu\n"
            "powiedziałem ieżeli masz Krowę czarowaną to ią przeday albo\n"
            "sobie kup Więcey z nim niegadałem ani na tę Komornicę tego\n"
            "niemowiłem aby Czarownicą była gdyzem iey nieznał y niewie\n"
            "działem co za Komornica u niego Komorą siedzi. Tenże pomie\n"
            "niony Jan Skrzypek Zalił się na Jana Fissiera ze mu nie\n"
            "chciał przyznac tego iako On chciał y ze złości na niego wo\n"
            "łał ze się ty musisz z niemi znac gdyz im grywasz na Ralle [lub Kadle?]\n"
            "Ktore Słowa oswiadczył Michałem Mazurkiem ktore Słowa\n"
            "Mazurek będąc przywołanym przed Sądem zeznał\n\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Sławetną Adamową Poskowiczową Wdową\n"
            "Aktorką a Pozwanym Ucciwym Janem Fissierem Kotlarzem\n"
            "ato ratione Zadania Aktorce Czarostwa z powiesci Pracowitego\n"
            "Jana Skrzypka ze iakoby ten Skrzypek mowił na nię że Ona\n"
            "iest Czarownica ale nie z siebie ma tylko z innych Czarownic\n"
            "ktorych Słow pomieniony Skrzypek zaparł się y zeznał iako\n"
            "On nigdy tych Słow niemowił Według tego wysłuchaney Inkwizycyi Sub bona\n"
            "Conscientia tacto pectore zeznaney w ktorey się niepokazało ad..."
        ),
    },
]

main_data.extend(part31_scans)
with open("main_data_j26_part31.json", "w", encoding="utf-8") as f:
    json.dump(main_data, f, ensure_ascii=False, indent=2)

print(f"Zapisano main_data_j26_part31.json: łącznie {len(main_data)} skanów (dodano {len(part31_scans)} nowych).")
