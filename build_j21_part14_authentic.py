# -*- coding: utf-8 -*-
import json

with open("main_data_j21_part13.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

assert len(main_data) == 325, f"Oczekiwano 325 skanow, jest {len(main_data)}"

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6989934"
SYGN = "35/40/0/1/21"

raw_scans = [
    (326, "fol. 164r (164)", "1682",
     "Zeznanie z instancji Wojciecha Grymusa (Tomasz Jajczyk o płocie Kurela i Kołakowskiego); kontumacja Tomasza Starobrata; protestacja i obdukcja ran Stefana Nosidły ze wsi Błonie przeciwko bratu Janowi Nosidle",
     "Wojciech Grymus, Tomasz Jajczyk, Kurel, Kołakowski, Tomasz Starobrat, Szymon Kosiński [?], Stefan Nosidło (wieś Błonie), Jan Nosidło, Paweł Norkowski (ławnik), Sobestian Balcerowski (ławnik)",
     "-",
     "Trzy wpisy na fol. 164r: 1) Testimonium ex parte Alberti Grymus — zeznanie Tomasza Jajczyka o stawianiu płotu między Kurelem a Kołakowskim; 2) Contumax Thomas Starobrat z instancji Szymona Kosińskiego [?]; 3) Protestatur Laboriosus Stephanus Nosidło de Villa Błonie przeciw rodzonemu bratu Janowi Nosidle o pobicie i obdukcja ciężkich ran przez delegowanych ławników Pawła Norkowskiego i Sobestiana Balcerowskiego.",
     """[fol. 164r]
Testimonium ex parte Alberti Grymus.
Uczciwy Thomasz Jajczyk Mieszczanin Kraśn[icki] zeznał pod sumieniem swoim, iż kiedy płot stawiano między Kurelem a Kołakowskim, słyszał jak Grymus powiedział, że ten płot na gruncie jego stoi i żeby go nie ruszano aż do rozsądku. De est conotat[um].

Contumax Thomas Starobrat ex Instantia Simonis Kosiński [?].
Ponieważ pozwany na termin prawny nie stanął, sąd uznaje go za niestawiennego (contumax) i nakazuje dalsze postępowanie według prawa.

Protestatur Laboriosus Stephanus Nosidło de Villa Błonie Contra Ioannem Nosidło fratrem suum germanum.
Przed Urzędem i Aktami niniejszymi stanąwszy pracowity Stefan Nosidło ze wsi Błonie żałobliwie protestował się przeciwko Janowi Nosidle bratu swemu rodzonemu, iż ten bez żadnej przyczyny napadł go, pobił i ciężkie rany zadał, prosząc o delegowanie ławników na obdukcyą.
Obductio Vulnerum Stephani Nosidło.
Z ramienia P. Wójta delegowani ławnicy Paweł Norkowski y Sobestian Balcerowski widzieli na ciele Stefana Nosidły rany krwawe na głowie, rękach i plecach, sine spuchnięcia od razów zadanych przez brata Jana Nosidłę."""),

    (327, "fol. 164v (164v)", "1682",
     "Sesja przed św. Marią Magdaleną 1682 r.: dalsze zeznania świadków (Wawrzyniec Bachowski, Andrzej Chmarowic, Albert Lis) o koniach zabranych przez Jakuba Wardęgę po Stanisławie Kawrockim",
     "Wawrzyniec Bachowski, Andrzej Chmarowic, Albert Lis, Stanisław Kawrocki, Jakub Wardęga",
     "-",
     "Sesja w poniedziałek przed św. Marią Magdaleną 1682 r.: trzy zeznania świadków (Wawrzyniec Bachowski, 2. świadek Andrzej Chmarowic, 3. świadek Albert Lis) w sprawie sporu Stanisława Kawrockiego z Jakubem Wardęgą o zabrane konie (dok. zeznania Lisa na fol. 165r).",
     """[fol. 164v]
Actum Feria Secunda ante Festum S. Mariae Magdalenae A.D. 1682.
Testimonium ex parte Stanislai Kawrocki Contra Iacobum Wardęga.
1mus Testis: Wawrzyniec Bachowski Mieszczanin Kraśnicki pod sumieniem zeznał, iż widział kiedy Jakub Wardęga konie po Stanisławie Kawrockim wziął ze stajni y prowadził na swoje podwórze, mówiąc że mu się należą za długi.

2dus Testis: Andrzej Chmarowic zeznał zgodnie z pierwszym świadkiem, że konie te były własne Kawrockiego, a Wardęga je zajął bez sądu i urzędu, choć ludzie odradzali.

3tius Testis: Albertus Lis zeznał, iż będąc przy tem widział jak Wardęga brał konie i odprowadzał, a na prośby żony Kawrockiego nie chciał ich zostawić, twierdząc że ma prawo do nich..."""),

    (328, "fol. 165r (165)", "1682",
     "Dokończenie zeznania Alberta Lisa; relacja M. Pielaszkiewicza i St. Krupki o szacunku koni (70 złp [?]); sprawa St. Kawrocki vs J. Wardęga (odesłanie do sądu zamkowego); Wardęga vs Sobestian Zogay [?]",
     "Albert Lis, Maciej Pielaszkiewicz, Stanisław Krupka, Stanisław Kawrocki, Jakub Wardęga, Sobestian Zogay [Rogay?]",
     "70 złp [?]",
     "Cztery wpisy na fol. 165r: 1) dokończenie zeznania Alberta Lisa; 2) relacja Macieja Pielaszkiewicza i Stanisława Krupki o oszacowaniu dwóch koni na 70 złp [?]; 3) dekret w sprawie Stanisława Kawrockiego przeciw Jakubowi Wardędze — odesłanie do sądu zamkowego / podstarościego; 4) sprawa Wardęgi przeciw Sobestianowi Zogayowi [Rogayowi?] o stodołę i kłody.",
     """[fol. 165r]
[...] mówiąc że sobie sam sprawiedliwość uczyni. De est conotat[um].

Relatio Laboriosorum Mathiae Pielaszkiewicz et Stanislai Krupka.
Z rozkazania Sądu niniejszego przysięgli taksatorowie Maciej Pielaszkiewicz y Stanisław Krupka zeznali pod sumieniem, iż oba konie sporne między Kawrockim a Wardęgą oszacowali na złotych siedemdziesiąt (70 złp [?]).

Inter Stanislaum Kawrocki Actorem et Iacobum Wardęga Citatum.
Ponieważ sprawa o zabranie koni dotyczy dóbr y juryzdykcyi zamkowej, Sąd niniejszy odsyła strony do sądu zamkowego i P. Podstarościego, gdzie o ten występek rozsądzeni być mają.

Inter Wardęga Actorem et Sobestianum Zogay [Rogay?] Citatum.
W sprawie o stodołę i kłody drzewa z gruntu spornego zabrane, pozwany zaprzecza aby co bezprawnie wziął; Sąd nakazuje wizyą i stawienie świadków na przyszłą sesyą."""),

    (329, "fol. 165v (165v)", "1682",
     "Sesja w święto św. Jakuba Apostoła 1682 r.: zeznanie Grzegorza Szyszki [?] o bójce w stodole; Szymon Anton z żoną Zofią vs Wojciech Bartoszek o żniwo i zboże",
     "Grzegorz Szyszka [?], Szymon Anton, Zofia Antonowa, Wojciech Bartoszek",
     "-",
     "Sesja w piątek w święto św. Jakuba Apostoła 1682 r. (25 lipca): zeznanie Grzegorza Szyszki [?] o bójce i zajściu w stodole; poniżej sprawa pracowitych Szymona Antona i żony jego Zofii przeciwko Wojciechowi Bartoszkowi o żniwo i zagarnięcie zboża.",
     """[fol. 165v]
Actum Feria Sexta in Festo S. Iacobi Apostoli A.D. 1682.
Relatio Gregorii Szyszka [?].
Uczciwy Grzegorz Szyszka [?] zeznał pod sumieniem, iż będąc w stodole widział jak przyszło do zwady i bójki między stronami, a pierwszy zaczął pozwany, który uderzył powoda w głowę i poszarpał odzienie. De est conotat[um].

Inter Laboriosum Simonem Anton et Zophiam Consortem eius Actores et Albertum Bartoszek Citatum.
W sprawie o pożęcie i zabranie zboża z niwy przez powoda zasianej, pozwany twierdzi iż miał prawo do połowy plonu za najem. Sąd nakazuje przedstawić świadków ugody na przyszłym terminie."""),

    (330, "fol. 166r (166)", "1682",
     "Sesja po św. Annie 1682 r.: protestacja i obdukcja ran Jana Grudniowica przeciw Janowi Majowskiemu alias Lymbarowi i Wojciechowi Foxikowi; protestacja Andrzeja Macala przeciw Stanisławowi i Szymonowi Soleckim",
     "Jan Grudniowic, Jan Majowski alias Lymbar, Wojciech Foxik, Jan Chrzelewski (ławnik), Sobestian Balcerowski (ławnik), Andrzej Macal, Stanisław Solecki, Szymon Solecki",
     "-",
     "Sesja w poniedziałek po św. Annie 1682 r.: 1) protestacja i obdukcja ran Jana Grudniowica przeciw Janowi Majowskiemu alias Lymbarowi i Wojciechowi Foxikowi (ławnicy Jan Chrzelewski i Sobestian Balcerowski opisali rany); 2) protestacja Andrzeja Macala przeciwko braciom Stanisławowi i Szymonowi Soleckim o pobicie u Żyda i na ulicy.",
     """[fol. 166r]
Actum Feria Secunda post Festum S. Annae Matris B.M.V. prox[ima] Anno Dni 1682.
Protestatur Ioannes Grudniowic Contra Ioannem Majowski alias Lymbar et Albertum Foxik.
Przed Urzędem niniejszym stanąwszy Jan Grudniowic żałobliwie protestował się przeciwko Janowi Majowskiemu alias Lymbarowi y Wojciechowi Foxikowi, iż go w nocy napadli, kijami i kamieniami zbili, prosząc o obdukcyą ran.
Obductio Vulnerum Ioannis Grudniowic.
Delegowani ławnicy Jan Chrzelewski y Sobestian Balcerowski oglądali rany na głowie, ręce lewej i barkach krwawe i spuchnięte, które Jan Grudniowic odniósł.

Protestatur Hon[estus] Andreas Macal Contra Stanislaum et Simonem Soleccy.
Uczciwy Andrzej Macal protestował się przeciwko Stanisławowi i Szymonowi Soleckim o gwałtowne pobicie i znieważenie najpierw w domu u Żyda, a potem na ulicy publicznej, gdzie go gonili i bili bez żadnej przyczyny."""),

    (331, "fol. 166v (166v)", "1682",
     "Protestacja Mikołaja Macala przeciw Tomaszowi Kochanowskiemu; sesja w środę po św. Annie 1682 r.: zeznania z instancji Grudnia (Żyd Mosiek, Żyd Lemel/Lewek, Katarzyna Chmarowicowa [Komornikowa?])",
     "Mikołaj Macal, Tomasz Kochanowski, Grudzień (Bartłomiej Grudzień), Mosiek (Żyd), Lemel [Lewek?] (Żyd), Katarzyna Chmarowicowa [Komornikowa?], Cieszkowic [Cieślik?]",
     "-",
     "Wpisy na fol. 166v: 1) protestacja Mikołaja Macala przeciwko Tomaszowi Kochanowskiemu; 2) sesja w środę po św. Annie 1682 r.: Relatio perfidi Iudaei Mosiek ex Instantia Grudzień oraz zeznania 2. Żyda Lemla [Lewka?] i 3. Katarzyny Chmarowicowej [Komornikowej?] o bójce Grudnia z Cieszkowicem [Cieślikiem?].",
     """[fol. 166v]
Protestatur Nicolaus Macal Contra Thomam Kochanowski.
Stanąwszy Mikołaj Macal protestował się przeciwko Tomaszowi Kochanowskiemu o słowną zniewagę i pobicie na drodze publicznej, ofiarując się prawnie dowodzić.

Actum Feria Quarta post Festum S. Annae Matris B.M.V. 1682.
Relatio perfidi Iudaei Mosiek ex Instantia Grudzień.
1mus Testis: Niewierny Żyd Mosiek zeznał, iż będąc w izbie widział jak przyszło do zwady między Bartłomiejem Grudniem a Cieszkowicem [Cieślikiem?], w której pozwany rzucił się na Grudnia i zbił go kijem.

2dus Testis: Niewierny Żyd Lemel [Lewek?] potwierdził zeznanie Mośka, iż Cieszkowic wyzywał Grudnia i pierwszy uderzył go przy stole.

3tia Testis: Katarzyna Chmarowicowa [Komornikowa?] zeznała, że słyszała hałas u Żyda i widziała jak Grudzień wychodził zakrwawiony, a Cieszkowic gonił za nim z drągiem."""),

    (332, "fol. 167r (167)", "1682",
     "Dalsze zeznania z instancji Grudnia (Dorota Samborska [?], Stanisław Różyński); Bartłomiej Grudzień vs Anna Foxowa wdowa; kontumacja Marcina Sitarskiego z instancji Katarzyny Starsińskiej [?]",
     "Dorota Samborska [?], Stanisław Różyński, Bartłomiej Grudzień, Anna Foxowa (wdowa), Marcin Sitarski, Katarzyna Starsińska [?]",
     "-",
     "Wpisy na fol. 167r: 1) dokończenie zeznań z instancji Bartłomieja Grudnia (4. Dorota Samborska [?], 5. Stanisław Różyński); 2) sprawa Bartłomieja Grudnia przeciwko Annie Foxowej wdowie (dylacja); 3) kontumacja Marcina Sitarskiego z instancji Katarzyny Starsińskiej [?] w sprawie o sukcesję i dom (ciąg dalszy na fol. 167v).",
     """[fol. 167r]
4ta Testis: Dorota Samborska [?] zeznała pod sumieniem, iż widziała na własne oczy jak Bartłomiej Grudzień był bity i poszarpany przez pozwanego.

5tus Testis: Stanisław Różyński zeznał zgodnie z poprzednimi świadkami, potwierdzając gwałt i zniewagę zadaną Grudniowi.

Inter Bartholomaeum Grudzień Actorem et Annam Foxowa Viduam Citatam.
W sprawie o dług i szkodę przez syna pozwanej uczynioną, sąd udziela dylacyi na żądanie wdowy do przyszłych sądów.

Contumax Hon[estus] Martinus Sitarski ex Instantia Catharinae Starsińska [?].
W sprawie o sukcesyą i część domu po nieboszczyku mężu, ponieważ pozwany Marcin Sitarski na termin prawny nie stanął..."""),

    (333, "fol. 167v (167v)", "1682",
     "Dokończenie kontumacji M. Sitarskiego; St. Kawrocki vs J. Wardęga; sesja przed św. Wawrzyńcem 1682 r.: Krzysztof Przyłuba vs Wojciech Wardęga; manifestacje W. Zająca [?] i M. Sitarskiego (zeznanie W. Lisa)",
     "Marcin Sitarski, Katarzyna Starsińska [?], Stanisław Kawrocki, Jakub Wardęga, Krzysztof Przyłuba, Wojciech Wardęga, Wojciech Zając [?], Wojciech Lis",
     "-",
     "Wpisy na fol. 167v: 1) dokończenie kontumacji Marcina Sitarskiego; 2) sprawa Stanisława Kawrockiego vs Jakuba Wardęgi; 3) sesja w piątek przed św. Wawrzyńcem 1682 r.: Krzysztof Przyłuba vs Wojciech Wardęga; 4) Relatio ex parte Alberti Wardęga / Manifestatio Alberti Zając [?] oraz Manifestatio Martini Sitarski z zeznaniem Wojciecha Lisa.",
     """[fol. 167v]
[...] sąd zapisuje niestawiennictwo (contumaciam) pozwanego Marcina Sitarskiego z zachowaniem prawa powódki.

Inter Stanislaum Kawrocki Actorem et Iacobum Wardęga Citatum.
Strony stawiły się w terminie; sąd odsyła sprawę do ostatecznego rozstrzygnięcia po okazaniu kwitów.

Actum Feria Sexta ante Festum S. Laurentii Martyris A.D. 1682.
Inter Christophorum Przyłuba Actorem et Albertum Wardęga Citatum.
W sprawie o granicę i zaoranie miedzy, sąd nakazuje wysłanie ławników na grunt dla obejrzenia szkody.

Manifestatio Alberti Zając [?] et Relatio ex parte Alberti Wardęga.
Uczciwy Wojciech Zając [?] manifestował się o szkodę w ogrodzie i płocie przez bydło sąsiedzkie poczynioną.

Manifestatio Martini Sitarski.
Przed urzędem stanął Wojciech Lis zeznał na żądanie Marcina Sitarskiego, iż słyszał ugodę między stronami i żadnych krzywd przy tym nie było."""),

    (334, "fol. 168r (168)", "1682",
     "Manifestacja Jana Grudniowica; Limitatio Causarum wójta Walentego Janaszkowica (odroczenie sądów na czas żniw do środy po św. Bartłomieju); wizja w domu młynarza Wojciecha Łacińskiego",
     "Jan Grudniowic, Walenty Janaszkowic (wójt), Wojciech Łaciński (młynarz), Paweł Norkowski (ławnik), Jan Chrzelewski (ławnik)",
     "-",
     "Trzy wpisy na fol. 168r: 1) Manifestatio Ioannis Grudniowic; 2) Limitatio Causarum z mandatu wójta Walentego Janaszkowica — odroczenie sądów z powodu żniw do środy po św. Bartłomieju 1682 r.; 3) Actum die Sabbati in Vigilia S. Bartholomaei Apostoli — relacja ławników Pawła Norkowskiego i Jana Chrzelewskiego z wizji w domu Wojciecha Łacińskiego młynarza na granicy z gruntem żydowskim/ogrodowym.",
     """[fol. 168r]
Manifestatio Ioannis Grudniowic.
Jan Grudniowic manifestował się przeciwko stronie przeciwnej o niedotrzymanie terminu i dalsze szkody.

Limitatio Causarum ex Mandato Dni Valentini Janaszkowic Advocati Crasn[icensis].
Z rozkazania P. Walentego Janaszkowica Wójta Kraśnickiego wszystkie sprawy sądowe z powodu pilnych robót żniwnych limitują się i odkładają aż do środy po święcie św. Bartłomieja Apostoła w roku 1682, wyjąwszy sprawy gwałtowne i kryminalne.

Actum die Sabbati in Vigilia S. Bartholomaei Apostoli [1682].
Relatio Scabinorum in domo Alberti Łaciński Molitoris.
Delegowani ławnicy Paweł Norkowski y Jan Chrzelewski odprawili wizyą w domu i ogrodzie Wojciecha Łacińskiego młynarza, na granicy z gruntem żydowskim, opisując położenie płotu, rowu i miedzy granicznej."""),

    (335, "fol. 168v (168v)", "1682",
     "Wielki Sąd Gajony (ostatni dzień sierpnia 1682 r.) po limitacji: Żyd Mendel Josekowic vs Wojciech Zarziecki [?], Paweł Paszkowski [Pąskowski?] vs Jan Barankowic, Wojciech Grabiec vs Mikołaj Słabowicz [?], sesja przed Narodzeniem NMP 1682 r.",
     "Mendel Josekowic (Żyd), Wojciech Zarziecki [?], Paweł Paszkowski [Pąskowski?], Jan Barankowic, Wojciech Grabiec [Grzebień?], Mikołaj Słabowicz [?]",
     "-",
     "Sesja wielka gajona w poniedziałek ostatniego sierpnia 1682 r. (Prima Sessio post Limitationem Causarum): 1) Żyd Mendel Josekowic vs Wojciech Zarziecki [?] (nakaz zapłaty); 2) Paweł Paszkowski [Pąskowski?] vs Jan Barankowic (dylacja na świadków); 3) Wojciech Grabiec [Grzebień?] vs Mikołaj Słabowicz [?]; poniżej sesja w środę przed Narodzeniem NMP 1682 r. (2 września): Paweł Paszkowski vs Jan Barankowic.",
     """[fol. 168v]
Actum Crasnicii Feria Secunda ultima die Augusti [1682].
Iudicium Magnum Bannitum Necessarium — Prima Sessio post Limitationem Causarum.

Inter Iudaeum Mendel Josekowic Actorem et Albertum Zarziecki [?] Citatum.
W sprawie o dług pieniężny, ponieważ pozwany nie zaprzecza należności, sąd nakazuje zapłatę w terminie dwuniedzielnym pod rygorem egzekucyi.

Inter Paulum Paszkowski [Pąskowski?] Actorem et Ioannem Barankowic Citatum.
W sprawie o zniewagę i dług, sąd udziela powodowi dylacyi na stawienie świadków do przyszłego sądu.

Inter Albertum Grabiec [Grzebień?] Actorem et Nicolaum Słabowicz [?] Citatum.
Strony złożyły wyjaśnienia w sporze o grunt i miedzę; sprawa odłożona do wizyi.

Actum Feria Quarta ante Nativitatis B.M.V. 1682.
Inter Paulum Paszkowski Actorem et Ioannem Barankowic Citatum.
Powód stawił się gotowy do dowodu; sąd odroczył wyrok do wysłuchania świadków."""),

    (336, "fol. 169r (169)", "1682",
     "Kontumacja Tomasza Kowalika (inst. Żyda Mendla); protestacja Bartłomieja Grudniewica vs Marcin Sitarski; Aleksander Łachorowski vs żona Andrzeja Kantorka; Żyd Erszko Wigdorowic vs wdowa Grochowa (15 złp); submisja Tomasza Korbanowskiego (15 złp); protestacja Benedykta Kowalczyka vs Tomasz Korbanowski",
     "Tomasz Kowalik, Mendel (Żyd), Bartłomiej Grudniewic, Marcin Sitarski, Aleksander Łachorowski [Lachorowski?], Andrzej Kantorek, Erszko Wigdorowic (Żyd), Grochowa (wdowa), Tomasz Korbanowski, Benedykt Kowalczyk",
     "15 złp",
     "Sześć wpisów na fol. 169r: 1) Contumax Thomas Kowalik z instancji Żyda Mendla; 2) Protestatur Bartłomiej Grudniewic przeciw Marcinowi Sitarskiemu; 3) Aleksander Łachorowski [Lachorowski?] vs żona Andrzeja Kantorka o wydatki i targowanie; 4) Żyd Erszko Wigdorowic vs wdowa Grochowa (15 złp na św. Franciszek); 5) Submissio Tomasza Korbanowskiego na 15 złp; 6) Protestacja Benedykta Kowalczyka przeciw Tomaszowi Korbanowskiemu o pobicie w głowę.",
     """[fol. 169r]
Contumax Thomas Kowalik Ex Instantia Perfidi Iudaei Mendel.
Zapisano niestawiennictwo Tomasza Kowalika na żądanie niewiernego Żyda Mendla.

Protestatur Hnstus Bartholomaeus Grudniewic Contra Hnstum Martinum Sitarski pro famul[o] praest[ando].
Bartłomiej Grudniewic protestował się przeciwko Marcinowi Sitarskiemu o zatrzymanie zasług i zniewagę.

Inter Alexandrum Łachorowski [Lachorowski?] Actorem et Consortem Andreae Kantorek Citatam.
Ex Decreto Iudicii pozwana strona ma oddać wszystkie ekspensa i pieniądze Aktorowi za tego torepka [towaru?], jako go stargowała do słońca zachodu.

Inter Erszko Wigdorowic Iudaeum Actorem et Hnstam Viduam Grochowa Citatam.
Ma pozwana strona oddać złotych 15 na Święty Franciszek bez żadnego prawa i zwłoki. D[ecretum] est conotat[um].

Submissio Hnsti Thomae Korbanowski.
Przed urzędem niniejszym stanąwszy uczciwy Tomasz Korbanowski submitował się złotych piętnaście (zł 15) oddać za tydzień.

Protestatur Benedictus Kowalczyk Contra Thomam Korbanowski.
Do Urzędu i Akt niniejszych przyszedłszy Benedykt Kowalczyk żałobliwie się protestował przeciwko Tomaszowi Korbanowskiemu, iż w drodze niedaleko Urzędowa [?] zbił go w głowę kijem i ranił, ofiarując się prawnie dochodzić."""),

    (337, "fol. 169v (169v)", "1682",
     "Potrójny areszt Tomasza Pazikiewica na gruncie P. Sikorskiego zwanym Błam przeciw Monice Niużkiewiczowej; kwitacja i rezygnacja ogrodu na Przedmieściu Podleśnym przez Jadwigę Jerecbuscową i Wawrzyńca Dudka na rzecz Augustyna i Elżbiety Cwieczków za 50 złp",
     "Tomasz Pazikiewic (ławnik), P. Sikorski, Monika Niużkiewiczowa [Miuszkiewiczowa?], Augustyn Cwieczek, Elżbieta Cwieczkowa, Jadwiga Jerecbuscowa (wdowa), Wawrzyniec Dudek, Walenty Janaszkowic (wójt), Andrzej Jaroszka [Taraska?], Wojciech Prugi [?]",
     "50 złp",
     "Trzy wpisy na fol. 169v: 1) Famosus Thomas Pazikiewic Scabinus Iuratus zakłada potrójny areszt na gruncie zwanym Błam P. Sikorskiego przeciw Monice Niużkiewiczowej; 2) przekreślona kwitacja Augustyna Cwieczka na 50 złp; 3) Rezygnacja (sprzedaż) ogrodu/placu na Przedmieściu Podleśnym między drogą pospolitą Podleśną a miedzami Andrzeja Jaroszka i Wojciecha Prugiego przez Jadwigę Jerecbuscową wdowę i opiekuna Wawrzyńca Dudka na rzecz małżonków Augustyna i Elżbiety Cwieczków za 50 złp, przed wójtem Walentym Janaszkowicem.",
     """[fol. 169v]
Famosus Thomas Pazikiewic Scabinus Iuratus Crasn[icensis] posuit trinum Arestum super fundo dicto Błam Dni P. Sikorski, aby pomieniona Pani Monika Niużkiewiczowa [Miuszkiewiczowa?] nie ważyła się tejże roli ani orać ani do rąk brać pod aresztem.

Quietatio Hnsti Augustini Cwieczek de Summa Floren[orum] 50. [wpis przekreślony]

Resignatio Inter Hedvigim Jerecbuscowa Viduam et Maritum [Tutorem] Laurentium Dudek Tutores ex Una et altera vero parte Hnstum Augustinum Cwieczek et Elisabetham Coniuges.
W domu sławetnego P. Walentego Janaszkowica Wójta i Sędziego Kraśnickiego w przytomności tegoż i przed dwoma ławnikami stał się pewny targ, kupno i przedaż między stronami: z jednej strony uczciwą Jadwigą Jerecbuscową wdową i opiekunem dzieci Wawrzyńcem Dudkiem, a z drugiej strony uczciwym Augustynem Cwieczkiem i Elżbietą małżonką jego. Jadwiga Jerecbuscowa za zezwoleniem opiekuna przedała swój własny plac i ogród leżący na Przedmieściu Podleśnym między drogą pospolitą Podleśną a miedzami z jednej strony Andrzeja Jaroszka [Taraski?] a z drugiej strony ogrodem Wojciecha Prugiego [?] uczciwemu Augustynowi Cwieczkowi i Elżbiecie małżonce jego na czasy wieczyste za sumę złotych polskich pięćdziesiąt (50 złp) monety i liczby ręcznej, odliczając złotych po groszy 30."""),

    (338, "fol. 170r (170)", "1682",
     "Sesja 4 września 1682 r.: Wojciech Zajączek vs Jan Dziadupek; Tomasz Pazikiewic vs Monika Niużkiewiczowa o sukcesję; wizja szkody na gruncie Wojciecha Zioski [?]",
     "Wojciech Zajączek (ławnik), Jan Dziadupek, Tomasz Pazikiewic, Monika Niużkiewiczowa [Miuszkiewiczowa?], Wojciech Ziosko [?], Walenty Janaszkowic (wójt)",
     "-",
     "Sesja w piątek 4 września 1682 r.: 1) sprawa Wojciecha Zajączka przeciw Janowi Dziadupkowi i żonie jego o zburzenie ściany i wybicie okna (odesłanie do świadków i przysięgi); 2) sprawa Tomasza Pazikiewica przeciw Monice Niużkiewiczowej o sukcesję i zapis (dylacja do dwóch niedziel); 3) Visio damni Hnsti Alberti Ziosko [?] — opis szkód wyrządzonych przez bydło na gruncie, z polecenia wójta Walentego Janaszkowica.",
     """[fol. 170r]
Actum Feria Sexta 4ta Septembris Anno Dni 1682.
Inter Hnstum Albertum Zajączek Actorem et Hnstum Ioannem Dziadupek et Consortem eius Citat[os].
Przedłożył skargę Aktor na pozwanego, iż żona jego ściany pewnej wybiła część blisko dachu i szkodę wielką uczyniła, w czym pozwany z żoną swoją odpowiedział, że to nie z ich winy i po prośbie sąsiedzkiej naprawi. Sąd nakazuje wizyą i świadectwo sąsiadów na termin przyszły.

Inter Fam[atum] Thomam Pazikiewic Actorem et Dnam Monicam Niużkiewiczowa Citatam.
W sprawie o sukcesyą i zapis po przodkach, za żądaniem strony pozwanej Sąd daje dylacyą do dwóch niedziel.

Visio damni Hnsti Alberti Ziosko [?].
Z ramienia sławetnego P. Walentego Janaszkowica Wójta Kraśnickiego wysłani ławnicy Wojciech Zajączek z pisarzem na wizyą szkody przez bydło na gruncie uczynionej, znaleźli wielką szkodę w zbożu i grochu przez bydło rogowe i konie poczynioną, oszacowaną przez sąsiadów."""),

    (339, "fol. 170v (170v)", "1682",
     "Sesja przed Narodzeniem NMP 1682 r.: protestacja woźnego Jana Srebrnickiego przeciw Tomaszowi Banaszkowi alias Kowalczykowi; Wielki Sąd po Narodzeniu NMP 1682 r.: Instygator vs Stanisław i Szymon Soleccy; kontumacja Jana Baranowica",
     "Jan Srebrnicki (woźny), Tomasz Banaszek alias Kowalczyk, Błażej, Wojciech Banaszkiewic (instygator), Stanisław Solecki, Szymon Solecki, Jan Baranowic, Józef [?]",
     "-",
     "Wpisy na fol. 170v: 1) sesja w poniedziałek przed Narodzeniem NMP 1682 r. (7 września): protestacja sługi miejskiego (woźnego) Jana Srebrnickiego przeciw Tomaszowi Banaszkowi alias Kowalczykowi o napaść i pobicie na drodze; 2) Wielki Sąd Gajony w poniedziałek po Narodzeniu NMP 1682 r. (14 września): sprawa instygatora Wojciecha Banaszkiewica przeciw braciom Stanisławowi i Szymonowi Soleckim o grzywny dekretowe; 3) kontumacja Jana Baranowica z instancji Józefa [?] (ciąg dalszy na fol. 171r).",
     """[fol. 170v]
Actum Feria Secunda ante Festum Beatae Mariae Virginis [Nativitatis] Anno Dni 1682.
Protestatur Bedellus Ioannes Srebrnicki [Serebnicki?] Contra Thomam Banaszek alias Kowalczyk.
Do Urzędu i Akt niniejszych przyszedłszy sługa miejski Jan Srebrnicki żałobliwie uczynił protestacyą przeciwko Tomaszowi Kowalczykowi o to, iż gdy go w sprawie urzędowej napotkał na drodze, ten z Błażejem rzucił się na niego, zbił twardym kijem i poszarpał na nim suknią, rany na ramieniu i głowie zadając.

Actum Coram Iudicio Magno Bannito Necessario Advocatiali et Scabinali Iurato Crasn[icensi] Feria Secunda post Festum Mariae Virginis Nativitatis prox[ima] Anno Dni 1682.
Inter Instigatorem Dni Alberti Banaszkiewic Actorem et Stanislaum et Simonem Soleccy fratres Citatos.
Ponieważ pozwani według dekretu nie zapłacili grzywien i winy swojej, sąd nakazuje aresztowanie i oddanie do więzienia aż do zadośćuczynienia.

Contumax Dnus Ioannes Baranowic Ex Instantia Hnsti Iosephi [?].
Na terminie dzisiejszym z instancyi powoda nie stanął pozwany Jan Baranowic ani się usprawiedliwił..."""),

    (340, "fol. 171r (171)", "1682",
     "Dokończenie kontumacji Jana Baranowica; kontumacja Wojciecha Zogaya (inst. Żyda Erszka Wigdorowicza, 6 złp); przeor konwentu kraśnickiego vs Marcin Sitarski; zeznanie Maryny Piotrowczykowej; sesja 15 września 1682 r.: Maciej Kopt vs Kazimierz Spodniewic i Marcin Sitarski",
     "Jan Baranowic, Wojciech Zogay [Rogay?], Erszko Wigdorowicz (Żyd), Konran [?] Tarabowicz (przeor/dyrektor Różańca Św.), Marcin Sitarski, Maryna Piotrowczykowa, Maciej Kopt [?], Kazimierz Spodniewic (tkacz)",
     "6 złp",
     "Pięć wpisów na fol. 171r: 1) dokończenie kontumacji Jana Baranowica; 2) kontumacja Wojciecha Zogaya [Rogaya?] z instancji Żyda Erszka Wigdorowicza (6 złp długu); 3) sprawa przeora i dyrektora Bractwa Różańca Św. przeciw Marcinowi Sitarskiemu o cząstkę/legat; 4) Relatio Maryny Piotrowczykowej o kradzieży garnków spod progu; 5) sesja we wtorek po Podwyższeniu Krzyża Św. 1682 r. (15 września): protestacja Macieja Kopta [?] przeciw tkaczowi Kazimierzowi Spodniewicowi i Marcinowi Sitarskiemu o napaść i pobicie.",
     """[fol. 171r]
[...] i według prawa szkodę ma Aktorowi zapłacić w dwie niedziele z nakładami prawnymi.

Contumax Albertus Zogay [Rogay?] Ex Instantia Perfidi Erszko Wigdorowicz.
Zapisano niestawiennictwo Wojciecha Zogaya [Rogaya?] w sprawie o dług 6 złotych polskich z nakazem zapłaty w terminie prawnym pod rygorem egzekucyi.

Inter Admodum Rndum Patrem Priorem Dnum Conranum [?] Tarabowicz Directorem S. Rosarii Crasn[icensis] et Martinum Sitarski Citatum.
W sprawie o cząstkę i zapis na Różaniec Św. przez Aktora przedłożony, sąd niniejszy odsyła strony do ksiąg na przyszły termin.

Relatio Marinae Piotrowczykowa.
Zeznała pod sumieniem, iż widziała jak w nocy wykopano spod progu garnki i miedź, ale nie wie kto zabrał.

Actum Feria Tertia post Festum Exaltationis S. Crucis [1682].
Protestatur Mathias Copt [Kopt?] Contra Casimirum Spodniewic Textorem et Martinum Sitarski.
Przed urzędem stanął Maciej Kopt i protestował się przeciwko Kazimierzowi Spodniewicowi tkaczowi i Marcinowi Sitarskiemu, iż w domu Sitarskiego rzucili się na niego z kijami i szablą, chcąc go zabić, a gdy uciekał przez okno, gonili go z krzykiem."""),

    (341, "fol. 171v (171v)", "1682",
     "Protestacja Józefa Rabackiego vs Szymon Solecki i Marianna Sitarska (16 września 1682 r.); protestacja i obdukcja ran Tomasza Kłopotka vs Andrzej sługa Twardowica; wyrok Żyda Mendla Josekowica vs Wojciech Zogay",
     "Józef Rabacki [Kabacki?], Szymon Solecki, Marianna Sitarska, Tomasz Kłopotek [Kłopotko?], Andrzej (sługa Twardowica), Stanisław Twardowic, Paweł Kłopotek, Paweł Norkowski, Mendel Josekowic (Żyd), Wojciech Zogay [Rogay?]",
     "40 złp [?]",
     "Trzy wpisy na fol. 171v: 1) protestacja Józefa Rabackiego przeciw Szymonowi Soleckiemu i Mariannie Sitarskiej (16 września 1682 r.) o awanturę i próbę zabójstwa; 2) protestacja Tomasza Kłopotka przeciw Andrzejowi słudze Twardowica o pobicie wraz z obdukcją ran (wzmianka o Pawle Kłopotku bracie stryjecznym i parobku P. Norkowskiego); 3) wyrok w sprawie Żyda Mendla Josekowica przeciw Wojciechowi Zogayowi [Rogayowi?] o dług.",
     """[fol. 171v]
Sub eodem Actu. Protestatur Laboriosus Iosephus Rabacki [Kabacki?] Contra Simonem Solecki et Marinam Sitarska.
Przed Urzędem niniejszym stanąwszy pracowity Józef Rabacki żałobliwie protestował się przeciwko Szymonowi Soleckiemu i Mariannie Sitarskiej, iż w domu zwołali ludzi, aby go zabili, a Sitarska krzyczała żeby go targać i bić, co słyszeli sąsiedzi. Actum Feria Quarta post Festum Exaltationis S. Crucis Anno Dni 1682.

Protestatur Hnstus Thomas Kłopotek [Kłopotko?] Contra Andream Famulum Twardowiczowi.
Stanąwszy przed urzędem wójtowskim Tomasz Kłopotek protestował się przeciwko Andrzejowi słudze Stanisława Twardowica, iż ten bez żadnej przyczyny napadł go na drodze przed domem brata jego stryjecznego Pawła Kłopotka i pobił ciężko w głowę i lewą rękę, aż krew ciekła, czego świadkiem parobek P. Norkowskiego.
Obductio Vulnerum Thomae Kłopotek: rany krwawe na lewej stronie głowy i ręce sine spuchnięte.

Inter Perfidum Mendel Josekowic Iudaeum Actorem et Albertum Zogay [Rogay?] Citatum.
W sprawie o dług złotych czterdzieści [?] z submisyi wynikający, sąd nakazuje zapłatę według zapisu w terminie dwuniedzielnym. D[ecretum] est ab utraque parte susceptum."""),

    (342, "fol. 172r (172)", "1682",
     "Paweł Chmarowic vs Maciej Kempa; zeznania z instancji Macieja Raimaka (Żyd Heliasz karczmarz, Ewa Staszyńska [?] alias Grulicha o Kazimierzu Pawelcu [Pawełku?]); sesja 18 września 1682 r.: zeznanie Tomasza Paska z instancji Macieja Pałki",
     "Paweł Chmarowic, Maciej Kempa, Maciej Raimak [Rainak?], Heliasz (Żyd karczmarz), Kazimierz Pawelec [Pawełek?], Ewa Staszyńska [Stasikowa?] alias Grulicha, Kostygowa [?], Tomasz Pasek, Maciej Pałka",
     "-",
     "Wpisy na fol. 172r: 1) sprawa Pawła Chmarowica przeciw Maciejowi Kempie o siano i miedzą; 2) Testimonium ex parte Mathiae Raimak — zeznania Żyda Heliasza karczmarza o bójce Kazimierza Pawelca [Pawełka?] z Raimakiem oraz 2. świadka Ewy Staszyńskiej [?] alias Grulichy o pobiciu żony Raimaka; 3) sesja w piątek przed św. Mateuszem 1682 r. (18 września): zeznanie Tomasza Paska na rzecz Macieja Pałki o zajściu u Żyda Heliasza.",
     """[fol. 172r]
Inter Fam[atum] Paulum Chmarowic Actorem et Hnstum Mathiam Kempa Citatum.
W sprawie o zaoranie miedzy i zabranie siana, strony zgodziły się na ugodę sąsiedzką i rozgraniczenie przed urzędem.

Testimonium ex parte Mathiae Raimak [Rainak?].
1mus Testis: Niewierny Żyd Heliasz Karczmarz Obywatel Miasta Kraśnika pod sumieniem zeznał, iż w niedzielę po południu przyszedł Kazimierz Pawelec [Pawełek?] do domu mego y w izbie z Maciejem Raimakiem zaczął zwadę, a potem chwyciwszy za kij i szablę bił go po głowie, aż ludzie rozbiegli się z krzykiem.

Secunda Relatio: Uczciwa Ewa Staszyńska [Stasikowa?] alias Grulicha zeznała, iż widziała żonę Raimaka pobitą przez Kostygową [?] w niedzielę pod wieczór na ulicy.

Actum Feria Sexta ante Festum S. Matthaei Apostoli Anno Dni 1682.
Testimonium ex parte Mathiae Pałka.
Uczciwy Thomasz Pasek zeznał, iż w niedzielę u Żyda Heliasza siedział przy piwie z Maciejem Pałką, gdy przyszli napastnicy z szablami i kijami i chcieli ich bić, tak że ledwo uszli do miasta."""),

    (343, "fol. 172v (172v)", "1682",
     "Zeznania o skradzionej czapce i Marcina Sitarskiego (Ewa Gorlicka, Michał mieszczanin kraśnicki, Anna Baszkowska); skarga przeora klasztoru kraśnickiego przeciw rajcy Marcinowi Sitarskiemu",
     "Ewa Gorlicka, Piotr Gacławski [?], P. Rybowski [?], Marcin Sitarski (rajca), Michał (mieszczanin kraśnicki), Anna Baszkowska, Agnieszka Pielaszkowa, przeor konwentu kraśnickiego",
     "5 złp",
     "Cztery wpisy na fol. 172v: 1) Relatio Ewy Gorlickiej o 5 złp danych za wykupienie czapki od P. Sitarskiego; 2) Secunda Relatio Michała mieszczanina kraśnickiego o czapce i słowach żony Sitarskiej; 3) Tertia Relatio Anny Baszkowskiej; 4) skarga przeora konwentu kraśnickiego przeciw rajcy Marcinowi Sitarskiemu o czapkę skradzioną (ciąg dalszy na fol. 173r).",
     """[fol. 172v]
Relatio Hnstae Ewae Gorlicka.
Zeznała, iż za nieboszczyka Piotra Gacławskiego [?] dano złotych pięć (zł 5) aby oddał czapkę z zakrystyi wziętą, a P. Rybowski i P. Sitarski rozmawiali o tej czapce, żeby nie wspominać żeby miała zginąć.

Secunda Relatio.
Uczciwy Michał Mieszczanin Kraśnicki zeznał, iż słyszał od żony P. Sitarskiego jak mówiła o tej czapce że u nich była i żeby nie wydawać tego przed ludźmi.

Tertia Relatio.
Anna Baszkowska zeznała, iż u Sitarskich słyszała rozmowę o tej czapce i srebrze z P. Agnieszką Pielaszkową, a żona Sitarskiego prosiła żeby tego przed nikim nie wspominać.

Inter Rndum Patrem Priorem Conventus Crasn[icensis] Praedicatorum Actorem et Fmtum Martinum Sitarski Consul[em] Crasn[icensem] Citatum.
Na terminie dzisiejszym ponowił skargę P. Przeor imieniem konwentu i księdza proboszcza o czapkę skradzioną z zakrystyi, na którą pozwany Sitarski miał dawać pieniądze..."""),

    (344, "fol. 173r (173)", "1682",
     "Dokończenie sprawy przeora vs Marcin Sitarski (odłożenie do środy); manifestacja Wojciecha i Zofii Kominkowiców przeciw Mariannie żonie Marcina Sitarskiego (o syna Szymona i czary/ziele)",
     "Marcin Sitarski (rajca), przeor konwentu kraśnickiego, Wojciech Kominkowic, Zofia Kominkowicowa, Marianna Sitarska, Szymon Kominkowic",
     "-",
     "Dwa wpisy na fol. 173r: 1) dokończenie dekretu w sprawie przeora przeciw Marcinowi Sitarskiemu — odroczenie do środy, aby podejrzana osoba (suspecta persona) została oddana do więzienia lub zbadana; 2) Sub eodem Actu — Manifestatio Wojciecha Kominkowica i żony jego Zofii przeciwko Mariannie żonie Marcina Sitarskiego o zwodzenie ich syna Szymona od dwóch lat i dawanie mu czarów/ziela.",
     """[fol. 173r]
[...] pieniądze w których ta czapka była, a o zgubie tej czapki nie wspominał; żąda Aktor sprawiedliwości, aby podejrzana osoba (suspecta persona) wzięta była do więzienia, a sprawa odłożona zostaje do środy dla dalszego dochodzenia.

Sub eodem Actu.
Manifestatio Hnsti Alberti Kominkowic et Zophiae Consortis eius Contra Mariannam Consortem Martini Sitarski.
Do Urzędu i Akt niniejszych przyszedłszy Wojciech Kominkowic i Zofia małżonkowie żałobliwie się oświadczyli przeciwko Mariannie małżonce Marcina Sitarskiego, iż ona zapomniawszy bojaźni Bożej syna naszego Szymona od dwóch lat uwodzi i zwodzi, dając mu jakieś korzenie i ziele przeciwko woli naszej rodzicielskiej, a gdy jej tego bronimy, grozi nam i synowi naszemu, czegośmy się bojąc przed urzędem manifestujemy i do akt zapisujemy."""),

    (345, "fol. 173v (173v)", "1682",
     "Sesja po św. Mateuszu 1682 r. (23 września): Żyd Mendel vs Wojciech Zogay (17 złp); Maciej Pałka vs Kazimierz Rzozowski [Paweł Łężyński] (kara za napaść w gospodzie); Tomasz Kłopotek vs Andrzej",
     "Mendel (Żyd), Wojciech Zogay [Rogay?], Maciej Pałka, Kazimierz Rzozowski, Paweł Łężyński, Tomasz Kłopotek, Andrzej",
     "17 złp",
     "Sesja w środę po św. Mateuszu 1682 r. (23 września): 1) Żyd Mendel vs Wojciech Zogay [Rogay?] o 17 złp (dylacja po św. Michale); 2) Maciej Pałka vs Kazimierz Rzozowski (w tekście też Paweł Łężyński) o napaść w gospodzie — wyrok: kara siedzenia w niedzielę i przeproszenie w obecności 6 osób; 3) Tomasz Kłopotek vs Andrzej o pobicie (wywód oczyszczenia).",
     """[fol. 173v]
Actum Feria Quarta post Festum S. Matthaei prox[ima] Anno Dni 1682.
Inter Perfidum Mendel Iudaeum Actorem et Hnstum Albertum Zogay [Rogay?] Citatum.
Ex consensu partium sąd daje dylacyą do zapłacenia sumy złotych siedemnastu (zł 17) na czas po świętym Michale.

Inter Mathiam Pałka Actorem et Casimirum Rzozowski Citatum.
Ponieważ się pokazało z świadectw, że pozwany wraz z Pawłem Łężyńskim napadli Aktora w gospodzie spokojnie siedzącego, z czego krwawa zwada wynikła, Sąd skazuje pozwanego aby odsiedział w niedzielę w więzieniu i przeprosił Aktora w obecności ludzi godnych, pokrywając nakłady prawne.

Inter Thomam Kłopotek Actorem et Andream [famulum Twardowiczowi] Citatum.
W sprawie o pobicie, ponieważ świadectwa nie dowiodły jednoznacznie kto pierwszy zaczął, pozwany ma przysiądz iż niewinien jest rany zadanej."""),

    (346, "fol. 174r (174)", "1682",
     "Paweł Chmarowic vs Maciej Peonik [Pionek?] o spasienie trawy; wyrok w sprawie przeora konwentu kraśnickiego przeciw Marcinowi Sitarskiemu o skradzioną czapkę ze srebrnymi krzyżykami (nakaz zwrotu lub zapłaty)",
     "Paweł Chmarowic, Maciej Peonik [Pionek?], przeor konwentu kraśnickiego, Marcin Sitarski, P. Batoz [Batorz?], Niużkiewicowa",
     "-",
     "Dwa wpisy na fol. 174r: 1) sprawa Pawła Chmarowica przeciw Maciejowi Peonikowi [Pionkowi?] o spasienie trawy (odesłanie do ksiąg); 2) obszerny wyrok w sprawie przeora konwentu kraśnickiego przeciwko Marcinowi Sitarskiemu o skradzioną czapkę ze srebrnymi krzyżykami — sąd uznaje poszlaki za mocne i nakazuje Sitarskiemu oddać czapkę albo zapłacić jej wartość i koszty konwentowi do środy.",
     """[fol. 174r]
Inter Fam[atum] Paulum Chmarowic Actorem et Mathiam Peonik [Pionek?] Citat[um].
W sprawie o spasienie trawy i zniewagę Aktorowego syna, sąd niniejszy odsyła strony do ksiąg po przejrzeniu dekretów dawnych.

Inter Rndum Patrem Priorem Convent[us] Crasn[icensis] Actorem et Martinum Sitarski Citat[um].
W sprawie między Wielebnym Konwentem o czapkę skradzioną z zakrystyi a Marcinem Sitarskim, Sąd niniejszy po tak wielu dylacyach i świadectwach uznaje iż pozwany wziął pieniądze na wykupienie czapki, a w domu jego znaleziono rzeczy podejrzane y krzyżyki srebrne; przeto nakazuje Sąd aby pozwany pomienioną czapkę do dnia przyszłego we środę oddał, albo w niedostatku jej wartość zapłacił z nakładami prawnymi na ręce powodowej strony. Decretum ab utraque parte susceptum."""),

    (347, "fol. 174v (174v)", "1682",
     "Krystyna Mazurowa alias Kujonkowa vs Tomasz Habur (ugoda); Tomasz Pazikiewic vs Monika Niużkiewiczowa; Jan Srebrnicki vs Sobestian Kowalski [Kondrat?], obdukcja ran Michała Poronina; protestacja i obdukcja ran Stanisława Małkowiczowica alias Kowala przeciw Janowi Rycekowi kowalowi",
     "Krystyna Mazurowa alias Kujonkowa, Tomasz Habur, Tomasz Pazikiewic, Monika Niużkiewiczowa, Jan Srebrnicki, Sobestian Kowalski [Kondrat?], Michał Poronin, Grzymuła, Łukasz Pąkarowski, Stanisław Małkowiczowic alias Kowal, Jan Rycek (kowal), Sobestian Balcerowski (ławnik), Wojciech Janaszkowic (ławnik)",
     "-",
     "Pięć wpisów na fol. 174v: 1) ugoda Krystyny Mazurowej alias Kujonkowej z bratem Tomaszem Haburem w sprawie sukcesji; 2) dylacja w sprawie Tomasza Pazikiewica vs Moniki Niużkiewiczowej; 3) sprawa Jana Srebrnickiego przeciw Sobestianowi Kowalskiemu [Kondratowi?] o pobicie i wydarcie sukni; 4) obdukcja ran Michała Poronina pobitego przez Grzymułę (wzmianka o Łukaszu Pąkarowskim); 5) protestacja i początek obdukcji ran Stanisława Małkowiczowica alias Kowala przeciw Janowi Rycekowi kowalowi (delegowani ławnicy Sobestian Balcerowski i Wojciech Janaszkowic; dok. na fol. 175r).",
     """[fol. 174v]
Inter Christinam Mazurowa alias Kuyonkowa Actorem et Thomam Habur fratrem eius germanum Citatum.
Strony zgodnie stawiły się na dekret względem sukcesyi po nieboszczyku, godząc się polubownie.

Inter Fmtum Thomam Pazikiewic Actorem et Fmtam Monicam Niużkiewiczowa Citatam.
Datur dilatio na postanowienie świadectw z obu stron w sprawie o dowiedzenie zapisu.

Inter Providum Ioannem Srebnicki Actorem et Hnstum Sobestianum Kowalski [Kondrat?] Citatum.
W sprawie o pobicie Aktora y wydarcie sukni przez pozwanego, ponieważ świadkowie jeszcze nie zeznali, sąd odkłada sprawę do przyszłej sesyi.

Obductio Vulneris Michaelis Poronin.
Na wezwanie Michała Poronina widziano rany przez Grzymułę w karczmie na sobótce zadane: na prawej ręce i głowie sine i krwawe.

Protestatur Hnstus Stanislaus Małkowiczowic alias Kowal Contra Ioannem Rycek [Ryczek?].
Stanisław Małkowiczowic mieszczanin kraśnicki alias Kowal protestował się przeciwko Janowi Rycekowi kowalowi o napaść w gospodzie przy posiedzeniu i zadanie ciężkich ran.
Obductio Vulneris Stanislai Małkowiczowic: z ramienia Wójta Walentego Janaszkowica wysłani ławnicy Sobestian Balcerowski y Wojciech Janaszkowic..."""),

    (348, "fol. 175r (175)", "1682",
     "Dokończenie obdukcji ran Stanisława Małkowiczowica (sprawca Jan Rycek); sesja 25 września 1682 r.: zeznanie Agnieszki żony Stanisława Pastuszki na rzecz Józefa Rabackiego o bójce u Żyda Mośka",
     "Stanisław Małkowiczowic, Jan Rycek, Agnieszka Pastuszkowa, Stanisław Pastuszka, Józef Rabacki, Marcin Sitarski, Sitarska, Maciej Pałka",
     "-",
     "Dwa wpisy na fol. 175r: 1) dokończenie obdukcji ran Stanisława Małkowiczowica (rany na głowie po lewej stronie, nad lewą brwią i na lewym ramieniu od Jana Ryceka); 2) sesja w piątek po św. Mateuszu 1682 r. (25 września): zeznanie uczciwej Agnieszki żony Stanisława Pastuszki na rzecz Józefa Rabackiego o bójce u Żyda Mośka z udziałem Sitarskiego, Sitarskiej i Macieja Pałki.",
     """[fol. 175r]
[...] że takowe rany widzieli: naprzód na głowie po lewej stronie wielką ranę krwawą długości na dwa palce, nad lewą brwią rana krwawa, oraz na ramieniu lewym bardzo zbite i spuchnięte, które to rany Jan Rycek zadał niewinnemu. De est conotat[um].

Actum Feria Sexta post Festum S. Matthaei prox[ima] Anno Dni 1682.
Testimonium ex parte Iosephi Rabacki.
Uczciwa Agnieszka żona Stanisława Pastuszki to pod sumieniem zeznała: stało się to w niedzielę pod wieczór u Żyda Mośka, gdzie byli Sitarski z żoną swoją i Maciej Pałka, a potem wyszli przed sień z krzykiem i szarpali Józefa Rabackiego za włosy, z czego wielki hałas powstał."""),

    (349, "fol. 175v (175v)", "1682",
     "Zeznania z instancji Pawła Chmarowica przeciw Maciejowi Peonikowi (Wawrzyniec Prokopek, Tomasz Mazurek) oraz dekret skazujący Peonika za zniesławienie; zeznanie Katarzyny Kułakówny na rzecz Rabackiego o zajściu u Sitarskiego i Mośka Żyda",
     "Paweł Chmarowic, Maciej Peonik [Pionik?], Wawrzyniec Prokopek, Tomasz Mazurek, Katarzyna Kułakówna [Kuliszówna?], Marcin Sitarski, Szymon Solecki, Mosiek (Żyd), Maciej Pałka, Józef Rabacki",
     "-",
     "Trzy wpisy na fol. 175v: 1) zeznania świadków (1. Wawrzyniec Prokopek człowiek sędziwy, 2. Tomasz Mazurek) na rzecz Pawła Chmarowica przeciw Maciejowi Peonikowi [Pionikowi?] o pasienie bydła i zniesławienie syna Chmarowica; 2) dekret w sprawie Chmarowica vs Peonika (przeprosiny w obecności 6 osób i zwrot kosztów); 3) zeznanie Katarzyny Kułakówny na rzecz Józefa Rabackiego o zajściu w domu Sitarskiego i u Mośka Żyda (ciąg dalszy na fol. 176r).",
     """[fol. 175v]
Testimonium ex parte Fmti Pauli Chmarowic Contra Mathiam Peonik [Pionik?].
1mus Testis: Uczciwy Wawrzyniec Prokopek człowiek sędziwy to zeznał: stało się to po Narodzeniu Panny Maryi Siewnej, iż Maciej Peonik zapędził bydło na łąkę Grochowską P. Chmarowica, skąd trawa była spasiona.
2dus Testis: Uczciwy Tomasz Mazurek to pod sumieniem zeznał, iż słyszał jak żona Peonika wyzywała syna P. Chmarowica od złodziei, wołając nań głośno przy sąsiadach.

Inter Fmtum Paulum Chmarowic Actorem et Hnstum Mathiam Peonik Citatum Decretum.
Ponieważ się pokazało z inkwizycyi, iż żona pozwanego syna Aktorowego publicznie zniesławiła, Sąd skazuje pozwanego aby w domu Aktora w obecności sześciu osób przeprosił go za zniewagę i wszelkie nakłady prawne oddał. Decretum ab utraque parte susceptum.

Relatio Catharinae Kułakówna [Kuliszówna?] ex parte Rabacki.
Katarzyna Kułakówna zeznała, iż w niedzielę po Nieszporach była w domu P. Sitarskiego, gdzie muzyka grała i ludzie się bawili, był też tam Szymon Solecki; potem poszli wszyscy do Mośka Żyda gdzie znowu przyszli Maciej Pałka i Józef Rabacki..."""),

    (350, "fol. 176r (176)", "1682",
     "Dokończenie zeznania Katarzyny Kułakówny; zeznania z instancji Sitarskiej (Mikołaj Chmielik, Jan Młynarczyk); skarga Marcina Sitarskiego z żoną przeciw Maciejowi Pałce i Józefowi Rabackiemu o pobicie i zniesławienie u Mośka Żyda",
     "Katarzyna Kułakówna, Maciej Pałka, Szymon Solecki, Marcin Sitarski, Marianna Sitarska, Mikołaj Chmielik, Jan Młynarczyk [Młynarz?], Józef Rabacki, Raimak [Rainak?], Mosiek (Żyd)",
     "-",
     "Wpisy na fol. 176r: 1) dokończenie zeznania Katarzyny Kułakówny (o czapce Soleckiego i Pałce); 2) zeznania świadków na rzecz Sitarskiej (1. Mikołaj Chmielik, 2. Jan Młynarczyk mieszczanin kraśnicki) o bójce u Mośka Żyda z udziałem Rabackiego i Raimaka; 3) początek skargi Marcina Sitarskiego z żoną przeciwko Maciejowi Pałce i Józefowi Rabackiemu o zniesławienie i pobicie u Mośka Żyda (ciąg dalszy na fol. 176v w Partii 15).",
     """[fol. 176r]
[...] y powiedział Rabacki że Pałka z Sitarskim i Szymonem Soleckim zrobili zamieszanie w domu Mośka Żyda, a Solecki wypadł bez czapki do sieni, gdzie był i Sitarski, więcej nie widziała.

Relatio ex parte Sitarska.
1mus Testis: Mikołaj Chmielik w niedzielę po Nieszporach był u Mośka Żyda koło północy, gdy stał się hałas przed sienią, gdzie widział jak Rabacki z Raimakiem [Rainakiem?] bili żonę Sitarskiego i wołali na nią nieuczciwymi słowy.

2da Relatio: Uczciwy Jan Młynarczyk [Młynarz?] mieszczanin kraśnicki pod sumieniem zeznał, iż zabawiając się u Mośka Żyda z sąsiadami słyszał krzyk w sieni i widział jak Rabacki z Raimakiem szarpali żonę Sitarskiego.

Inter Martinum Sitarski Actorem et Consortem eius Actores et Mathiam Pałka [et] Iosephum Rabacki Citatos.
Przedłożył Aktor skargę na pozwanych o ciężkie żony swojej zniesławienie i pobicie, gdy w niedzielę w gospodzie u Mośka Żyda z Maciejem Pałką, Józefem Rabackim i Raimakiem oraz Szymonem Soleckim przyszło do zwady, podczas której Sitarską poszarpano i potłuczono, powołując się na dekret sekwesteru urzędu wójtowskiego...""")
]

cat_map = {
    326: "Zeznania / Protestacja / Obdukcja",
    327: "Zeznania Świadków",
    328: "Taksa / Dekret Sądowy",
    329: "Zeznania / Protokół Wójt.-Ławn.",
    330: "Protestacja / Obdukcja Ran",
    331: "Protestacja / Zeznania Świadków",
    332: "Zeznania / Kontumacja",
    333: "Kontumacja / Manifestacja",
    334: "Limitatio Causarum / Wizja",
    335: "Wielki Sąd Gajony (Po Limitacji)",
    336: "Kontumacja / Submisja / Protestacja",
    337: "Areszt / Rezygnacja (Sprzedaż)",
    338: "Protokół Wójt.-Ławn. / Wizja",
    339: "Protestacja / Wielki Sąd Gajony",
    340: "Kontumacja / Zeznania / Protestacja",
    341: "Protestacja / Obdukcja / Dekret",
    342: "Zeznania Świadków",
    343: "Zeznania / Sprawa o Czapkę",
    344: "Dekret / Manifestacja (Czary)",
    345: "Dekret Sądowy (1682 r.)",
    346: "Dekret (Sprawa o Czapkę)",
    347: "Ugoda / Obdukcja Ran",
    348: "Obdukcja Ran / Zeznania",
    349: "Zeznania / Dekret Sądowy",
    350: "Zeznania / Skarga (1682 r.)"
}

for nr, pag, rok, opis, osoby, kwoty, uwagi, trans in raw_scans:
    main_data.append({
        "nr_skanu": nr,
        "strona_pagina": pag,
        "data_rok": rok,
        "kategoria": cat_map.get(nr, "Protokół Wójt.-Ławn."),
        "opis_pozycji": opis,
        "osoby_podmioty": osoby,
        "kwoty_miary": kwoty,
        "uwagi": uwagi,
        "transkrypcja": trans,
        "link_swa": LINK_SWA,
        "sygnatura": SYGN
    })

with open("main_data_j21_part14.json", "w", encoding="utf-8") as f:
    json.dump(main_data, f, ensure_ascii=False, indent=2)

print(f"Zapisano main_data_j21_part14.json: {len(main_data)} skanow.")
