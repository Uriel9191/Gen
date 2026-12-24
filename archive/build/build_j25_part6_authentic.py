# -*- coding: utf-8 -*-
import json

with open('main_data_j25_part5.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

assert len(data) == 125, f"Oczekiwano 125 skanów w part5, jest {len(data)}"

swa_url = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990171"

part6_records = [
    {
        "nr_skanu": 126,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 59v (pag. 60v)",
        "data_rok": "1690",
        "data_szczegolowa": "22 II 1690 (Feria Quarta post Reminiscere)",
        "kategoria": "Transakcje majątkowe i długi",
        "osoby_i_podmioty": "Ewa Kłopotowa, Jan Kłopot (zm.), Maryna Kłopotówna, Anna Kłopotówna, Stefan Kałabucha (zm.), Maciej Skowacz, Maciej Śmietka [Śmietko?] zw. Kałabucha, Tomasz Kłopot (zm.), Jan Cielęca [Ciele?], Ajzyk (Żyd), Luttorek [Lutorek?] (Żyd), Sebastian Maćkowczyk",
        "kwoty_podatki": "45 zł, 12 zł",
        "opis_pozycji": "1) Sesja 22 II 1690 r.: uroczysta cesja prawa (sprzedaż roli za 45 zł) przez Ewę Kłopotową, wdowę po Janie Kłopocie, wraz z córkami Maryną i Anną (wdową po Stefanie Kałabusze) na rzecz zięcia Macieja Skowacza. 2) Sprawa Żydów Ajzyka i Luttorka przeciw Sebastianowi Maćkowczykowi o 12 zł długu.",
        "transkrypcja": """Actum Crasnicij coram Judicio Advocatali et Scabinali Feria Quarta post Dominicam Reminiscere Quadragesimalis [22 II] 1690.
H. Kłopotowa olim H. Joannis Kłopot Consors cum Filiabus suis H. Mathiae Skowacz Generi sui Jus Cedit.
Przed Urzędem i Aktami niniejszymi... oblicznie stanąwszy uczciwa Ewa Kłopotowa niegdyś sławetnego Jana Kłopota pozostała małżonka wdowa, także Maryna jej rodzona i Anna niegdyś Stefana Kałabuchy małżonka, córki po nieboszczyku Janie Kłopocie spłodzone, z pomocą opiekuna Macieja Śmietki [Śmietko?] alias Kałabuchy... ustąpiły połowę roli własnej za złotych 45 (fl. 45) monety dobrej zięciowi Maciejowi Skowaczowi między miedzami śp. Tomasza Kłopota a śp. Jana Cielęcy [Ciele?].

Inter Infidelem Ayzyk nec non Infidelis Luttorek [Lutorek?] agen. et H. Sebastianum Maćkowczyk Citt.
W sprawie o dług fl. 12 z zapisu przeciw pozwanemu... sąd nakazuje zapłatę.""",
        "uwagi": "Na marginesie lewym streszczenia obu wpisów.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 127,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 60r (pag. 61)",
        "data_rok": "1690",
        "data_szczegolowa": "22 II – 1 III 1690",
        "kategoria": "Długi i spory cechowe",
        "osoby_i_podmioty": "Stanisław Maćkowczyk, Jakub Żak [Żbik?], Michał Piotrowczyk, Anna Staworzakowa [Staworzak], Ewa Skrzypnik [Skrzypczyk?], Szymon Skrzypczak, Franciszek Mierzwiński (kupiec z Janowa), Jan Bębik",
        "kwoty_podatki": "15 zł, 5 zł",
        "opis_pozycji": "1) Sprawa Stanisława Maćkowczyka przeciw Jakubowi Żakowi o 15 zł długu. 2) Sprawa Michała Piotrowczyka przeciw Annie Staworzakowej o przysięgę. 3) Sprawa Ewy Skrzypnik przeciw Szymonowi Skrzypczakowi o 5 zł. 4) Sesja 1 III 1690 r. (środa po Oculi): sprawa Franciszka Mierzwińskiego kupca z Janowa przeciw Janowi Bębikowi i towarzyszom cechu szewskiego.",
        "transkrypcja": """Inter H. Stanislaum Maćkowczyk et H. Jacobum Żak [Żbik?] Citt.
Na terminie dzisiejszym o fl. 15 długu... Sąd nakazuje pozwanemu przysięgę lub zapłatę.

Inter H. Michaelem Piotrowczyk et H. Annam Staworzakowa [Staworzak]
Na terminie dzisiejszym do juramentu... odłożone z vadium.

Inter H. Evam Skrzypnik [Skrzypczyk?] et H. Simonem Skrzypczak
Skarży się aktorka na pozwanego o pożyczone fl. 5... Sąd nakazuje oddać lub przysiąc.

Actum Crasnicij coram Iudicio Advocatali et Scabinali Feria Quarta post Dominicam Oculi [1 III] 1690.
Inter H. Franciscum Mierzwiński Mercatorem Civitatis Janoviensis et H. Joannem Bębik Citt. Sociis Contubernii Sutorum
W sprawie na terminie dzisiejszym między aktorem kupcem janowskim a Janem Bębikiem o zatrzymanie rzeczy w gospodzie...""",
        "uwagi": "Kontynuacja kontaktów gospodarczych i sporów między kupcami z Janowa a rzemieślnikami kraśnickimi.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 128,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 60v (pag. 61v)",
        "data_rok": "1690",
        "data_szczegolowa": "1 III – 6 III 1690",
        "kategoria": "Szpitale, arendy i długi",
        "osoby_i_podmioty": "ks. Stanisław Kępski [Krzemiński?] (prepozyt Szpitala Św. Ducha), Jan Knotek (arendarz), Czymcha [Szyma?] (Żydówka), Jakub Wardęga, Wojciech Staszek, Szymon Sado [Szwiec?] (wójt gromadzki z Budzynia)",
        "kwoty_podatki": "2 zł 20 gr, 11 zł 12 gr, 5 zł, 4 zł 18 gr, 3 zł 6 gr",
        "opis_pozycji": "1) Proces ks. Stanisława Kępskiego prepozyta Szpitala Św. Ducha przeciw Janowi Knotkowi arendarzowi kraśnickiemu o zaległe czynsze z regestru (11 zł 12 gr, 2 zł 20 gr, 5 zł, 4 zł 18 gr). 2) Sprawa Żydówki Czymchy przeciw Jakubowi Wardędze o 2 zł 20 gr i 3 zł 6 gr. 3) Sesja 6 III 1690 r. (poniedziałek po Laetare): zeznanie Szymona Sado wójta gromadzkiego z Budzynia na rzecz Wojciecha Staszka.",
        "transkrypcja": """Inter Adm. Rndum Stanislaum Kępski [Krzemiński?] Prepositum Hospitalis S. Spiritus et H. Joannem Knotek Arrendatorem Crasniciensem Citt.
W sprawie na terminie dzisiejszym o zatrzymane fl. 2 gr 20, fl. 11 gr 12 i fl. 5 z regestru czynszów szpitalnych... Sąd nakazuje pozwanemu rozliczyć się i zapłacić fl. 11 gr 12 oraz fl. 4 gr 18.

Inter Infidam Czymcha [Szyma?] et H. Jacobum Wardęga
Skarży się aktorka na pozwanego o fl. 2 gr 20 i fl. 3 gr 6 za towar... Sąd nakazuje zapłatę.

Actum Crasnicij coram Iudicio Advocatali et Scabinali Feria Secunda post Dominicam Laetare [6 III] 1690.
Ex parte H. Alberti Staszek Testimonium
H. Simon Sado alias Szwiec wójt gromadzki z Przedmieścia Budzynia godny wiary zeznawał pod przysięgą...""",
        "uwagi": "Cenny wpis o arendarzu miejskim Janie Knotku i prepozycie szpitala Św. Ducha.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 129,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 61v (pag. 62v)",
        "data_rok": "1690",
        "data_szczegolowa": "15 III – 17 III 1690",
        "kategoria": "Protestacje i bójki",
        "osoby_i_podmioty": "Szymon Sado (wójt gromadzki z Budzynia), Józef Robak, Paweł Łaska (ławnik), Szymon Krochyna [Krowina?], Maciej Młynarczyk",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Sesja 15 III 1690 r. (środa po Judica): protestacja Szymona Sado wójta gromadzkiego z Budzynia (z ławnikiem Pawłem Łaską i zięciem Szymonem Krochyną) przeciw pracowitemu Józefowi Robakowi o najście na dom i pobicie oraz druga protestacja przeciw Maciejowi Młynarczykowi. 2) Sesja 17 III 1690 r. (piątek po Judica): dopuszczenie dowodu ze świadków w sprawie Szymona Sado z Maciejem Młynarczykiem.",
        "transkrypcja": """Actum Crasnicij coram Judicio Advocatali et Scabinali Feria Quarta post Dominicam Judica [15 III] 1690.
H. Simon Sado contra L. Josephum Robak Protestatio
Do Urzędu oblicznie przyszedłszy uczciwy Szymon Sado wójt gromadzki z Budzynia z ławnikiem Pawłem Łaską i zięciem swoim Szymonem Krochyną [Krowina?] protestował się przeciwko pracowitemu Józefowi Robakowi, iż ten zapomniawszy bojaźni Bożej i prawa pospolitego napadł na zięcia w domu protestanta, wyzywał i bił...

Idem contra H. Mathiam Młynarczyk Protestatio
Tenże Szymon Sado protestował się przeciwko Maciejowi Młynarczykowi o współudział w napaści z Józefem Robakiem...

Actum Crasnicij coram Judicio Advocatali et Scabinali Feria Sexta post Dominicam Judica [17 III] 1690.
Inter H. Simonem Sado et H. Matthiam Młynarczyk Citt.
Pozwany zaprzecza; sąd dopuszcza dowód ze świadków.""",
        "uwagi": "Początek głośnego sporu wójta gromadzkiego Budzynia Szymona Sado z Józefem Robakiem (świadkowie na #132–#133).",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 130,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 62r (pag. 63)",
        "data_rok": "1690",
        "data_szczegolowa": "17 III – 22 III 1690",
        "kategoria": "Kwitacje, opieka i spory",
        "osoby_i_podmioty": "Maciej Rymarczyk, Stanisław Kafel [Kafarski?], Anna Moskówna [Moskalik?], Maciej Moska, Ewa Wróblowska [Wosikowska?], Ferdynand Doświadczyński (zm.), Adam Soból (ławnik), Józef Madejczyk, Dorota Madejczykowa, Anna Mudzyna [Budzyna?], Franciszek Szarski [Szwedzki?], Grzegorz Knapik [Knapek?] z Pasieki, Wojciech Cieślik, Błażej Knapik",
        "kwoty_podatki": "2 zł, 1 zł, 6 zł, 15 zł",
        "opis_pozycji": "1) Sprawa Macieja Rymarczyka przeciw Stanisławowi Kaflowi o płótno i 2 zł. 2) Kwitacja Anny Moskówny (żony Macieja Moski) dla Ewy Wróblowskiej z sumy 6 zł po śp. Ferdynandzie Doświadczyńskim. 3) Przysięga Józefa Madejczyka jako opiekuna żony Doroty na 15 zł. 4) Sesja 22 III 1690 r. (Wielka Środa): sprawa Anny Mudzyny (z asystą Franciszka Szarskiego) przeciw Grzegorzowi Knapikowi z Pasieki i parobkowi Wojciechowi Cieślikowi o pobicie.",
        "transkrypcja": """Inter H. Matthiam Rymarczyk et H. Stanislaum Kafel [Kafarski?]
Skarży się aktor na pozwanego o płótno i fl. 2 długu... Sąd nakazuje oddać płótno lub fl. 2.

H. Anna Moskówna [Moskalik?] H. Matthiae Moska Consors H. Evam Wróblowska [Wosikowska?] et eius successores de Summa florenorum Sex [6] Quietat
Kwituje z sumy fl. 6 z dawnego zapisu śp. Ferdynanda Doświadczyńskiego w obecności ławnika Adama Sobola.

H. Josephus Madejczyk Juramentum pro Tutore uxoris Dorotheae
Józef Madejczyk złożył przysięgę jako opiekun żony swojej Doroty na fl. 15.

Actum Crasnicij coram Judicio Advocatali et Scabinali Feria Quarta Magna [22 III] 1690.
Inter H. Annam Mudzyna [Budzyna?] cum Assistentia H. Francisci Szarski [Szwedzki?] Actricem et Laboriosum Gregorium Knapik [Knapek?] de Pasieka et Albertum Cieślik Famulum eius Inculpatos
W sprawie o pobicie i zniewagę... wzmiankowani Błażej Knapik i Bartłomiej z Pasieki.""",
        "uwagi": "Sesja sądowa odbyta w Wielką Środę 22 III 1690 r.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 131,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 62v (pag. 63v)",
        "data_rok": "1690",
        "data_szczegolowa": "22 III – 30 III 1690",
        "kategoria": "Testamenty i bractwa kościelne",
        "osoby_i_podmioty": "Anna Mudzyna, Grzegorz Knapik, Wojciech Wawrotko, Szymon Rosiński (rajca), Paweł Słomkowski (rajca), Jan Baranowicz (dawny rajca), Katarzyna Bobla [Boblowa?] (zm.)",
        "kwoty_podatki": "100 zł",
        "opis_pozycji": "1) Dokończenie dekretu w sprawie Anny Mudzyny z Grzegorzem Knapikiem. 2) Kwitacja Wojciecha Wawrotki dla konserwatorów Bractwa Różańca Świętego (Szymon Rosiński, Paweł Słomkowski, Jan Baranowicz) z sumy 100 zł. 3) Sesja 30 III 1690 r. (czwartek po Wielkanocy): zeznanie egzekutorów testamentu śp. Katarzyny Bobli (rajcy Pawła Słomkowskiego i Jana Baranowicza) o przekazaniu połowy roli na rzecz Bractwa Różańca Świętego.",
        "transkrypcja": """...wynagrodzić i zadośćuczynić w tej sprawie...

H. Albertus Wawrotko PP. Conservatores S. Rosarii... fl. 100 Quietat
Przed Urzędem stanąwszy Szymon Rosiński, Paweł Słomkowski i Jan Baranowicz konserwatorowie Bractwa Różańca Świętego... Wojciech Wawrotko kwituje z fl. 100.

Actum Crasnicij coram Iudicio Advocatali et Scabinali... Feria Quinta post Festa Solennia S. Paschatis [30 III] Anno 1690.
Przed Urzędem oblicznie stanąwszy sławetni Paweł Słomkowski rajca kraśnicki i Jan Baranowicz dawny rajca kraśnicki, egzekutorowie testamentu ostatniej woli śp. Katarzyny Bobli [Boblowa?]... zeznali, iż z woli jej zapisali i darowali połowę roli na Przedmieściu do Bractwa Różańca Świętego...""",
        "uwagi": "Ważne źródło do działalności Bractwa Różańca Świętego w Kraśniku.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 132,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 63r (pag. 64)",
        "data_rok": "1690",
        "data_szczegolowa": "30 III – 7 IV 1690",
        "kategoria": "Testamenty, długi i zeznania",
        "osoby_i_podmioty": "Katarzyna Bobla (zm.), Grzegorz Jarzyński, Błażej Skarbowicz [Stachowicz?], Walenty Florian Janaszkiewicz (wójt), Tomasz Wojczek [Wojtek?], Józef Robak, Jakub Kosik [Królik?], Szymon Sado",
        "kwoty_podatki": "80 zł, 30 zł",
        "opis_pozycji": "1) Dokończenie zapisu egzekutorów testamentu śp. Katarzyny Bobli (rola wartości 80 zł obok miedz Grzegorza Jarzyńskiego). 2) Zapis długu 30 zł Błażeja Skarbowicza dla egzekutorów testamentu Katarzyny Bobli. 3) Wielki Sąd Gajony Wyłożony (7 IV 1690 r.) pod przewodnictwem wójta Walentego Janaszkiewicza: zeznanie Jakuba Kosika w sprawie między Szymonem Sado (Tomaszem Wojczkiem) a Józefem Robakiem.",
        "transkrypcja": """...podług miedzy Grzegorza Jarzyńskiego... na ośmdziesiąt złotych (fl. 80) na rzecz Bractwa Różańca Świętego...

H. Blasius Skarbowicz [Stachowicz?] Executoribus Testamenti olim Honestae Catharinae Bobla florenos Triginta [30] debet
Zobowiązuje się wypłacić na św. Andrzeja Apostoła przyszłego.

Actum Crasnicij coram Judicio Exposito Magno Bannito per Famatum Valentinum Janaszkiewicz Advocatum et Judicem Ord. et Scabinos Crasnicienses... Feria Sexta post Dominicam Conductus Paschae [7 IV] Anno 1690.
Testimonium ex parte H. Thomae Wojczek [Wojtek?] contra L. Josephum Robak
H. Jacobus Kosik [Królik?] adactus ex parte H. Simonis Sado sub conscientia recognovit: jako Szymon Sado z zięciem i Wojczkiem... a Robak wpadł z kijem...""",
        "uwagi": "Zapis posiedzenia Wielkiego Sądu Gajonego Wyłożonego (Iudicium Expositum Magnum Bannitum).",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 133,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 63v (pag. 64v)",
        "data_rok": "1690",
        "data_szczegolowa": "7 IV 1690",
        "kategoria": "Zeznania świadków i manifestacje",
        "osoby_i_podmioty": "Jakub Kosik, Andrzej Jesionek, Szymon Sado, Józef Robak, Zofia Mudzyna, Katarzyna Mudzyna (zm.), Grzegorz Knapik z Pasieki, Bartłomiej (parobek z Pasieki)",
        "kwoty_podatki": "4 zł",
        "opis_pozycji": "1) Dokończenie zeznań Jakuba Kosika oraz zeznanie Andrzeja Jesionka na rzecz Szymona Sado w sprawie napaści Józefa Robaka. 2) Manifestacja i przysięga Zofii Mudzyny (córki śp. Katarzyny) na 4 zł kosztów przeciw Grzegorzowi Knapikowi i jego parobkowi Bartłomiejowi z Pasieki.",
        "transkrypcja": """...i zginęła jej rzecz, bo mu Robak wlazł...
2 Testis Andreas Jesionek ex instantia H. Simonis Sado sub juramento recognovit: na ulicy napotkał pod kałużą Wojczeka z Łaską, a Robak wypadł z wozu z kijem, gonił do domu i pobił...

H. Sophia Mudzyna Manifestatio
Na terminie dzisiejszym do wykonania przysięgi stanęła Zofia Mudzyna córka śp. Katarzyny przeciw Grzegorzowi Knapikowi poddanemu z Pasieki i Bartłomiejowi parobkowi jego; ponieważ pozwany nie stawił się, Zofia Mudzyna złożyła przysięgę na fl. 4 szkody i kosztów.""",
        "uwagi": "Kontynuacja procesu z mieszkańcami Pasieki (por. #130–#131).",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 134,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 64r (pag. 65)",
        "data_rok": "1690",
        "data_szczegolowa": "7 IV – 10 IV 1690",
        "kategoria": "Kontumacje, wykroczenia i zeznania",
        "osoby_i_podmioty": "Zofia Mudzyna, Maciej Młynarczyk, Szymon Sado, Józef Robak, Wojciech Kłyś [Kłyniecki?], Tomasz Bębik, Kępina [Kępa], Wosikowa [Wosik], Stanisław Sochwata [Sochacki?], Marcin Sanda [Sadowski?], Tomasz Danek, Szymon Sadyrz [Sadowski?], Wojciech Biegaj",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Dokończenie wpisu Zofii Mudzyny. 2) Kontumacja Macieja Młynarczyka z instancji Szymona Sado (areszt). 3) Skarga instygatora z ramienia wójta przeciw Wojciechowi Kłysiowi, Tomaszowi Bębikowi, Kępinie i Wosikowej o szkody w ogrodach miejskich. 4) Zeznania Marcina Sandy, Tomasza Danka i Szymona Sadyrza w sprawie leśnej Stanisława Sochwaty z Tomaszem Bębikiem i Wojciechem Biegajem.",
        "transkrypcja": """...na Pasiece... dekret do wykonania.

H. Mathias Młynarczyk Contumax ex instantia H. Simonis Sado
Pozwany nie stawił się i skazany na areszt (apprehensio) z powodu sprawy z Józefem Robakiem.

Inter Instigatorem ex instantia Magnifici Domini Advocati et H. Albertum Kłyś [Kłyniecki?], Thomam Bębik, Kępina et Wosikowa [Wosik]
Skarży się instygator o szkodę w ogrodzie i na łące... Sąd nakazuje wynagrodzić szkodę.

Ex parte H. Stanislai Sochwata [Sochacki?]
H. Martinus Sanda [Sadowski?] z Tomaszem Danek chłopcem zeznali o bójce w lesie z Tomaszem Bębikiem i Biegajem...
H. Simon Sadyrz [Sadowski?] zeznał jak Tomasz Bębik i Biegaj szli w las...""",
        "uwagi": "Wystąpienie instygatora sądowego z ramienia wójta w sprawach porządkowych miasta.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 135,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 64v (pag. 65v)",
        "data_rok": "1690",
        "data_szczegolowa": "10 IV 1690",
        "kategoria": "Spory cywilne i leśne",
        "osoby_i_podmioty": "Wojciech Biegaj, Tomasz Bębik, Stanisław Sochwata [Sochacki?], Andrzej Danek, Walenty Rymarczyk, Stanisław Kasperek [Kasprowicz?], Wojciech Lisiecki [Lisiński?], Ewa Nowaczka",
        "kwoty_podatki": "1 talar",
        "opis_pozycji": "1) Zeznanie Wojciecha Biegaja na rzecz Tomasza Bębika w sprawie leśnej. 2) Wyrok zwalniający Tomasza Bębika od zarzutu Stanisława Sochwaty. 3) Dylacja w sprawie Tomasza Bębika z Andrzejem Dankiem. 4) Manifestacja Walentego Rymarczyka przeciw Stanisławowi Kasperkowi. 5) Sesja 10 IV 1690 r. (poniedziałek po Misericordiae): sprawa Wojciecha Lisieckiego przeciw Ewie Nowaczce o talar oraz nakaz zwrotu siekiery dla Stanisława Sochwaty.",
        "transkrypcja": """H. Albertus Biegaj adactus ex instantia H. Thomae Bębik
Zeznaje pod przysięgą w sprawie leśnej...

Inter H. Stanislaum Sochwata [Sochacki?] et Thomam Bębik
Ponieważ Tomasz Bębik przedstawił świadków, że drzewa nie rąbał, sąd go zwalnia.

Inter H. Thomam Bębik et Andream Danek
Dylacja do dwóch niedziel.

H. Valentinus Rymarczyk Manifestatio
Protestuje przeciw Stanisławowi Kasperkowi [Kasprowicz?] o dług.

Actum Crasnicij coram Judicio Advocatali et Scabinali Feria Secunda post Dominicam Misericordiae [10 IV] Anno 1690.
Inter H. Albertum Lisiecki [Lisiński?] et Evam Nowaczka
W sprawie o zatrzymany talerz/talar... odłożone do świadectwa.

Inter H. Thomam Bębik Actorem et H. Stanislaum Sochwata
Sąd nakazuje pozwanemu zwrócić siekierę i pokryć koszty.""",
        "uwagi": "Zakończenie sporu leśnego Bębika z Sochwatą.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 136,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 65r (pag. 66)",
        "data_rok": "1690",
        "data_szczegolowa": "10 IV 1690",
        "kategoria": "Transakcje majątkowe i kontumacje",
        "osoby_i_podmioty": "Jacek Okalicz, Stanisław Nawrocki (dawny rajca), Stefan Kwasowicz [Kwasiewicz?], Agnieszka Kwasowiczowa, Mikołaj Żyto, Maciej Pilatowicz",
        "kwoty_podatki": "250 zł (150 zł gotówką, 50 zł + 50 zł)",
        "opis_pozycji": "1) Kontumacja Jacka Okalicza. 2) Uroczysta sprzedaż dwóch niw (Kwietkowskiej i Sołtysiej) na Przedmieściu Podlesiu przez dawnego rajcę Stanisława Nawrockiego na rzecz Stefana i Agnieszki Kwasowiczów małżonków za sumę 250 zł polskich.",
        "transkrypcja": """H. Hiacynthus Okalicz ex instantia H. Adami... Contumax
Pozwany skazany zaocznie.

Famatus Stanislaus Nawrocki Famoso Stephano Kwasowicz [Kwasiewicz?] Conjugali vendit pro Summa fl. 250.
Przed Urzędem i Aktami niniejszymi... oblicznie stanąwszy sławetny Stanisław Nawrocki mieszczanin i rajca stary kraśnicki... dwie niwy swoje własne, jedną Kwietkowską a drugą Sołtysią leżące na Przedmieściu Podlesiu między miedzami Mikołaja Żyta a Macieja Pilatowicza... sprzedał i zrezygnował sławetnym Stefanowi Kwasowiczowi i Agnieszce małżonkom za sumę złotych polskich dwieście pięćdziesiąt (fl. 250), z czego odbiera przy akcie fl. 150 gotowych, a po fl. 50 na dalszych ratach.""",
        "uwagi": "Wysoka transakcja ziemska byłego rajcy Stanisława Nawrockiego (250 zł).",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 137,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 65v (pag. 66v)",
        "data_rok": "1690",
        "data_szczegolowa": "14 IV – 24 IV 1690",
        "kategoria": "Obdukcje i protestacje",
        "osoby_i_podmioty": "Moszko (Żyd cyrulik), Stanisław Solecki (ławnik), Stanisław Szyrkiewicz (ławnik), Wydor (Żyd), Marcin Piekarski [Piekarczyk?], Iwan Węgier [Węgrzyn?]",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Sesja 14 IV 1690 r. (piątek po Misericordiae): obdukcja ran niewiernego Moszka Żyda cyrulika (Chirurgus) przeprowadzona przez ławników Stanisława Soleckiego i Stanisława Szyrkiewicza; rany zadał syn starego Wydora. 2) Sesja 24 IV 1690 r. (poniedziałek po Cantate): protestacja Marcina Piekarskiego przeciw Iwanowi Węgrowi z Królestwa Węgierskiego o pobicie gospodarza w jego własnym domu.",
        "transkrypcja": """Actum Crasnicij coram Officio Advocatali et Scabinali Feria Sexta post Dominicam Misericordiae [14 IV] Anno 1690.
Obductio Vulneris Infidelis Moszko Judaei Chirurgi
Niewierny Moszko Żyd cyrulik żądał aby rany jego widziane i zapisane były; deputowani byli ławnicy przysięgli Stanisław Solecki i Stanisław Szyrkiewicz; na prawej ręce na mięśniu dłoni rana cięta krwawa, pod prawym uchem rana krwawa i na głowie stłuczenie, zadane przez syna starego Wydora.

Actum Crasnicij in Judicio Advocatali et Scabinali Feria Secunda post Dominicam Cantate [24 IV] Anno 1690.
Protestatio H. Martini Piekarski [Piekarczyk?]
Uczciwy Marcin Piekarski mieszczanin kraśnicki protestował się przeciwko Iwanowi Węgrowi [Węgrzyn?] z Królestwa Węgierskiego, iż przyjęty w gościnę w domu protestanta napadł na niego, pobił i pokaleczył.""",
        "uwagi": "Ciekawostka historyczna: Żyd cyrulik (Moszko Chirurgus) oraz kupiec/gość z Węgier (Iwan Węgier).",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 138,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 66r (pag. 67)",
        "data_rok": "1690",
        "data_szczegolowa": "24 IV 1690",
        "kategoria": "Protestacje i spory cywilne",
        "osoby_i_podmioty": "Sebastian Chudzicki, Elżbieta Chudzicka, Błażej Rachowicz [Rahowicz?], Pabianowa [Babianowa?], Kazimierz Chmarowicz, Adam Pętek [Bębik?], Maciej Piekarz, Szymon Madejczyk",
        "kwoty_podatki": "4 zł",
        "opis_pozycji": "1) Protestacja i proces Sebastiana Chudzickiego przeciw Błażejowi Rachowiczowi o najście na dom Pabianowej, gdzie mieszkał z żoną Elżbietą, wybicie drzwi i groźby. 2) Sprawa Kazimierza Chmarowicza przeciw Adamowi Pętkowi [Bębikowi?] o przetrzymywanie chłopca służebnego. 3) Sprawa Macieja Piekarza przeciw Szymonowi Madejczykowi o 4 zł długu za zboże.",
        "transkrypcja": """H. Sobestianus Chudzicki contra H. Blaseum Rachowicz [Rahowicz?] Protestatio
Do Urzędu oblicznie przyszedłszy Sebastian Chudzicki protestował się przeciwko Błażejowi Rachowiczowi o to, iż napadł na dom Pabianowej [Babianowa?], gdzie protestant mieszka z żoną Elżbietą, wybił drzwi i groził zabójstwem.

Inter H. Sobestianum Chudzicki et H. Blaseum Rachowicz Citt.
Dylacja na świadków do terminu bliskiego.

Inter H. Casimirum Chmarowicz et H. Adamum Pętek [Bębik?] Citt.
W sprawie o wydanie chłopca służebnego... odłożone do terminu bliskiego.

Inter H. Mathiam Piekarz et H. Simonem Madejczyk
W sprawie o dług fl. 4 za dwie miary zboża... Sąd nakazuje pozwanemu oddać lub przysiąc.""",
        "uwagi": "Wszystkie sprawy z sesji 24 IV 1690 r.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 139,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 66v (pag. 67v)",
        "data_rok": "1690",
        "data_szczegolowa": "28 IV 1690 (Feria Sexta post Jubilate)",
        "kategoria": "Transakcje majątkowe i spory",
        "osoby_i_podmioty": "Jan Chudzik [Chudzicki?], Kazimierz Łoziński [Łojkowski?], Katarzyna Łozińska, Sobkowski, Śliwiński, Kazimierz Chmarowicz, Adam Pętek [Bębik?]",
        "kwoty_podatki": "30 zł",
        "opis_pozycji": "1) Sesja 28 IV 1690 r. (piątek po Jubilate): sprzedaż ogrodu na Przedmieściu Kraśnickim przez Jana Chudzika na rzecz Kazimierza i Katarzyny Łozińskich małżonków za sumę 30 zł. 2) Dalszy ciąg procesu Kazimierza Chmarowicza przeciw Adamowi Pętkowi [Bębikowi?] o chłopca służebnego.",
        "transkrypcja": """Actum Crasnicij coram Judicio Advocatali et Scabinali Civitatis Crasniciensis Feria Sexta post Dominicam Jubilate [28 IV] Anno 1690.
H. Casimiro Łoziński [Łojkowski?] Honestus Joannes Chudzik [Chudzicki?] Hortum vendit resignat.
Przed Urzędem oblicznie stanąwszy uczciwy Jan Chudzik przedmieszczanin kraśnicki ogród swój na Przedmieściu między miedzami Sobkowskiego a Śliwińskiego sprzedał i zrezygnował uczciwym Kazimierzowi Łozińskiemu i Katarzynie małżonkom za sumę złotych trzydzieści (fl. 30).

Inter H. Casimirum Chmarowicz... et H. Adamum Pętek [Bębik?] et Consortem eius
W sprawie o chłopca służebnego, który z tatarczką i flaszami przyszedł i tam pili gorzałkę...""",
        "uwagi": "Kontynuacja wyroku w sprawie chłopca na skanie #140.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 140,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 67r (pag. 68)",
        "data_rok": "1690",
        "data_szczegolowa": "28 IV – 4 V 1690",
        "kategoria": "Transakcje majątkowe i dekrety",
        "osoby_i_podmioty": "Kazimierz Chmarowicz, Adam Pętek [Bębik?], Stanisław Pożek [Poszek?], Grzegorz Gucki (rajca), Zofia Gucka, Walenty Florian Janaszkiewicz (wójt), Marcin Mąka (zm.), Paweł Lubański",
        "kwoty_podatki": "90 zł",
        "opis_pozycji": "1) Zakończenie dekretu w sprawie Chmarowicza przeciw Pętkowi o wydanie chłopca. 2) Sesja 4 V 1690 r. (czwartek po Jubilate): kontrakt sprzedaży domu i roli zwanej Bojarski na Przedmieściu Podlesiu przez Stanisława Pożka na rzecz rajcy Grzegorza Guckiego i jego żony Zofii za 90 zł.",
        "transkrypcja": """...nie miał prawa przetrzymywać... dekret do akt przyjęty i zapisany.

Actum Crasnicij coram Judicio Advocatali et Scabinali Jurato Crasniciensi Feria Quinta post Dominicam Cantate [27 IV / 4 V] 1690.
Inter H. Stanislaum Pożek [Poszek?] et Fam. Gregorium Gucki Consulem Crasnic.
W domu sławetnego Walentego Janaszkiewicza wójta i przed ławnikami stanął uczciwy Stanisław Pożek obywatel kraśnicki i zawarł kontrakt sprzedaży z rajcą Grzegorzem Guckim i małżonką jego Zofią, sprzedając łan zwany Bojarski na Przedmieściu Podlesiu między miedzami Marcina Mąki a Pawła Lubańskiego za sumę złotych dziewięćdziesiąt (fl. 90)...""",
        "uwagi": "Kontynuacja kontraktu na skanie #141.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 141,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 67v (pag. 68v)",
        "data_rok": "1690",
        "data_szczegolowa": "28 IV 1690 (Feria Sexta post Cantate)",
        "kategoria": "Transakcje majątkowe",
        "osoby_i_podmioty": "Stanisław Pożek, Grzegorz Gucki (rajca), Jan Grymużek, Jan Grymuza (zm. ławnik), Stanisław Grymuza (rajca), Jan Mrokomier [Machowicz?], Maryna Mrokomierowa, Stanisław Grymużek, Foryciński",
        "kwoty_podatki": "20 zł",
        "opis_pozycji": "1) Dokończenie kontraktu Pożka z Guckim. 2) Sesja 28 IV 1690 r. (piątek po Cantate): sprzedaż części gruntu i ogrodu z chałupą koło Fortki Lubelskiej przez Jana Grymużka (syna śp. ławnika Jana Grymuzy, w asystencji stryja rajcy Stanisława Grymuzy) na rzecz Jana Mrokomiera [Machowicza?] i Maryny małżonków za 20 zł.",
        "transkrypcja": """...odebrania pomienionego kupna... kontrakt jest zapisany i do akt przyjęty.

Actum Crasnicij coram Judicio Advocatali et Scabinali Jurato Feria Sexta post Dominicam Cantate [28 IV] 1690.
H. Joannes Grymuza [Grymużek] cum Assistentia Famati Stanislai Grymuza Consulis Crasnic. Honesto Joanni Mrokomier [Machowicz?] et Marinae Conjugibus Fundum resignat.
Przed Urzędem stanąwszy uczciwy Jan Grymużek niegdyś sławetnego Jana Grymuzy ławnika przysięgłego kraśnickiego syn... z asystencją stryja sławetnego Stanisława Grymuzy rajcy kraśnickiego sprzedał część swoją po ojcu między miedzami Forycińskiego a Mrokomierowej od Fortki Lubelskiej za złotych dwadzieścia (fl. 20) Janowi Mrokomierowi [Machowiczowi?] i Marynie małżonkom, z zachowaniem praw macochy i brata Stanisława.""",
        "uwagi": "Wpis dotyczy rodziny rajcowsko-ławniczej Grymuzów i topografii Fortki Lubelskiej.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 142,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 68r (pag. 69)",
        "data_rok": "1690",
        "data_szczegolowa": "28 IV 1690",
        "kategoria": "Długi i wyderkafy",
        "osoby_i_podmioty": "Jan Grymużek, Jan Grymuza (zm. ławnik), Grzegorz Gucki (rajca), Stanisław Grymuza (rajca), Stanisław Grymużek (brat)",
        "kwoty_podatki": "260 zł",
        "opis_pozycji": "1) Dokończenie wpisu ze skanu #141. 2) Uznanie długu na sumę 260 zł przez Jana Grymużka (syna śp. Jana Grymuzy) na rzecz rajcy Grzegorza Guckiego z tytułu spłaty wyderkafu Szpitalowi Kraśnickiemu, zabezpieczonego na niwie zwanej Krucza.",
        "transkrypcja": """...żadne zadumy z tego swego ogroda...

H. Joannes Grymużek recognovit Debitum Famato Gregorio Gucki
Przed Urzędem stanąwszy uczciwy Jan Grymużek niegdyś sławetnego Jana Grymuzy mieszczanina i ławnika przysięgłego kraśnickiego syn zeznał dług prawdziwy pozostały po ojcu swym i z testamentu na zapłacenie wyderkafu Szpitalowi Kraśnickiemu sławetnemu Grzegorzowi Guckiemu rajcy kraśnickiemu w sumie złotych dwóchset sześćdziesiąt (fl. 260) w obecności brata stryjecznego Stanisława Grymuzy i brata rodzonego Stanisława, zabezpieczając tę sumę na niwie swojej na Kruce.""",
        "uwagi": "Ważne rozliczenie spadkowe rodziny Grymuzów ze Szpitalem Kraśnickim (dalszy ciąg na #143).",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 143,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 68v (pag. 69v)",
        "data_rok": "1690",
        "data_szczegolowa": "28 IV 1690",
        "kategoria": "Kwitacje i działy spadkowe",
        "osoby_i_podmioty": "Jan Grymużek, Grzegorz Gucki, Anna Piotrowczykowa, Wawrzyniec Piotrowczyk (zm.), Michał Piotrowczyk (szwagier), Szymon Krzyżewski [Kaczor?], Krzysztof Sado, Marcin Rymarczyk [Szymanowczyk?], Wojciech Augustyn, Sebastian Piotrowczyk (zm.), Maryna Ziemkowa",
        "kwoty_podatki": "110 zł, 60 zł",
        "opis_pozycji": "1) Dokończenie obligacji Jana Grymużka dla Grzegorza Guckiego. 2) Kwitacja Anny (wdowy 1. voto po Wawrzyńcu Piotrowczyku, obecnie żony Szymona Krzyżewskiego) dla szwagra Michała Piotrowczyka z podziału spadku po śp. Sebastianie Piotrowczyku i spłaty 60 zł (w obecności opiekunów Krzysztofa Sado, Marcina Rymarczyka i Wojciecha Augustyna).",
        "transkrypcja": """...pomienioną sumę... obligacja i zeznanie do akt przyjęte i zapisane.

H. Anna olim H. Laurentii Piotrowczyk Consors derelicta primi voti H. Michaelem Piotrowczyk suo et Filii et Filiae nomine Quietat.
Przed Urzędem stanęła uczciwa Anna, pierwszego małżeństwa po nieboszczyku Wawrzyńcu Piotrowczyku, a teraz żona Szymona Krzyżewskiego [Kaczor?], w przytomności opiekunów Krzysztofa Sado i Marcina Rymarczyka [Szymanowczyk?] oraz Wojciecha Augustyna: kwituje szwagra swego Michała Piotrowczyka z podziału spadku po śp. Sobestianie Piotrowczyku ojcu pomienionych braci i z sumy fl. 60 za część roli oraz spłatę Maryny Ziemkowej...""",
        "uwagi": "Szczegółowy dział spadkowy rodziny Piotrowczyków (ciąg dalszy na #144).",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 144,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 69r (pag. 70)",
        "data_rok": "1690",
        "data_szczegolowa": "28 IV 1690",
        "kategoria": "Transakcje majątkowe i kwitacje",
        "osoby_i_podmioty": "Anna Piotrowczykowa, Michał Piotrowczyk, Wawrzyniec Piotrowczyk (zm.), Wojciech Augustyn, Szymon Starobratcik [Starobrat], Anna Starobratowa, Grzegorz Gucki (rajca), Kasper Śmietka (zm.), Walenty Słomnicki (zm.)",
        "kwoty_podatki": "60 zł, 24 zł",
        "opis_pozycji": "1) Dokończenie kwitacji Anny Piotrowczykowej dla Michała Piotrowczyka. 2) Sprzedaż łąki na Łokicinie przez Szymona Starobratcika i jego żonę Annę na rzecz rajcy Grzegorza Guckiego za 24 zł.",
        "transkrypcja": """...pomieniony Michał Piotrowczyk... na zaspokojenie części... do akt niniejszych przyjęte i zapisane.

H. Simon Starobratcik [Starobrat] cum Consorte Famato Gregorio Gucki Pratum alias Łątkę Vendit.
Przed Urzędem i Aktami niniejszymi stanąwszy uczciwi Szymon Starobratcik z Anną małżonką swoją sprzedali łąkę swoją na Łokicinie między miedzami śp. Kaspra Śmietki a śp. Walentego Słomnickiego sławetnemu Grzegorzowi Guckiemu rajcy kraśnickiemu za sumę złotych polskich dwadzieścia cztery (fl. 24)...""",
        "uwagi": "Kolejna inwestycja gruntowa rajcy Grzegorza Guckiego.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 145,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 69v (pag. 70v)",
        "data_rok": "1690",
        "data_szczegolowa": "28 IV 1690",
        "kategoria": "Transakcje majątkowe (wpis niedokończony)",
        "osoby_i_podmioty": "Szymon Starobratcik, Grzegorz Gucki, Stanisław Grymuza (burmistrz), Krzysztof Sado, Jan Kulka [Kaletka?] (zm.), Wawrzyniec Piotrowczyk",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Dokończenie sprzedaży łąki przez Szymona Starobratcika. 2) Niedokończony (przerwany po 4 wierszach) wpis opiekuńczy Stanisława Grymuzy burmistrza i Krzysztofa Sado, opiekunów małoletnich po śp. Janie Kulce, rezygnujących czwartą część roli na rzecz Wawrzyńca Piotrowczyka.",
        "transkrypcja": """...nie zostawiając... do akt przyjęte.

Tutores Pupillorum Joannis et Kulka [Kaletka?] Antecoppidani Crasnicenses H. Laurentio Piotrowczyk eorumque successoribus Quartam partem Agri resignant.
Przed Urzędem oblicznie stanąwszy sławetny Stanisław Grymuza burmistrz kraśnicki i uczciwy Krzysztof Sado z Przedmieścia, opiekunowie prawni sierot po niegdyś uczciwym Janie Kulce przedmieszczaninie kraśnickim... [wpis przerwany w pół zdania, reszta karty pusta].""",
        "uwagi": "Wpis przerwany w połowie zdania (karta częściowo pusta).",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 146,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 70r (pag. 71)",
        "data_rok": "1690",
        "data_szczegolowa": "11 V 1690 (Feria Quarta post Exaudi)",
        "kategoria": "Obdukcje i spory",
        "osoby_i_podmioty": "Maciej Kępka [Kępa], Stanisław Rymarczyk z Budzynia, Kazimierz Maślanczyk, Maryna Orowiczówna [Orłowiczówna?], Grzegorz Orłowicz (zm. rajca), Józef Gromski [Gronowski?], Gałczyński, Stanisław Solecki (ławnik), Tomasz Łukomski (ławnik)",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Sesja 11 V 1690 r. (środa po Exaudi): sprawa Macieja Kępki przeciw Stanisławowi Rymarczykowi z Budzynia o żelazo. 2) Obdukcja ran Kazimierza Maślanczyka zgłoszona przez Marynę Orowiczównę (wdowę po rajcy Grzegorzu Orłowiczu), pobitego szablą przez Józefa Gromskiego sługę pana Gałczyńskiego; obdukcję spisali ławnicy Stanisław Solecki i Tomasz Łukomski.",
        "transkrypcja": """Actum Crasnicij coram Iudicio Advocatali et Scabinali Feria Quarta post Dominicam Exaudi [11 V] Anno 1690.
Inter H. Mathiam Kępka [Kępa] et H. Stanislaum Rymarczyk de Budzyń
W sprawie o robotę żelaza... Sąd nakazuje stronom pokój i zadośćuczynienie.

Obductio H. Casimiri Maślanczyk
Do Urzędu niniejszego oblicznie przyszedłszy sławetna Maryna Orowiczówna [Orłowiczówna?] niegdyś sławetnego Grzegorza Orłowicza rajcy kraśnickiego pozostała małżonka: opowiedziała o pobiciu Kazimierza Maślanczyka przez szlachetnego Józefa Gromskiego [Gronowski?] służebnika pana Gałczyńskiego; obdukcję spisali ławnicy przysięgli Stanisław Solecki i Tomasz Łukomski: na głowie po lewej stronie rana cięta i na lewej łopatce guz krwawy.""",
        "uwagi": "Wzmianka o szlacheckim słudze Józefie Gromskim w sprawie pobicia w mieście.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 147,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 70v (pag. 71v)",
        "data_rok": "1690",
        "data_szczegolowa": "13 V 1690 (Feria Sexta post Exaudi)",
        "kategoria": "Wyderkafy i spory",
        "osoby_i_podmioty": "Jakub Jagieła [Jagiełek], Grzegorz Jagieła, Kazimierz Kłosowicz, Paweł Słomkowski (rajca), ks. Jan Rudnicki (promotor Bractwa Różańca Św.), Karol Mrożowski [Mróz?], Monika Orłowiczowa, Adam Prós [Poś?], Kazimierz Maślanczyk",
        "kwoty_podatki": "35 zł",
        "opis_pozycji": "Sesja 13 V 1690 r. (piątek po Exaudi): 1) Sprawa Jakuba Jagieły (ojca Grzegorza) przeciw Kazimierzowi Kłosowiczowi i rajcy Pawłowi Słomkowskiemu o dawny zastaw. 2) Proces ks. Jana Rudnickiego promotora Bractwa Różańca Świętego i prokuratora Konwentu Kraśnickiego przeciw Karolowi Mrożowskiemu o 35 zł zaległego czynszu wyderkafowego. 3) Początek sprawy Moniki Orłowiczowej przeciw Adamowi Prósowi o pobicie chłopca Kazimierza Maślanczyka.",
        "transkrypcja": """Actum Crasnicij coram Iudicio Advocatali et Scabinali Feria Sexta post Dominicam Exaudi [13 V] Anno 1690.
Inter H. Jacobum Jagieła [Jagiełek] Patrem Gregorii et Casimirum Kłosowicz ac Fam. Paulum Słomkowski
Skarga o dawny zastaw roli... dylacja do złożenia dokumentów.

Inter Adm. Rndum Joannem Rudnicki Promotorem S. Rosarii Procuratorem Conventus Crasniciensis et Carolum Mrożowski [Mróz?] Citt.
W sprawie o zaległy wyderkaf złotych trzydzieści pięć (fl. 35)... Sąd nakazuje pozwanemu oddać fl. 35 w terminie zawitym pod egzekucją.

Inter Fam. Monicam Orłowiczowa Actricem et H. Adamum Prós [Poś?]
Skarży się aktorka na pozwanego o pobicie chłopca służebnego Kazimierza Maślanczyka...""",
        "uwagi": "Ważny proces wyderkafowy Konwentu Kraśnickiego (35 zł).",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 148,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 71r (pag. 72)",
        "data_rok": "1690",
        "data_szczegolowa": "13 V 1690",
        "kategoria": "Dekrety, relacje i zapisy",
        "osoby_i_podmioty": "Monika Orłowiczowa, Adam Prós, Szymon Bębik, Paweł Sobieszczański, Stanisław Nawrocki, Katarzyna Wygnanowska, Tomasz Wygnanowski (zm.), Wawrzyniec Skrzypiec [Skrzypcowa?], Wawrzyniec Maćkowczyk",
        "kwoty_podatki": "8 zł",
        "opis_pozycji": "1) Dokończenie dekretu w sprawie Moniki Orłowiczowej przeciw Adamowi Prósowi (nakaz zadośćuczynienia). 2) Relacja pracowitego Pawła Sobieszczańskiego na rzecz Stanisława Nawrockiego o wozie/wasągu i 8 zł. 3) Submissio (zeznanie długu) Katarzyny Wygnanowskiej wdowy po Tomaszu Wygnanowskim na rzecz Wawrzyńca Skrzypca [Maćkowczyka?].",
        "transkrypcja": """...zadośćuczynić i nakłady pokryć... Szymon Bębik... dekret do akt przyjęty.

Relatio pro parte Stanislai Nawrocki
Pracowity Paweł Sobieszczański składa relację o kupnie wasąga u Stanisława Nawrockiego przed czternastu laty i sporze o fl. 8...

Submissio Honestae Katarzyny [Laurentiae Skrzypcowa?] Wygnanowska
Uczciwa Katarzyna wdowa po śp. Tomaszu Wygnanowskim mieszczaninie kraśnickim zeznała dług z zapisu męża swego dla Wawrzyńca Maćkowczyka, zabezpieczając go na swoim domu i ogrodzie.""",
        "uwagi": "W nagłówku submisji zapisano imię 'Laurentiae', a w treści 'Katarzyna wdowa po Tomaszu Wygnanowskim'.",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 149,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 71v (pag. 72v)",
        "data_rok": "1690",
        "data_szczegolowa": "24 V 1690 (Feria Quarta post Trinitatis)",
        "kategoria": "Działy spadkowe i procesy",
        "osoby_i_podmioty": "Maciej Kępka, Marianna Łukaszczykowa, Paweł Łukaszczyk, Anna Bębikówna, Adam Bębik, Jadwiga Kępianka (zm.)",
        "kwoty_podatki": "—",
        "opis_pozycji": "Sesja 24 V 1690 r. (środa po Trójcy Świętej): proces spadkowy Macieja Kępki przeciw szwagrowi Adamowi Bębikowi oraz jego córkom z pierwszego małżeństwa ze zmarłą Jadwigą Kępianką (Mariannie żonie Pawła Łukaszczyka i pannie Annie) o zwrot gruntu na Podlesiu po zmarłej matce.",
        "transkrypcja": """Actum Crasnicij coram Iudicio Advocatali et Scabinali in Praesentia Officii Consularis Crasnicensis Feria Quarta post Festum Sanctissimae et Individuae Trinitatis [24 V] Anno 1690.
Inter H. Mathiam Kępka et H. Mariannam H. Pauli Łukaszczyk Consortem et Annam innuptam Filias H. Adami Bębik cum olim H. Hedvigi Kępianka sorore eiusdem Mathiae Kępka procreatas et nominatim Adamum Bębik Citatam partem.
W sprawie o ustąpienie gruntu na Podlesiu po zmarłej matce Jadwidze Kępianki... Sąd zważywszy, iż pozwany Adam Bębik ożeniwszy się powtórnie przez lat dwadzieścia na tym gruncie siedział, nakazuje mu ustąpić lub spłacić...""",
        "uwagi": "Ważny proces spadkowy o grunt na Podlesiu (wyrok na skanie #150).",
        "link_swa": swa_url
    },
    {
        "nr_skanu": 150,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 72r (pag. 73)",
        "data_rok": "1690",
        "data_szczegolowa": "24 V 1690",
        "kategoria": "Dekrety spadkowe i spory",
        "osoby_i_podmioty": "Maciej Kępka, Adam Bębik, Sebastian Łopatka, Marianna Siwcowa [Szlękowa?], Maciej Siwiec [Szlęk?], Tomasz Czochyra [Cioch?], Tomasz Bębik, Andrzej Danek",
        "kwoty_podatki": "30 zł, 7 zł 25 gr",
        "opis_pozycji": "1) Zakończenie wyroku w sprawie Macieja Kępki przeciw Adamowi Bębikowi (spłata 30 zł na św. Jana Chrzciciela). 2) Sprawa Sebastiana Łopatki przeciw siostrze Mariannie (żonie Macieja Siwca) o spłatę 30 zł i dług kościelny 7 zł 25 gr. 3) Sprawa Tomasza Czochyry przeciw zięciowi Maciejowi Siwcowi o moderację. 4) Dylacja w sprawie Tomasza Bębika przeciw Andrzejowi Dankowi.",
        "transkrypcja": """...spłacić fl. 30 na św. Jana Chrzciciela z zachowaniem zasiewów na ogrodzie... dekret do akt przyjęty i zapisany.

Inter H. Sobestianum Łopatka et H. Mariannam H. Mathiae Siwiec [Szlęk?] Consortem
W sprawie między aktorem Sebastianem Łopatką a Marianną siostrą jego o spłatę fl. 30 z części roli oraz dług kościelny fl. 7 gr 25... Sąd nakazuje bratu spłacić siostrę.

Inter H. Thomam Czochyra [Cioch?] Filium et H. Mathiam Siwiec Generum Citt.
W sprawie o moderację... odłożone do piątku po Oktawie Bożego Ciała.

Inter H. Thomam Bębik Actorem et Andream Danek Cit.
Dylacja do dowodów i okazania dokumentów.""",
        "uwagi": "Zakończenie serii majowych procesów spadkowych z 1690 r.",
        "link_swa": swa_url
    }
]

data.extend(part6_records)

with open('main_data_j25_part6.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f"Zapisano main_data_j25_part6.json: {len(data)} skanów.")
