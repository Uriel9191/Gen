# -*- coding: utf-8 -*-
import json

with open('main_data_j25_part6.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

assert len(data) == 150, f"Oczekiwano 150 skanów w part6, jest {len(data)}"

swa_url = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990171"

part7_records = [
    {
        "nr_skanu": 151,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 72v (pag. 73v)",
        "data_rok": "1690",
        "data_szczegolowa": "29 V 1690 (Feria Secunda intra Octavas Corporis Christi)",
        "kategoria": "Obdukcje wojskowe i relacje",
        "osoby_i_podmioty": "Wojciech Gnota [Gnot], Wawrzyniec Krzyżek [Grzybek?], Józef Małysz, Jan Klatka, Jan Wiśniowski (żołnierz dragonii), Stanisław Dąbrowski (kapitan), Andrzej Potocki (kasztelan krakowski), Stanisław Szyrkiewicz (ławnik), Adam Potocki (ławnik), Marcin Korzeniowski, Marcin Kosliński, Sieniawski",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Relacja Wawrzyńca Krzyżka na rzecz Wojciecha Gnoty przeciw Józefowi Małyszowi i Janowi Klatce o szkodę w gruncie. 2) Sesja 29 V 1690 r. (poniedziałek w oktawie Bożego Ciała): obdukcja ran szlachetnego Jana Wiśniowskiego żołnierza regimentu dragońskiego kasztelana krakowskiego Andrzeja Potockiego (zgłoszona przez kapitana Stanisława Dąbrowskiego), pobitego przez towarzyszy spod chorągwi pana Sieniawskiego (Marcina Korzeniowskiego i Marcina Koslińskiego).",
        "transkrypcja": """Relatio ex parte H. Alberti Gnota [Gnot]
Uczciwy Wawrzyniec Krzyżek [Grzybek?] za wiadomością urzędu na grunt niegdyś Wojciecha Gnoty udał się i widział szkodę uczynioną przez Józefa Małysza i Jana Klatkę...

Actum Crasnicij Feria Secunda intra Octavas Festi Smi Corporis Christi [29 V] Dni 1690.
Obductio Strenui Joannis Wiśniowski Militis Regii Illustrissimi et Magnifici Andreae Potocki Castellani Cracoviensis
Przed Urzędem stanął szlachetny Stanisław [Jan?] Dąbrowski kapitan regimentu dragońskiego JWP Andrzeja Potockiego kasztelana krakowskiego, żądając aby rany szlachetnego Jana Wiśniowskiego żołnierza tegoż regimentu dragonii widziane i spisane były; delegowani byli ławnicy przysięgli Stanisław Szyrkiewicz i Adam Potocki: widzieli na środku głowy ranę przebitą krwawą, na prawej i lewej stronie głowy rany cięte, na prawej ręce palce potłuczone, na lewej nodze stłuczenie oraz na plecach i piersiach siniaki, zadane od Marcina Korzeniowskiego i Marcina Koslińskiego towarzystwa spod chorągwi JMci Pana Sieniawskiego...""",
        "uwagi": "Unikalny wpis wojskowy dotyczący dragonów kasztelana krakowskiego Andrzeja Potockiego. Klatka powtórzona jako dublet na skanie #152.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 152,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 72v (dublet fotograficzny skanu #151)",
        "data_rok": "1690",
        "data_szczegolowa": "29 V 1690",
        "kategoria": "Dublet mikrofilmowy",
        "osoby_i_podmioty": "Brak nowych osób (dublet techniczny skanu #151)",
        "kwoty_podatki": "—",
        "opis_pozycji": "Druga klatka fotograficzna tej samej karty fol. 72v (pag. 73v) co skan #151 (dublet techniczny mikrofilmu nr 110406).",
        "transkrypcja": """[Dublet fotograficzny karty fol. 72v — treść identyczna jak na skanie #151: Relatio ex parte H. Alberti Gnota oraz Obductio Strenui Joannis Wiśniowski Militis Regii.]""",
        "uwagi": "Dublet mikrofilmowy nr 2 w księdze J25 (pierwszy był na #83–#84).",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 153,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 73r (pag. 74)",
        "data_rok": "1690",
        "data_szczegolowa": "29 V – 2 VI 1690",
        "kategoria": "Obdukcje wojskowe, protestacje i spory",
        "osoby_i_podmioty": "Jan Wiśniowski, Marcin Korzeniowski, Marcin Kosliński, Tomasz Nowacki, Wojciech Kmiecik [Kmieć?], Jan Smoszek [Smorzek?], Wojciech Biegaj, Wojciech Kudrelik",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Dokończenie obdukcji i manifestacji żołnierza Jana Wiśniowskiego o napaści w gospodzie przez towarzystwo spod chorągwi pana Sieniawskiego. 2) Protestacja Tomasza Nowackiego przeciw Wojciechowi Kmiecikowi o wypasienie łąki i szczucie psem. 3) Sesja 2 VI 1690 r. (piątek po oktawie Bożego Ciała): sprawa Jana Smoszka przeciw Wojciechowi Biegajowi i Wojciechowi Kudrelikowi o podział gruntu i tatarczuchę.",
        "transkrypcja": """...bili go szablami, z konia zrzucili i w gospodzie potłukli... manifestacja do akt przyjęta i zapisana.

H. Thomas Nowacki contra H. Albertum Kmiecik [Kmieć?] Protestatio
Protestuje się przeciwko Wojciechowi Kmiecikowi, iż zaprowadziwszy konie na łąkę protestanta, szczuł go psem i znieważył.

Actum Crasnicij coram Judicio Advocatali et Scabinali Feria Sexta post Octavas Festi Smi Corporis Christi [2 VI] Dni 1690.
Inter H. Joannem Smoszek [Smorzek?] et Albertum Biegaj, Albertum Kudrelik
Skarży się aktor, iż według ugody pozwani gruntem nie podzielili i tatarczuchy nie oddali... odłożone na termin bliski.""",
        "uwagi": "Ciąg dalszy relacji z zajścia żołnierskiego w kraśnickiej gospodzie.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 154,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 73v (pag. 74v)",
        "data_rok": "1690",
        "data_szczegolowa": "2 VI – 7 VI 1690",
        "kategoria": "Sprawy kryminalne i obyczajowe",
        "osoby_i_podmioty": "Jakub Gmieła [Chmiel?], Jadwiga Gmiełowa, Krzysztof Zarzycki, Tomasz Bębik, Andrzej Danek, Krzysztof Cendrak (zm.), Szymon Wójcik, Dorota Wójcikowa",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Sprawa kryminalno-obyczajowa instygatora i delatora Jakuba Gmieły przeciw jego żonie Jadwidze i Krzysztofowi Zarzyckiemu o cudzołóstwo (odesłanie do inkwizycji i więzienia). 2) Sesja 7 VI 1690 r.: proces Tomasza Bębika przeciw Andrzejowi Dankowi o rolę po śp. Krzysztofie Cendraku trzymaną przez 20 lat przez Szymona i Dorotę Wójcików.",
        "transkrypcja": """Inter Instigatorem Officii et eius Delatorem H. Jacobum Gmieła [Chmiel?] Inculpatos Hedvigim Consortem eius ac Christophorum Zarzycki.
Oskarżeni Jadwiga żona delatora i Krzysztof Zarzycki o nieuczciwy żywot i cudzołóstwo... Sąd ławników sprawę kryminalną odsyła do wnikliwej inkwizycji i aresztu.

Actum Crasnicij coram Iudicio Advocatali et Scabinali Feria Quarta post Octavas Festi Smi Corporis Christi [7 VI] Dni 1690.
Inter H. Thomam Bębik et Andream Danek
W sprawie o ziemię i rolę po nieboszczyku Krzysztofie Cendraku przez Szymona Wójcika z żoną Dorotą przez lat dwadzieścia spokojnie trzymaną i Andrzejowi Dankowi oddaną...""",
        "uwagi": "Wyrok w głośnej sprawie obyczajowej Gmieły zapada na skanie #159.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 155,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 74r (pag. 75)",
        "data_rok": "1690",
        "data_szczegolowa": "7 VI 1690",
        "kategoria": "Dekrety i spory cywilne",
        "osoby_i_podmioty": "Tomasz Bębik, Andrzej Danek, Tomasz Nowaczek, Wojciech Kmiecik [Kmieć?], Joachim [Joachym?] (Żyd), Maciej Siwiec",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Dokończenie dekretu w sprawie Tomasza Bębika przeciw Andrzejowi Dankowi (badanie 20-letniego przedawnienia). 2) Wyrok w sprawie Tomasza Nowaczka przeciw Wojciechowi Kmiecikowi o wypasienie łąki i pobicie. 3) Sprawa Żyda Joachima przeciw Maciejowi Siwcowi o zatrzymaną skórę i dług.",
        "transkrypcja": """...tak dawno posiadana... dekret do akt zapisany i przyjęty.

Inter H. Thomam Nowaczek et H. Albertum Kmiecik [Kmieć?]
W sprawie o wypasienie łąki i pobicie... Sąd nakazuje pozwanemu wynagrodzić szkodę i przeprosić aktora.

Inter Infidelem Joachim [Joachym?] Hebr. et Matthiam Siwiec Citt.
W sprawie o skórę i dług... Sąd nakazuje pozwanemu oddać skórę według szacunku lub zapłacić.""",
        "uwagi": "Zastosowanie dwudziestoletniej dawności ziemskiej w dekrecie miejskim.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 156,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 74v (pag. 75v)",
        "data_rok": "1690",
        "data_szczegolowa": "7 VI 1690",
        "kategoria": "Kontumacje i szkody rolne",
        "osoby_i_podmioty": "Wojciech Gnota [Gnot], Wojciech Łatka, Maciej Wolaczek, Andrzej Danek, Maciej Szafranek (woźny)",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Wyrok w sprawie Wojciecha Gnoty przeciw Wojciechowi Łatce i nieobecnemu Maciejowi Wolaczkowi o wypasienie żyta. 2) Kontumacja Macieja Wolaczka z instancji Andrzeja Danka na grzywny potrójne (z relacji woźnego Macieja Szafranka).",
        "transkrypcja": """Inter H. Albertum Gnota [Gnot] et H. Albertum Łatka et H. Mathiam Wolaczek non comparentem
W sprawie o wypasienie żyta przez pozwanych... Dekretem nakazuje sąd wynagrodzić szkodę według taksy sąsiedzkiej.

H. Mathias Wolaczek ex instantia H. Andreae Danek Contumax
Z relacji woźnego Macieja Szafranka sługi miejskiego pozwany nie stawił się i skazany zaocznie na grzywny potrójne (in triplo).""",
        "uwagi": "Woźny Maciej Szafranek (Szafran) potwierdza procedurę wręczania pozwów.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 157,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 75r (pag. 76)",
        "data_rok": "1690",
        "data_szczegolowa": "7 VI 1690",
        "kategoria": "Kontumacje i protestacje",
        "osoby_i_podmioty": "Stanisław Nawrocki (rajca), Zofia Maroszkowa [Marczochowa?], Maciej Szafranek (woźny), Szymon Starobrat, Joachim (Żyd), Stanisław Kafarski, Marcin Rymarczyk, Stanisław Skarbowicz, Adam Soból (ławnik), Andrzej Sado [Koszaczek?], Jan Kasprowicz",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Kontumacja rajcy Stanisława Nawrockiego z instancji ubogiej Zofii Maroszkowej. 2) Kontumacja Szymona Starobrata z instancji Żyda Joachima. 3) Protestacja Stanisława Kafarskiego przeciw Marcinowi Rymarczykowi o wypasienie łąki (wizja ławników Stanisława Skarbowicza i Adama Sobola). 4) Protestacja Andrzeja Sado przeciw Janowi Kasprowiczowi o pobicie w dzień Bożego Ciała.",
        "transkrypcja": """Famatus Stanislaus Nawrocki ex instantia Paup. Sophiae Maroszkowa [Marczochowa?] Contumax
Z relacji przysięgłego Macieja Szafranka sługi miejskiego pozwany nie stawił się i skazany zaocznie.

H. Simon Starobrat ex instantia Infidelis Joachimi Contumax
Pozwany nie stawił się w sprawie o dług i skazany zaocznie.

H. Stanislaus Kafarski contra Martinum Rymarczyk Protestatio
Protestuje się o wypasienie łąki na Kolianie; wizja ławników Stanisława Skarbowicza i Adama Sobola.

H. Andreas Sado alias Koszaczek contra Joannem Kasprowicz Protestatio
Protestuje się przeciw Janowi Kasprowiczowi o pobicie na drodze w dzień Bożego Ciała.""",
        "uwagi": "Niezwykła sytuacja: uboga wdowa pozywa urzędującego/byłego rajcę Stanisława Nawrockiego.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 158,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 75v (pag. 76v)",
        "data_rok": "1690",
        "data_szczegolowa": "9 VI 1690 (Feria Sexta ante S. Antonii de Padua)",
        "kategoria": "Procesy i przysięgi",
        "osoby_i_podmioty": "Andrzej Sado, Stanisław Błech (ławnik), Tomasz Łukomski (ławnik), Zofia Maroszkowa, Stanisław Nawrocki (rajca), Anna Nawrocka, Katarzyna Mrożanka (służąca), Stanisław Kafarski, Marcin Rymarczyk",
        "kwoty_podatki": "20 zł",
        "opis_pozycji": "1) Relacja ławników Stanisława Błecha i Tomasza Łukomskiego w sprawie Andrzeja Sado. 2) Sesja 9 VI 1690 r. (piątek przed św. Antonim Padewskim): proces ubogiej Zofii Maroszkowej przeciw rajcy Stanisławowi Nawrockiemu, jego żonie Annie i służącej Katarzynie o zniknięcie 20 zł ze skrzynki (nakaz przysięgi oczyszczającej). 3) Dylacja w sprawie Stanisława Kafarskiego przeciw Marcinowi Rymarczykowi.",
        "transkrypcja": """...ławnicy przysięgli Stanisław Błech i pisarz złożyli relację...

Actum Crasnicij coram Judicio Advocatali et Scabinali Praesentibus Famatis Proconsule cum Consulibus Feria Sexta ante Festum S. Antonij de Padua [9 VI] Anno 1690.
Inter H. Sophiam Maroszkowa Actricem Pauperem et Fam. Stanislaum Nawrocki et Annam Consortem eius citatos et Catharinam Ancillam citatam
Skarży się aktorka o zniknięcie złotych dwadzieścia (fl. 20) ze skrzynki; sąd nakazuje pozwanemu Stanisławowi Nawrockiemu, żonie Annie i służącej Katarzynie wykonać przysięgę oczyszczającą.

Inter H. Stanislaum Kafarski et H. Martinum Rymarczyk Citt.
Dylacja do poniedziałku bliskiego.""",
        "uwagi": "Kontynuacja i finał sprawy Nawrockich na skanie #160.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 159,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 76r (pag. 77)",
        "data_rok": "1690",
        "data_szczegolowa": "13 VI 1690 (In Festo S. Antonii de Padua)",
        "kategoria": "Wyroki kryminalne i transakcje",
        "osoby_i_podmioty": "Maciej Piłaszkowicz [Piłasiewicz?], Paweł Słomkowski (rajca), Jakub Gmieła, Jadwiga Gmiełowa, Krzysztof Zarzycki",
        "kwoty_podatki": "12 zł",
        "opis_pozycji": "1) Sprzedaż kawałka łąki przez Macieja Piłaszkowicza rajcy Pawłowi Słomkowskiemu za 12 zł. 2) Sesja 13 VI 1690 r. (św. Antoniego Padewskiego): surowy wyrok kryminalny sądu wójtowsko-ławniczego z udziałem rady w sprawie o cudzołóstwo (moechium) przeciw Jadwidze Gmiełowej i Krzysztofowi Zarzyckiemu — skazanie na publiczną chłostę pod pręgierzem, grzywny i wygnanie z miasta (z złagodzeniem dla żony na prośbę męża Jakuba Gmieły).",
        "transkrypcja": """H. Mathias Piłaszkowicz [Piłasiewicz?] Famato Paulo Słomkowski Consuli Crasnic. Frustum Prati Vendit pro Summa florenorum Duodecim [12], reales percepit de quibus quietat.

Actum Crasnicij coram Judicio Advocatali et Scabinali Praesente Famato Proconsule cum Consulibus Feria Quarta In Festo S. Antonij de Padua [13 VI] 1690.
Inter Instigatorem Officii et eius Delatorem H. Jacobum Gmieła et Inculpatam Hedvigim Consortem eius ac Christophorum Zarzycki Dictum. Ratione Moechii.
Po przeprowadzonej inkwizycji... Sąd skazuje oskarżoną Jadwigę na chłostę pod pręgierzem, a Krzysztofa Zarzyckiego na więzienie, chłostę publiczną pod pręgierzem, grzywny na urząd i kościół oraz wygnanie z miasta (banicję) pod karą gardła w razie powrotu; na wstawiennictwo męża Jakuba Gmieły sąd łagodzi wykonanie wobec żony.""",
        "uwagi": "Jeden z najostrzejszych wyroków obyczajowo-kryminalnych w księdze (chłosta pod pręgierzem i banicja).",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 160,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 76v (pag. 77v)",
        "data_rok": "1690",
        "data_szczegolowa": "16 VI 1690 (Feria Quinta in Crastino S. Viti)",
        "kategoria": "Przysięgi i spory cywilne",
        "osoby_i_podmioty": "Grzegorz Polak, Smarkaczanka [Szmarhaianka?] (Żydówka), Maciał [Macias?], Stanisław Nawrocki (rajca), Anna Nawrocka, Katarzyna Mrożanka (służąca), Szymon Sosnowczyk [Słonowczyk?], Marianna Jasieńczówna, Wojciech Dubaj [Dąb?], Jan Jasieniec",
        "kwoty_podatki": "10 gr, 20 gr",
        "opis_pozycji": "Sesja 16 VI 1690 r.: 1) Sprawa Grzegorza Polaka przeciw Żydówce Smarkaczance o zastawiony kożuch za 10 gr (sprzedany za 20 gr). 2) Odroczenie sprawy Maciała z Polakiem. 3) Uwolnienie rajcy Stanisława Nawrockiego, jego żony Anny i służącej Katarzyny Mrożanki od przysięgi oczyszczającej wskutek niestawiennictwa powódki. 4) Początek procesu Szymona Sosnowczyka i Marianny Jasieńczówny przeciw Wojciechowi Dubajowi o część roli po matce (nakaz stawienia Jana Jaśieńca).",
        "transkrypcja": """Actum Crasnicij coram Iudicio Advocatali et Scabinali Feria Quinta in Crastino Festi S. Viti et Modesti Martyrum [16 VI] Anno 1690.
Inter H. Gregorium Polak et Infidam Smarkaczanka [Szmarhaianka?]
O zastawiony kożuch za groszy 10, sprzedany przez Żydówkę za groszy 20... Sąd nakazuje przysięgę na wartość.

Inter Maciał [Macias?] et eundem Polak
Dylacja do kontynuacji z Żydówką.

Terminus praestandi Juramenti Nawrochio
Stanęli do wykonania przysięgi sławetny Stanisław Nawrocki rajca z żoną Anną i służącą Katarzyną Mrożanką; ponieważ powódka nie stawiła się, sąd uwalnia ich od przysięgi i zarzutów.

Inter H. Simonem Sosnowczyk [Słonowczyk?] et Mariannam Jasieńczówna Conjuges Actores et H. Albertum Dubaj [Dąb?]
W sprawie o część roli po matce... odłożone do piątku bliskiego na stawienie Jana Jaśieńca.""",
        "uwagi": "Oczyszczenie rajcy Stanisława Nawrockiego z zarzutu kradzieży 20 zł.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 161,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 77r (pag. 78)",
        "data_rok": "1690",
        "data_szczegolowa": "16 VI – 19 VI 1690",
        "kategoria": "Banicje, przysięgi i spory",
        "osoby_i_podmioty": "Grzegorz Roguski [Przytulski?], Kazimierz Roguski, Paweł Słomkowski (rajca), Krzysztof Zarzycki, Andrzej Sado, Baltazar Szafrański [Łukasik?], Janek z Suchyni, Maciej Kępa",
        "kwoty_podatki": "20 zł",
        "opis_pozycji": "1) Dylacja w sprawie Grzegorza i Kazimierza Roguskich przeciw rajcy Pawłowi Słomkowskiemu o rolę Kaczmarkowską i 20 zł. 2) Przysięga wygnanego z miasta Krzysztofa Zarzyckiego (skazanego za cudzołóstwo), że opuści Kraśnik i przedmieścia oraz nikomu nie będzie szkodził. 3) Sesja 19 VI 1690 r.: sprawy Andrzeja Sado przeciw Baltazarowi Szafrańskiemu oraz Janka ze wsi Suchyni przeciw Maciejowi Kępie.",
        "transkrypcja": """Inter H. Gregorium et Casimirum Roguski [Przytulski?] Actores et Fam. Paulum Słomkowski
W sprawie o część roli Kaczmarkowskiej... dylacja do okazania zapisu lub fl. 20.

Christophorus Zarzycki Juramentum Praestitit
Za popełnienie cudzołóstwa skazany na wygnanie Krzysztof Zarzycki złożył przysięgę przed sądem, iż z miasta i przedmieść wychodzi, więcej w nim mieszkać ani nikomu szkodzić nie będzie.

Actum Crasnicij coram Iudicio Advocatali et Scabinali Feria Secunda ante Festum Nativitatis S. Joannis Baptistae [19 VI] 1690.
Inter H. Andream Sado Actorem et Lab. Balthasarum Szafrański [Łukasik?]
O wóz i zagon z owsem... odłożone do niedzieli.

Inter Lab. Janek de Villa Suchynia et H. Mathiam Kępa Citt.
Dylacja do trzeciego dnia.""",
        "uwagi": "Wykonanie wyroku banicji na Krzysztofie Zarzyckim (przysięga opuszczającego miasto).",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 162,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 77v (pag. 78v)",
        "data_rok": "1690",
        "data_szczegolowa": "19 VI 1690",
        "kategoria": "Spory spadkowe o grunty",
        "osoby_i_podmioty": "Szymon Sosnowczyk, Marianna Jasieńczówna, Jan Jasieniec, Barbara Krzyżewska [Krzyżówna?] (zm.), Tomasz Krzyżewski (zm.), Wojciech Dubaj",
        "kwoty_podatki": "—",
        "opis_pozycji": "Szczegółowy wyrok w procesie spadkowym Szymona Sosnowczyka i Marianny Jasieńczówny przeciw Wojciechowi Dubajowi o trzecią część roli zwanej Jasieńcowska, sprzedanej przez Jana Jaśieńca po śp. Barbarze i Tomaszu Krzyżewskich; sąd przyznaje prawo dziedziczne powódce i nakazuje Dubajowi ustąpić z roli.",
        "transkrypcja": """Inter H. Simonem Sosnowczyk [Piotrowczyk?] et Mariannam Jasieńczówna... et Albertum Dubaj [Citatum].
W sprawie o trzecią część roli Jasieńcowskiej, którą Jan Jasieniec po śp. Barbarze Krzyżewskiej [Krzyżówna?] i Tomaszu Krzyżewskim sprzedał Wojciechowi Dubajowi... Sąd uznaje dziedziczne prawo powódki Marianny Jasieńczówny i nakazuje pozwanemu Wojciechowi Dubajowi ustąpić z tej części roli.""",
        "uwagi": "Kontynuacja regresowa na skanie #163.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 163,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 78r (pag. 79)",
        "data_rok": "1690",
        "data_szczegolowa": "19 VI 1690",
        "kategoria": "Ewikcje i transakcje rodzinne",
        "osoby_i_podmioty": "Wojciech Dubaj, Jan Jasieniec, Jakub Dubaj, Szymon Lechwarzyk, Adam Bębik, Marianna Łukaszczykowa, Paweł Łukaszczyk, Anna Bębikówna, Maciej Kępka, Jadwiga Kępianka (zm.), Walenty Florian Janaszkiewicz (wójt)",
        "kwoty_podatki": "60 zł (w tym 10 zł wyderkafu)",
        "opis_pozycji": "1) Wyrok regresowy w sprawie Wojciecha Dubaja przeciw Janowi Jaśieńcowi o zwrot kosztów po utracie trzeciej części roli Jasieńcowskiej. 2) Akt sprzedaży i ugody rodzinnej zawarty przed wójtem Walentym Janaszkiewiczem przez Adama Bębika z córkami Marianną Łukaszczykową i panną Anną, ustępujących grunt na Podlesiu po śp. Jadwidze Kępiance na rzecz wuja Macieja Kępki za 60 zł.",
        "transkrypcja": """Inter H. Albertum Dubaj et H. Joannem Jasieniec Citt.
W sprawie o ewikcję po dekrecie oddającym część roli... Sąd nakazuje Janowi Jaśieńcowi zwrócić Dubajowi poniesione nakłady i należną część ceny.

H. Adamus Bębik cum Honestis Marina Łukaszczykowa et Anna Virgine
W domu sławetnego Walentego Janaszkiewicza wójta stanęli Adam Bębik oraz córki jego Marianna (żona Pawła Łukaszczyka) i panna Anna w asystencji wuja Macieja Kępki: sprzedali grunt na Podlesiu po śp. matce Jadwidze Kępiance wujowi Maciejowi Kępce za sumę złotych sześćdziesiąt...""",
        "uwagi": "Realizacja ugody rodzinnej po procesie spadkowym ze skanów #149–#150.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 164,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 78v (pag. 79v)",
        "data_rok": "1690",
        "data_szczegolowa": "19 VI 1690",
        "kategoria": "Transakcje rodzinne i kwitacje",
        "osoby_i_podmioty": "Adam Bębik, Marianna Łukaszczykowa, Anna Bębikówna, Maciej Kępka, Wojciech Kępka (zm.)",
        "kwoty_podatki": "60 zł, 30 zł",
        "opis_pozycji": "1) Dokończenie wieczystej rezygnacji gruntu na Podlesiu przez Adama Bębika i jego córki na rzecz Macieja Kępki za 60 zł (z uwzględnieniem 30 zł po śp. Wojciechu Kępce). 2) Kwitacja udzielona przez Adama Bębika swoim córkom Mariannie i Annie z sumy 30 zł zasądzonej dekretem z 24 V 1690 r.",
        "transkrypcja": """...złotych sześćdziesiąt (fl. 60)... zapisane w księgach przez śp. Wojciecha Kępkę... Resignatio in Acta perpetua.

H. Adamus Bębik Filias suas ex Summa florenorum 30 Quietat
Przed Urzędem Adam Bębik kwituje córki swoje Mariannę żonę Pawła Łukaszczyka i pannę Annę z sumy fl. 30 z dekretu sądowego, uwalniając je od dalszych roszczeń.""",
        "uwagi": "Zakończenie rozliczeń rodzinnych Bębików i Kępków.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 165,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 79r (pag. 80)",
        "data_rok": "1690",
        "data_szczegolowa": "19 VI – 23 VI 1690",
        "kategoria": "Długi i dobra klasztorne",
        "osoby_i_podmioty": "Paweł Łukaszczyk, Marianna Łukaszczykowa, Anna Bębikówna, ks. Stanisław Kobierski (przeor Konwentu), ks. Jan Chrzciciel Rudnicki (promotor Bractwa Różańca Św.), Tomasz Bębik",
        "kwoty_podatki": "30 zł, 20 zł",
        "opis_pozycji": "1) Uznanie długu 30 zł przez Pawła i Mariannę Łukaszczyków na rzecz szwagierki Anny Bębikówny. 2) Sesja 23 VI 1690 r. (wigilia św. Jana Chrzciciela) przed połączonym urzędem radziecko-wójtowskim: sprzedaż czwartej części roli zwanej Szpakówka [Kłopotówka?] przez przeora Stanisława Kobierskiego i ks. Jana Rudnickiego w imieniu Konwentu Kraśnickiego na rzecz Tomasza Bębika za 20 zł.",
        "transkrypcja": """H. Paulus Łukaszczyk recognovit Debitum Annae Bębikówna
Paweł Łukaszczyk z Marianną żoną swoją zeznaje dług fl. 30 na rzecz szwagierki swojej Anny Bębikówny.

Actum Crasnicij coram Officio Composito tam Consulari quam Advocatali et Scabinali Jurato Crasnicensi Feria Sexta in Vigilia Festi Nativitatis S. Joannis Baptistae [23 VI] Anno 1690.
Adm. Rndi Patres Conventus Crasnicensis H. Thomae Bębik Quartam partem agri dicti Szpakówka [Kłopotówka?] Resignant.
Wielebni ojcowie Stanisław Kobierski przeor i Jan Chrzciciel Rudnicki promotor Bractwa Różańca Świętego imieniem całego Konwentu Kraśnickiego sprzedali i zrezygnowali czwartą część roli zwanej Szpakówka uczciwemu Tomaszowi Bębikowi za sumę złotych polskich dwadzieścia (fl. 20) gotówką.""",
        "uwagi": "Wspólne posiedzenie rady i ławy (Officium Compositum) przy sprzedaży gruntu klasztornego.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 166,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 79v (pag. 80v)",
        "data_rok": "1690",
        "data_szczegolowa": "23 VI 1690",
        "kategoria": "Szpitale i transakcje (wpis niedokończony)",
        "osoby_i_podmioty": "Prowizorowie Szpitala Św. Ducha, Tomasz Bębik",
        "kwoty_podatki": "—",
        "opis_pozycji": "Niewypełniony nagłówek transakcji na górze karty: Prowizorowie Szpitala Św. Ducha z ubogimi przekazują Tomaszowi Bębikowi czwartą część roli Lubuszowskiej (reszta karty pusta).",
        "transkrypcja": """Provisores Hospitalis S. Spiritus una cum Pauperibus H. Thomae Bębik Quartam partem agri dicti Lubuszowska pro Summa florenorum [puste]
[reszta karty pozostała niezapisana].""",
        "uwagi": "Niewypełniony formularz transakcji szpitalnej.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 167,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 80r (pag. 81)",
        "data_rok": "1690",
        "data_szczegolowa": "23 VI 1690",
        "kategoria": "Wyderkafy i dobra klasztorne",
        "osoby_i_podmioty": "Paweł Kałmachowicz [Kałmucki?], Andrzej Rymkowicz [Szymkowicz?] (zm.)",
        "kwoty_podatki": "200 zł",
        "opis_pozycji": "Wznowienie i potwierdzenie przez Pawła Kałmachowicza i sukcesorów po śp. Andrzeju Rymkowiczu zapisu sumy 200 zł na rzecz Konwentu Kanoników Regularnych Laterańskich na gruncie zwanym Niwka Kałmachowska (reszta karty pusta).",
        "transkrypcja": """H. Paulus Kałmachowicz [Kałmucki?] et Successores bini olim Andreae Rymkowicz [Szymkowicz?] Conventui Canonicorum Regularium Lateranensium reasumit Sumam et recognovit... pro Summa fl. 200 a Famato olim Andrea Rymkowicz et Consorte eius in fundo certo videlicet Niwka Kałmachowska.""",
        "uwagi": "Potwierdzenie wysokiego zapisu wyderkafowego (200 zł) dla kanoników regularnych.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 168,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 80v (pag. 81v)",
        "data_rok": "1690",
        "data_szczegolowa": "23 VI – 30 VI 1690",
        "kategoria": "Transakcje majątkowe i zamiany",
        "osoby_i_podmioty": "Wojciech Dubaj, Jan Jasieniec, Marianna Jasieńczówna, Jakub Dubaj, Szymon Lechwarzyk, Stanisław Błech (ławnik), Stanisław Szyrkiewicz (ławnik), Szymon Piotrowczyk, Maryna Piotrowczykowa, Wojciech Dubajczyk [Dubaj?]",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Ustąpienie części roli przez Wojciecha Dubaja na rzecz Jana Jaśieńca i jego siostry Marianny zgodnie z dekretem z 19 VI 1690 r. (w obecności ławników Stanisława Błecha i Stanisława Szyrkiewicza). 2) Zamiana (commutatio) części gruntu między Szymonem i Maryną Piotrowczykami a Wojciechem Dubajczykiem.",
        "transkrypcja": """H. Dubaj Albertus in Bona Joanni Jasieniec partem agri cedit
Przed Urzędem stanął Wojciech Dubaj i ustąpił część roli kupionej od Jana Jaśieńca (między miedzami Jakuba Dubaja a Szymona Lechwarzyka) zgodnie z dekretem sądu wójtowskiego z 19 VI 1690 w obecności ławników Stanisława Błecha i Stanisława Szyrkiewicza.

Honestus Simon Piotrowczyk cum Alberto Dubajchik [Dubaj?] commutat
Przed Urzędem stanął uczciwy Szymon Piotrowczyk z Maryną małżonką swoją i z Wojciechem Dubajczykiem dokonali zamiany części gruntu po Janie Jasieńcu.""",
        "uwagi": "Wykonanie wyroku w sprawie roli Jasieńcowskiej.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 169,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 81r (pag. 82)",
        "data_rok": "1690",
        "data_szczegolowa": "30 VI 1690",
        "kategoria": "Spory gromadzkie i szkody rolne",
        "osoby_i_podmioty": "Magdalena Janaszkiewiczowa [Sadowa?], Paweł Słomkowski (rajca), Tomasz Jagiełek, Jan Smorzek, Marcin Rymarczyk, Maciej Łatka, Stanisław Derak, Grzegorz Łochyński [Sychowicz?], Bartłomiej Włosek [Wróbel?], Maciej Biernatek, Krystyna [wdowa], Andrzej Panek, Wojciech Błachy, Tomasz Bębik",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Proces Magdaleny Janaszkiewiczowej i Pawła Słomkowskiego przeciw gromadzie przedmieszczan (Tomasz Jagiełek, Jan Smorzek, Marcin Rymarczyk, Maciej Łatka, Stanisław Derak, Grzegorz Łochyński, Bartłomiej Włosek, Maciej Biernatek i in.) o wypasienie owsa i żyta przez bydło przedmiejskie. 2) Sprawa wdowy Krystyny przeciw Andrzejowi Pankowi, Wojciechowi Błachemu i Tomaszowi Bębikowi o szkodę w prosie i życie.",
        "transkrypcja": """Inter Honoratam Magdalenam Janaszkiewiczowa [Sadowa?]... in cuius locum Fam. Paulus Słomkowski succedebat Actores et Thomam Jagiełek, Joannem Smorzek, Martinum Rymarczyk, Matthiam Łatka, Stanislaum Derak, Gregorium Łochyński [Sychowicz?], Bartholomaeum Włosek [Wróbel?], Matthiam Biernatek et alios generaliter omnes Circumoppidanos
W sprawie o wypasienie owsa i żyta... Sąd nakazuje przedmieszczanom wynagrodzić szkodę według dekretu.

Inter H. Chrystinam [Krystyna] Viduam et H. Andream Panek et Albertum Błachy et Thomam Bębik
W sprawie o poszkodowanie prosa i żyta... Sąd nakazuje zadośćuczynić według taksy.""",
        "uwagi": "Rzadki pozew zbiorowy przeciw całej gromadzie przedmieszczan (Circumoppidani).",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 170,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 81v (pag. 82v)",
        "data_rok": "1690",
        "data_szczegolowa": "30 VI 1690",
        "kategoria": "Działy spadkowe i transakcje",
        "osoby_i_podmioty": "Paweł Jasiołek, Agnieszka Jasiołkówna, Wojciech Jasiołek, Jan Jasiołek (zm.), Anna Jasiołkowa (zm.), Maryna Jasiołkowa, Tomasz Łukomski (ławnik), Adam Szpak [Szafranek?], Agnieszka Szpakowa",
        "kwoty_podatki": "30 zł (po 7 zł 15 gr)",
        "opis_pozycji": "Dział spadkowy i sprzedaż gruntu z chałupą za Bramą Krakowską przez rodzeństwo Jasiołków (Pawła, Agnieszkę i Wojciecha, dzieci śp. Jana Jasiołka z dwóch małżeństw, w obecności ławnika Tomasza Łukomskiego) na rzecz Adama i Agnieszki Szpaków za 30 zł (podzielone po 7 zł 15 gr).",
        "transkrypcja": """Honesti Paulus et Agnes H. olim Joannis Jasiołek primi voti filii... et Albertus ex Marina secunda sorte procreati H. Adamo Szpak [Szafranek?] et Agneti Consorti eius resignant.
Przed Urzędem stanęli uczciwi Paweł Jasiołek, siostra jego Agnieszka (z pierwszego małżeństwa z Anną) i Wojciech (z drugiego małżeństwa z Maryną), w obecności opiekuna Tomasza Łukomskiego ławnika: sprzedali grunt z chałupą za Bramą Krakowską Adamowi Szpakowi i Agnieszce małżonkom za złotych trzydzieści (fl. 30), po fl. 7 gr 15 na każdego z rodzeństwa.""",
        "uwagi": "Przejrzysty przykład równego podziału spłaty spadkowej między dzieci z dwóch małżeństw.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 171,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 82r (pag. 83)",
        "data_rok": "1690",
        "data_szczegolowa": "30 VI 1690",
        "kategoria": "Szpitale i wyderkafy",
        "osoby_i_podmioty": "Paweł Słomkowski (rajca, prowizor szpitala), Wojciech (starszy szpitalny), Wawrzyniec Dudek (starszy szpitalny), Zofia Dudkowa, Stanisław Szafrański [Łukasiewicz?] (zm. rajca), Tomasz Piechowicz [Łukomski?]",
        "kwoty_podatki": "50 zł (czynsz 3 zł 15 gr rocznie)",
        "opis_pozycji": "1) Kwitacja udzielona przez prowizora Szpitala Św. Ducha Pawła Słomkowskiego oraz starszych szpitalnych Wojciecha i Wawrzyńca Dudka dla Tomasza Piechowicza [Łukomskiego?] z odbioru 50 zł legowanych testamentem śp. rajcy Stanisława Szafrańskiego. 2) Zapis wyderkafowy 50 zł (czynsz 3 zł 15 gr rocznie) przez Wawrzyńca Dudka i jego żonę Zofię na rzecz Szpitala Św. Ducha.",
        "transkrypcja": """Famatus Thomas Piechowicz [Łukomski?] per Provisores Hospitalis S. Spiritus Ecclesiae... Quietatus.
Paweł Słomkowski rajca prowizor Szpitala Św. Ducha z dwoma starszymi szpitalnymi Wojciechem i Wawrzyńcem Dudek kwitują Tomasza Piechowicza z odbioru fl. 50 legowanych testamentem śp. rajcy Stanisława Szafrańskiego [Łukasiewicz?].

H. Laurentius Dudek cum Consorte sua Sophia Hospitali S. Spiritus Censum reemptionis inscribunt.
Wawrzyniec Dudek mieszczanin kraśnicki z żoną Zofią zapisują Szpitalowi Św. Ducha sumę fl. 50 z rocznym czynszem wyderkafowym po fl. 3 gr 15 na ręce Pawła Słomkowskiego.""",
        "uwagi": "Pełna dokumentacja obrotu kapitałem wyderkafowym Szpitala Św. Ducha (dokończenie na #172).",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 172,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 82v (pag. 83v)",
        "data_rok": "1690",
        "data_szczegolowa": "28 VII 1690 (Feria Sexta post S. Annae)",
        "kategoria": "Obdukcje i szkody rolne",
        "osoby_i_podmioty": "Wawrzyniec Dudek, Tomasz Kopytko [Łopatyk?], Jakub Maryniak [Starobrat?], Jan Skarbowicz, Stanisław Szyrkiewicz (ławnik), Adam Soból (ławnik)",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Dokończenie wpisu Wawrzyńca Dudka dla Szpitala Św. Ducha. 2) Sesja 28 VII 1690 r. (piątek po św. Annie): oględziny szkody w zbożu na łące Jana Skarbowicza oraz obdukcja ran małoletniego chłopca Jakuba Maryniaka zgłoszone przez Tomasza Kopytkę, przeprowadzone przez ławników Stanisława Szyrkiewicza i Adama Sobola.",
        "transkrypcja": """...do zapłacenia czynszu... zapisano.

Actum Crasnicij coram Judicio Advocatali et Scabinali Jurato Crasnicensi Feria Sexta post Festum S. Annae Matris B.V. Mariae [28 VII] 1690.
Pro parte H. Thomae Kopytko [Łopatyk?] Visio damni Una cum Obductione Vulnerum Adolescentis Jacobi Maryniak [Starobrat?]
Przed Urzędem stanął Tomasz Kopytko przedmieszczanin kraśnicki żądając oglądania szkody w zbożu oraz obdukcji ran małoletniego Jakuba Maryniaka chłopca służebnego; delegowani ławnicy Stanisław Szyrkiewicz i Adam Soból opisali szkodę i rany zadane przez Jana Skarbowicza...""",
        "uwagi": "Dokończenie obdukcji na skanie #173.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 173,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 83r (pag. 84)",
        "data_rok": "1690",
        "data_szczegolowa": "28 VII – 1 VIII 1690",
        "kategoria": "Obdukcje i protestacje żydowskie",
        "osoby_i_podmioty": "Jakub Maryniak, Jan Skarbowicz, Sender (Żyd)",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Dokończenie obdukcji małoletniego Jakuba Maryniaka (sińce na plecach i ręce zadane przez Jana Skarbowicza i jego żonę). 2) Sesja 1 VIII 1690 r. (św. Piotra w Okowach): niewypełniony nagłówek protestacji Żyda Sendera przeciw Synagodze Żydów Kraśnickich.",
        "transkrypcja": """...dwa sińce wzdłuż pleców i na prawej ręce zadane przez Jana Skarbowicza i jego żonę...

Actum Feria Sexta ipso Festo S. Petri in Vinculis [1 VIII] 1690.
Infidelis Sender contra Synagogam Judaeorum Crasnicensium Protestatio
[tylko nagłówek — reszta strony pozostała niezapisana].""",
        "uwagi": "Niewypełniony nagłówek rzadkiego sporu Żyda Sendera z własną gminą (synagogą).",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 174,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 83v (pag. 84v)",
        "data_rok": "1690",
        "data_szczegolowa": "1 VIII 1690 (In Festo S. Petri in Vinculis)",
        "kategoria": "Obdukcje",
        "osoby_i_podmioty": "Agnieszka Derakowa, Stanisław Derak, Anna Derakówna, Szymon Derak, Stanisław Szyrkiewicz (ławnik), Maciej Kałka [Katka?], Adam Soból (ławnik), Wawrzyniec Skowron [Szymanowczyk?], Łukasz Kilianek, Wawrzyniec Kilian, Stanisław Błech (ławnik)",
        "kwoty_podatki": "—",
        "opis_pozycji": "Sesja 1 VIII 1690 r. (św. Piotra w Okowach) — trzy obdukcje ran: 1) Agnieszki Derakowej (żony Stanisława) i jej małoletniej córki Anny pobitych przez ludzi Szymona Deraka. 2) Macieja Kałki zranionego w rękę przez Wawrzyńca Skowrona. 3) Początek obdukcji małoletniego Łukasza Kilianka syna Wawrzyńca Kiliana (spisanej przez ławnika Stanisława Błecha).",
        "transkrypcja": """Actum Crasnicij coram Officio Advocatali et Scabinali Feria Sexta in Festo S. Petri in Vinculis [1 VIII] 1690.
Obductio Vulnerum H. Agnetis H. Stanislai Derak Consortis et Filiae Annae
Agnieszka żona Stanisława Deraka okazała rany swoje i małoletniej córki Anny przed ławnikiem Stanisławem Szyrkiewiczem: sińce na lewej ręce, prawej łopatce i boku zadane przez ludzi Szymona Deraka.

Obductio Vulnerum H. Mathiae Kałka [Katka?]
Ławnik Adam Soból opisał ranę ciętą palca prawej ręki zadaną przez Wawrzyńca Skowrona [Szymanowczyk?].

Obductio Vulnerum Adolescentis Lucae Kilianek
Ławnik Stanisław Błech delegowany do oglądania ran małoletniego Łukasza Kilianka syna Wawrzyńca Kiliana...""",
        "uwagi": "Trzy kolejne obdukcje z jednego dnia (1 VIII 1690).",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 175,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 84r (pag. 85)",
        "data_rok": "1690",
        "data_szczegolowa": "19 VIII 1690",
        "kategoria": "Testamenty i kronika miejska",
        "osoby_i_podmioty": "Stanisław (syn testatora), Szymon (syn testatora), Grzesiek (dłużnik)",
        "kwoty_podatki": "200 zł, 40 zł, 10 zł (Szpital)",
        "opis_pozycji": "1) Dokończenie testamentu mieszczanina kraśnickiego (brak początku na zaginionej karcie): legaty na rolę Kuśnierzówkę na Podlesiu (200 zł) i ogród dla synów Stanisława i Szymona, 40 zł oraz 10 zł dla Szpitala. 2) Unikalna notatka kronikarsko-meteorologiczna z 19 VIII 1690 r. o wielkiej pladze szarańczy, która przez dwa dni ciągnęła nad Kraśnikiem aż za Wisłę.",
        "transkrypcja": """...rolę Kuśnierzówkę na Podlesiu wartości fl. 200 dla synów Stanisława i Szymona... ogród na Podlesiu synowi Stanisławowi... fl. 40 oraz fl. 10 dla Szpitala... testament do akt zapisany.

W Sobotę na Zawitę po Wniebowzięciu Najświętszej Panny to jest dnia 19 Miesiąca Sierpnia 1690. Niewidiana moc robactwa szarańczy przyszła do Kraśnika, które całe dwa dni siła jako największej chmury z rana i z południa aż za Wisłę zaleciawszy, wielkie szkody w zbożu uczyniła...""",
        "uwagi": "Sensacyjne odkrycie kronikarskie: współczesny opis plagi szarańczy nad Kraśnikiem 19 VIII 1690 r.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 176,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 84v (pag. 85v)",
        "data_rok": "1690",
        "data_szczegolowa": "21 VIII 1690 (Feria Secunda ante S. Bartholomaei)",
        "kategoria": "Spory cywilne i zeznania",
        "osoby_i_podmioty": "Tomasz Piasecki, Jan Bębik, Słomkówna [Pliszczówna?], Błażej Stachowicz [Staszek?], Jakub Aronowicz [Łazarowicz?] (Żyd), Sebastian Maćkowczyk, Stanisław Duka [Derak?], Elżbieta Starobratowa, Stanisław Derak",
        "kwoty_podatki": "8 zł, 12 zł",
        "opis_pozycji": "Sesja 21 VIII 1690 r. (poniedziałek przed św. Bartłomiejem): 1) Sprawa Tomasza Piaseckiego przeciw Janowi Bębikowi (dylacja na świadectwo i protestacja o 8 zł). 2) Sprawa Słomkówny przeciw Błażejowi Stachowiczowi. 3) Sprawa Żyda Jakuba Aronowicza przeciw Sebastianowi Maćkowczykowi o 12 zł długu. 4) Zeznanie Elżbiety Starobratowej na rzecz Stanisława Duki [Deraka?] w sprawie szkody i pobicia.",
        "transkrypcja": """Actum Crasnicij coram Iudicio Advocatali et Scabinali Jurato Crasnicensi Feria Secunda ante Festum S. Bartholomaei Apostoli [21 VIII] Anno 1690.
Inter H. Thomam Piasecki et H. Joannem Bębik
Dylacja na świadectwo do poniedziałku bliskiego; Jan Bębik protestuje o fl. 8.

Inter H. Słomkówna [Pliszczówna?] et H. Blasium Stachowicz [Staszek?]
Odłożone do bliższego terminu.

Inter Infidelem Jakub Aronowicz [Łazarowicz?] et Sobestianum Maćkowczyk
O dług fl. 12 z zapisu... Sąd nakazuje pozwanemu oddać dług.

Testimonium ex parte H. Stanislai Duka [Derak?]
H. Elżbieta Starobratowa zeznała o szkodzie i pobiciu...""",
        "uwagi": "Rozpoczęcie sporu Piaseckiego z Bębikiem (świadkowie na #177–#178).",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 177,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 85r (pag. 86)",
        "data_rok": "1690",
        "data_szczegolowa": "21 VIII – 12 IX 1690",
        "kategoria": "Kontumacje i zeznania świadków",
        "osoby_i_podmioty": "Wawrzyniec Pliszka [Płachta?], Adam Bębik, Wojciech Głowiński [Kłodziński?], Wojciech Kłoda [Kłos?], Mosie Kopłowicz [Kapłowicz?] (Żyd), Wawrzyniec Skrzypek, Tomasz Piasecki, Anna Marcinkowska [Młynarczykówna? / Bańka?], Jan Bębik",
        "kwoty_podatki": "4 zł, 1 tymf",
        "opis_pozycji": "1) Dylacja w sprawie Wawrzyńca Pliszki przeciw Adamowi Bębikowi i Wojciechowi Głowińskiemu. 2) Kontumacja Wojciecha Kłody z instancji Żyda Mosiego Kopłowicza o 4 zł oraz kara zaoczna Wawrzyńca Skrzypka. 3) Sesja z września 1690 r. (Feria Tertia in die Exaltationis S. Crucis): zeznanie Anny Marcinkowskiej [Bańki?] na rzecz Tomasza Piaseckiego przeciw Janowi Bębikowi o znalezionego/zatrzymanego tymfa.",
        "transkrypcja": """Inter H. Laurentium Pliszka [Płachta?] et H. Adamum Bębik agentem cum H. Alberto Głowiński [Kłodziński?]
Dylacja do przyszłego terminu.

H. Albertus Kłoda [Kłos?] ex instantia Infidelis Mosi Kopłowicz [Kapłowicz?] Contumax
Pozwany skazany zaocznie o fl. 4 z karty.

Ex instantia eorumdem H. Laurentius Skrzypek simili in poena ab 6 testes declinavit.

Actum Crasnicij coram Judicio Advocatali et Scabinali Jurato Feria Tertia In die Festi Exaltationis S. Crucis Anno 1690.
Testimonium ex parte H. Thomae Piasecki
Uczciwa Anna Marcinkowska [Młynarczykówna? / Bańka?] zeznała pod przysięgą, iż przyszła do Jana Bębika po chleb i widziała na stole tymf, o którym żona Bębika mówiła, że go ma od Piaseckiego, choć wcześniej na Rynku mówiła, że go znalazła.""",
        "uwagi": "Ostatnia sesja sądowa wpisana do tomu Nr 14.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 178,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 85v (pag. 86v)",
        "data_rok": "1690",
        "data_szczegolowa": "IX 1690",
        "kategoria": "Zeznania, kontumacje i spory rodzinne",
        "osoby_i_podmioty": "Maciej Łojkowski [Łoziński?], Tomasz Piasecki, Jan Bębik, Zofia Mudzyna, Maciej Pionik [Piwnik?], Błażej Stachowicz [Stachowiak?], Szymanowczykowa, Bębikowa [Wosikowa?]",
        "kwoty_podatki": "1 tymf",
        "opis_pozycji": "Ostatnie wpisy w księdze wójtowskiej: 1) Zeznanie Macieja Łojkowskiego na rzecz Tomasza Piaseckiego w sprawie tymfa i jarmarku. 2) Sprawa Zofii Mudzyny przeciw Maciejowi Pionikowi o śliwki. 3) Dylacja w sprawie Tomasza Piaseckiego z Janem Bębikiem. 4) Kontumacja Błażeja Stachowicza z instancji Szymanowczykowej. 5) Sprawa matki Bębikowej [Wosikowej?] przeciw synowi o nieposzanowanie matki (pod aresztem).",
        "transkrypcja": """H. Mathias Łojkowski [Łoziński?] ex instantia H. Thomae Piasecki adactus recognovit
Zeznaje o tymfie i sprzedaży na jarmarku w Kraśniku...

Inter H. Sophiam Mudzyna et H. Matthiam Pionik [Piwnik?]
W sprawie o śliwki w ogrodzie... sąd dopuszcza świadków.

Inter H. Thomam Piasecki et Joannem Bębik Citt.
Dylacja do piątku bliskiego.

H. Blaseus Stachowicz [Stachowiak?] ex instantia H. Szymanowczykowa Contumax
Skazany zaocznie o zniewagę słowną.

Inter H. Bębikowa [Wosikowa?] Actricem et Filium eius
W sprawie o nieposzanowanie matki i szkodę... odłożone do piątku bliskiego pod aresztem.""",
        "uwagi": "Ostatnia zapisana karta księgi wójtowskiej 1689–1690.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 179,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "Metryka końcowa mikrofilmu",
        "data_rok": "1959",
        "data_szczegolowa": "3 XI 1959 (metryka mikrofilmu)",
        "kategoria": "Metryka archiwalna",
        "osoby_i_podmioty": "Wojewódzkie Archiwum Państwowe w Lublinie (metryka końcowa mikrofilmu nr 110406)",
        "kwoty_podatki": "—",
        "opis_pozycji": "Metryka końcowa mikrofilmu nr 110406 z dnia 3 XI 1959 r. wykonana w Laboratorium Mikrofilmowym Archiwum Dokumentacji Mechanicznej dla Akta Miasta Kraśnika, Nr tomu 14.",
        "transkrypcja": """WOJEWÓDZKIE ARCHIWUM PAŃSTWOWE LUBLIN
AKTA MIASTA: KRAŚNIKA
NR TOMU 14
NR MIKROFILMU 110406
LAB. MIKROFILM. ARCH. DOKUM. MECHANICZNEJ
Koniec
DN. 3 M-C 11 ROK 1959 r.""",
        "uwagi": "Ostatni skan (179/179) zamykający jednostkę archiwalną 35/40/0/1/25.",
        "link_swa": swa_url
    }
]

data.extend(part7_records)

# Reconciliation Pass (Sekcja III Krok 5 SKILL.md):
# Weryfikacja ciągłości numeracji, niepustych pól transkrypcja/link_swa i datowania
assert len(data) == 179, f"Oczekiwano 179 skanów, jest {len(data)}"
assert [r["nr_skanu"] for r in data] == list(range(1, 180)), "Błąd ciągłości nr_skanu!"
for r in data:
    assert r.get("transkrypcja", "").strip(), f"Brak transkrypcji na skanie #{r['nr_skanu']}"
    assert r.get("link_swa") == swa_url, f"Błędny link_swa na skanie #{r['nr_skanu']}"

with open('main_data_j25_part7.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f"Zapisano main_data_j25_part7.json: {len(data)} skanów (100% woluminu, Reconciliation Pass OK).")
