# -*- coding: utf-8 -*-
import json

with open("main_data_j21_part17.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

assert len(main_data) == 425, f"Oczekiwano 425 skanow, jest {len(main_data)}"

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6989934"
SYGN = "35/40/0/1/21"

raw_scans = [
    (426, "fol. 214v (214v)", "1683",
     "Sobestian Balcerowic vs Jan Ryczkowski alias Jabłoński (plac pusty); przysięga Anny Zaydowej (28 złp); manifestacja Macieja Peonika; protestacja Zofii Kominkowicowej vs Marcin Sitarski o plac w mieście; Paweł Różyński vs młynarz Wojciech Łata; Wojciech Piasecki vs Jakub Lisek",
     "Sobestian Balcerowic [Balcerowski], Jan Ryczkowski [Ryckowski?] alias Jabłoński [?], Anna Zaydowa, Adam Złobek [?], Maciej Peonik, Zofia Kominkowicowa, Wojciech Kominkowic, Marcin Sitarski, Stanisław Pawłowic [?], Paweł Różyński [Roziński], Wojciech Lata [Łata] (młynarz), Wojciech Piasecki, Jakub Lisek",
     "28 złp",
     "Sześć wpisów na fol. 214v: 1) Sobestian Balcerowic vs Jan Ryczkowski alias Jabłoński [?] o plac pusty od kilkudziesięciu lat; 2) przysięga Anny Zaydowej w sprawie 28 złp; 3) nagłówek manifestacji Macieja Peonika (fracta); 4) protestacja Zofii żony Wojciecha Kominkowica przeciw Marcinowi Sitarskiemu o plac po bracie, na którym stoi kamienica Sitarskiego; 5) protestacja Pawła Różyńskiego przeciw młynarzowi Wojciechowi Łacie o owies; 6) sesja po Oculi 1683 r.: Wojciech Piasecki vs Jakub Lisek.",
     """[fol. 214v]
Inter Fm[atum] Sobestian[um] Balcerowic Actorem et Hnstum Ioannem Ryczkowski [Ryckowski?] alias Jabłoński [?].
Ponieważ to clare constat że ten plac pusty leżał od lat kilkudziesiąt i żadnego sukcesora do tego nie obierano, Sąd podaje go do miasta i do sądu wójtowskiego.

Iuramentum praestitit Hnsta Anna Zaydowa.
Na terminie dzisiejszym według dekretu wykonała przysięgę iż Adamowi Złobkowi [?] i sukcesorom jego niewinna złotych 28.

Manifestatio Hnsti Mathiae Peonik frat[ris] Mard[?] fracta. [nagłówek przekreślony]

Protestatur Hnsta Zophia Consors Hnsti Alberti Kominkowic Contra Hnstum Martinum Sitarski Civ[em] Crasn[icensem].
Uczciwa Zofia żona Wojciecha Kominkowica protestowała się przeciwko Marcinowi Sitarskiemu, iż nieprawnie przywłaszcza sobie plac w mieście leżący między miedzami z jednej strony jego samego, a z drugiej niegdy Stanisława Pawłowica [?], należący jej po bracie rodzonym.

Protestatur Hnstus Paulus Różyński [Roziński] Contra Albertum Łata [Lata] Molitor[em].
Protestował się o niedotrzymanie dekretu i niezapłacenie owsa.

Actum Feria 4ta post Dnicam Oculi Quadragesimalem [1683].
Inter Albertum Piasecki Act[orem] et Iacob[um] Lisek Citat[um].
Sąd niniejszy daje dylacyą do tygodnia na odpowiedź."""),

    (427, "fol. 215r (215)", "1683",
     "Zofia Kominkowicowa vs Marcin Sitarski o plac po Bełżeckim; submisja Mikołaja Macka alias Mularza i żony Marianny na 30 złp dla Wojciecha Tuszyńskiego (komplanacja rodzinna)",
     "Zofia Kominkowicowa, Wojciech Kominkowic, Szymon Solecki, Marcin Sitarski, Bełżecki [Bielski?] (zmarły), Mikołaj Macek alias Mularz, Marianna Mularzowa, Wojciech Tuszyński, Stanisław Grymuszka, Paweł Chmarowic, Paweł Klonowski, Jan Grymuza, Tomasz Pazikiewic, Wojciech Janaszkowic",
     "30 złp, 150 złp, 100 złp, 50 złp, 16 złp, 17 złp",
     "Dwa wpisy na fol. 215r: 1) sprawa Zofii Kominkowicowej (w asystencji Szymona Soleckiego) przeciw Marcinowi Sitarskiemu o plac w rynku po nieboszczyku Bełżeckim [Bielskim?] i jej bracie księdzu (nakaz stawienia ewiktorów); 2) submisja Mikołaja Macka alias Mularza i jego żony Marianny na 30 złp dla Wojciecha Tuszyńskiego zgodnie z komplanacją zawartą w obecności przyjaciół (Stanisława Grymuszki, Pawła Chmarowica, Pawła Klonowskiego, Jana Grymuzy, Tomasza Pazikiewica, Wojciecha Janaszkowica i pisarza miejskiego), rozliczającą zapisy po matce (150 złp na kamienicy, 100 złp na placu, 50 złp konwentowi).",
     """[fol. 215r]
Inter Hnstam Zophiam Kominkowicowa Consor[tem] Alberti Kominkowic Act[ricem] et Martinum Sitarski Citat[um].
Przedłożyła skargę Aktorka z asystencyą Szymona Soleckiego na pozwanego o plac w rynku pozostały po nieboszczyku Bełżeckim [Bielskim?] i bracie jej rodzonym księdzu; Sąd nakazuje Aktorke aby na blisko przyszłą sesyą stawiła ewiktorów.

Submissio Nicolai Macek alias Mularz et Marianna Consortes eius ratione certi Debiti Floren[orum] 30 Alberto Tuszyński recognoverunt.
Przed Urzędem i Aktami wójtowskimi stanąwszy uczciwy Mikołaj Macek alias Mularz z żoną swoją Maryną według komplanacyi przyjacielskiej zawartej z Wojciechem Tuszyńskim w obecności przyjaciół (Stanisława Grymuszki, Pawła Chmarowica, Pawła Klonowskiego, Jana Grymuzy, Tomasza Pazikiewica, Wojciecha Janaszkowica y Pisarza Miejskiego): z sum po matce (150 złp na kamienicy, 100 złp na placu, 50 złp konwentowi kraśnickiemu, 16 złp za krowę, 17 złp na pogrzeb) submitują się oddać Wojciechowowi Tuszyńskiemu złotych trzydzieści (30 złp)."""),

    (428, "fol. 215v (215v)", "1683",
     "Protestacja Bartłomieja Grudniewica vs Stanisław Cieszkowic; protestacja Jana Grudniewica vs Maciej Pielaszkiewicz (sprawa długu w Tarnogrodzie); sesja po Laetare 1683 r.: Winiarkowicowa vs Wojciech Kanaszkowic; Grudzień vs Cieszkowic; kontumacja Stanisława Kauberskiego (11 złp 24 gr)",
     "Bartłomiej Grudniewic, Stanisław Cieszkowic, Jan Grudniewic, Maciej Pielaszkiewicz, Furman z Tarnogrodu, Maciej Dankiewic, Alchomona [?] Winiarkowicowa, Wojciech Kanaszkowic, Stanisław Kauberski [Kaubecki?], Wigdor (Żyd), Jan Srebrnicki (woźny)",
     "8 złp 20 gr, 11 złp 24 gr",
     "Pięć wpisów na fol. 215v: 1) protestacja Bartłomieja Grudniewica przeciw Stanisławowi Cieszkowicowi o zniewagi ('złodziej, rozbójnik, cygan'); 2) protestacja Jana Grudniewica przeciw Maciejowi Pielaszkiewiczowi o namowę do dochodzenia długu w Tarnogrodzie od Furmana i niesłuszne uwięzienie; 3) sesja w piątek po Laetare 1683 r. (2 kwietnia): Winiarkowicowa vs Wojciech Kanaszkowic (8 złp 20 gr); 4) Bartłomiej Grudzień vs Stanisław Cieszkowic; 5) kontumacja Stanisława Kauberskiego [Kaubeckiego?] z instancji Żyda Wigdora o 11 złp 24 gr (relacja woźnego Jana Srebrnickiego).",
     """[fol. 215v]
Protestatur Hnstus Bartholomaeus Grudniewic Contra Stanislaum Cieszkowic.
Bartłomiej Grudniewic mieszczanin kraśnicki protestował się przeciwko Stanisławowi Cieszkowicowi o znieważenie go w gospodzie i na ulicy słowami: złodziej, rozbójnik, cygan.

Protestatur Ioannes Grudniewic Contra Mathiam Pielaszkiewic.
Protestował się Jan Grudniewic przeciwko Maciejowi Pielaszkiewiczowi o to, iż namówił go do dochodzenia długu od Furmana w Tarnogrodzie (Macieja Dankiewica) i dał mu konia na drogę, a potem go niewinnie dogonił i wsadził do więzienia.

Actum Feria Sexta post Dnicam Laetare [1683].
Inter Fam[atam] Alchomonam [?] Winiarkowicowa Actricem Viduam et Fam[atum] Albertum Kanaszkowic Citat[um].
Sąd nakazuje pozwanemu oddać złotych 8 i groszy 20 do przyszłej kwarty.

Inter Bartholomaeum Grudzień Actorem et Stanislaum Cieszkowic Citat[um].
Skarga o zniewagę i wyzywanie w gospodzie.

Contumax Hnstus Stanislaus Kauberski [Kaubecki?] Ex Instantia Perfidi Iudaei Wigdor.
Jan Srebrnicki sługa wójtowski zeznał, iż pozwał Stanisława Kauberskiego o złotych jedenaście gr 24 (11 złp 24 gr); zapisano kontumacyą."""),

    (429, "fol. 216r (216)", "1683",
     "Szymon Solecki vs Marcin Sitarski o plac kamienicy; submisje Tomasza Pazikiewica i ławnika Jana Grymuzy (wyderkaf szpitalny); zeznania z instancji Jadwigi Dańkowej o braciach Szafrankach z Modliborzyc (Marcin Starybrat, Kasper Swietec, Tomasz Jajczyk); prowizor szpitala vs T. Kłopotek i St. Cwieczek (14 złp)",
     "Szymon Solecki, Marcin Sitarski, Tomasz Pazikiewic, Jan Grymuza (ławnik), Jadwiga Dańkowa [Deukowa?], Marcin Starybrat [Starobrat], Tomasz Szafranek (zmarły), Maciej Szafranek, Kasper Swietec [Swietek], Tomasz Jajczyk, prowizor szpitala, Tomasz Kłopotek, Stefan Cwieczek",
     "15 złp, 14 złp",
     "Sześć wpisów na fol. 216r: 1) Szymon Solecki w imieniu rodzica przeciw Marcinowi Sitarskiemu o plac z kamienicą (termin zawity na poniedziałek); 2) submisja Tomasza Pazikiewica na oddanie wyderkafu szpitalowi; 3) submisja ławnika Jana Grymuzy na oddanie wyderkafu; 4) trzy zeznania z instancji Jadwigi Dańkowej [Deukowej?] (1. Marcin Starybrat, 2. Kasper Swietec, 3. Tomasz Jajczyk) o braciach Tomaszu i Macieju Szafrankach rodem z Modliborzyc i spłacie 15 złp ze stodoły; 5) prowizor szpitala vs Tomasz Kłopotek i Stefan Cwieczek (14 złp).",
     """[fol. 216r]
Inter Simonem Solecki nomine Parentis sui Actorem et Martinum Sitarski Citatum.
W sprawie o plac z kamienicą Sąd wyznacza termin zawity na przyszły poniedziałek.

Submissio Thomae Pazikiewic.
Tomasz Pazikiewic submituje się oddać wyderkaf szpitalowi św. Ducha we środę bliską bez żadnych pozwów.

Submissio Fmti Ioannis Grymuza Scab[ini] Iur[ati] Crasn[icensis].
Submituje się oddać wyderkaf na przyszłą niedzielę.

Relatio ex Instantia Hedvigis Dańkowa [Deukowa?].
1. Uczciwy Marcin Starybrat zeznał co słyszał od szwagra swego Tomasza Szafranka, że Maciejowi Szafrankowi spłacił ze stodoły złotych 15, i że bracia Tomasz i Maciej w Modliborzycach się rodzili z jednej matki.
2dus Testis: Uczciwy Kasper Swietec zeznał zgodnie z Starybratem o braciach Szafrankach z Modliborzyc i 15 złp.
3tius Testis: Uczciwy Tomasz Jajczyk potwierdził zeznanie o 15 złp i krowie.

Inter Provisorem Hospitalis Actorem et Thomam Kłopotek Citatum.
Pozwany submituje się oddać 14 złp; także Stefan Cwieczek o złotych 14."""),

    (430, "fol. 216v (216v)", "1683",
     "Sesja 5 kwietnia 1683 r.: Żyd Wigdor vs Stanisław Kaczorowski; Szymon Solecki vs Marcin Sitarski; Wojciech Chudzik vs Jan Rycek kowal; wyrok Bartłomiej Grudzień vs Stanisław Cieszkowic; sesja 7 kwietnia 1683 r.: relacja ławnika Sobestiana Balcerowica o zelżeniu go przez M. Sitarskiego",
     "Wigdor (Żyd), Stanisław Kaczorowski, Szymon Solecki, Marcin Sitarski, Wojciech Chudzik, Jan Rycek (kowal), Bartłomiej Grudzień, Stanisław Cieszkowic, Sobestian Balcerowic [Balcerowski] (ławnik)",
     "1 złp, 15 gr",
     "Pięć wpisów na fol. 216v: 1) sesja w poniedziałek po Niedzieli Męki Pańskiej 1683 r. (5 kwietnia): Żyd Wigdor vs Stanisław Kaczorowski o wykup zastawu; 2) Szymon Solecki vs Marcin Sitarski (dylacja na ewiktorów); 3) Wojciech Chudzik vs Jan Rycek kowal o 1 złp i pobicie w ogrodzie (zgoda i 15 gr); 4) wyrok skazujący Stanisława Cieszkowica w sprawie zniewagi Bartłomieja Grudnia; 5) sesja w środę 7 kwietnia 1683 r.: relacja ławnika Sobestiana Balcerowica o tym jak Marcin Sitarski zelżył go i Szymona Soleckiego słowami przy wręczaniu wezwania.",
     """[fol. 216v]
Actum Feria 2da post Dnicam Passionis [1683].
Inter Perfidum Iudaeum Wigdor Actorem et Stanislaum Kaczorowski Citatum.
W sprawie o niewykupienie zastawu Sąd nakazuje wykup w terminie prawnym.

Inter Simonem Solecki Nomine Parentis sui Actorem et Martinum Sitarski Citatum.
Dana dylacya do środy na okazanie ewiktorów.

Inter Albertum Chudzik Actorem et Ioannem Rycek Fabr[um] Citat[um].
W sprawie o jeden złoty i pobicie w ogrodzie, strony skłoniły się do zgody i pozwany ma dodać gr 15.

Inter Hnstum Bartholomaeum Grudzień Actorem et Stanislaum Cieszkowic Citat[um] Decretum.
Ponieważ pozwany nie stawił świadków na odwód i prosił o ułaskawienie w sprawie zniewagi, Sąd skazuje go na karę do woli Aktora.

Actum Feria 4ta post Dnicam Passionis [1683].
Relatio Dni Sobestiani Balcerowic Scab[ini] Iur[ati] Crasn[icensis] Ex Instantia Hnsti Simonis Solecki.
Ławnik Sobestian Balcerowic zeznał, iż wysłany z delegacyi wójta z Szymonem Soleckim do P. Marcina Sitarskiego w sprawie ewiktorów, spotkał się z zelżywymi słowami Sitarskiego wobec siebie i Soleckiego."""),

    (431, "fol. 217r (217)", "1683",
     "Relacja woźnego Jana Srebrnickiego o areszcie na placu Bełżyckim; Bartłomiej Grudniewic vs Stanisław Cieszkowic; wyrok Elżbieta Majowska i Stanisław Dębik vs Maciej Mroczek Szafranek; Zofia Kominkowicowa vs Marcin Sitarski; Jan Kielianek vs Grzegorz Siadzik (100 złp)",
     "Jan Srebrnicki (woźny), Bartłomiej Grudniewic, Stanisław Cieszkowic, Elżbieta Majowska, Wojciech Majowski, Stanisław Dębik, Jadwiga Dębikowa, Maciej Szafranek alias Mroczek, Tomasz Szafranek (zmarły), Zofia Kominkowicowa, Marcin Sitarski, Jan Kielianek, Katarzyna Kieliankowa, Grzegorz Siadzik, Jan Potok [?] (zmarły), Marcin Stadnicki, Tomasz Jajczyk, Wawrzyniec Szafranek",
     "8 złp, 100 złp",
     "Pięć wpisów na fol. 217r: 1) relacja woźnego Jana Srebrnickiego o położeniu aresztu z instancji konwentu na ogrodzie i placu Bełżyckim; 2) Bartłomiej Grudniewic vs Stanisław Cieszkowic (termin zawity); 3) dekret w sprawie Elżbiety Majowskiej i Stanisława Dębika przeciw Maciejowi Szafrankowi alias Mroczkowi o podział kwatery roli po Tomaszu Szafranku (8 złp kosztów); 4) Zofia Kominkowicowa vs Marcin Sitarski (dylacja na ewiktorów); 5) Jan i Katarzyna Kieliankowie vs Grzegorz Siadzik o szacunek ćwierci roli (100 złp, świadkowie M. Stadnicki, T. Jajczyk, W. Szafranek; dok. na fol. 217v).",
     """[fol. 217r]
Relatio Bedelli Ioannis Srebrnicki.
Z instancyi Konwentu Kraśnickiego położył areszt na ogrodzie i placu nazwanym Bełżycki, aby go nie siać i płotu nie rozbierać.

Inter Bartholomaeum Grudniewic Actorem et Stanislaum Cieszkowic Citatum.
Sąd wyznacza termin zawity obydwóm stronom.

Inter Elisabetham Maiowska Consort[em] Alberti Maiowski et Stanislaum Dębik et Hedvigim Consort[em] eius et Mathiam Mroczek [Szafranek] Citat[um].
Sąd uznaje iż kwaterę roli po niegd. Tomaszu Szafranku należy podzielić między dzieci Elżbietę Majowską i Macieja Szafranka, a Dębikowi oddać zł 8 kosztów.

Inter Hnstam Zophiam Kominkowicowa Actorem et Dnum Martinum Sitarski Citatum.
Dana dylacya pozwanemu na stawienie ewiktorów.

Inter Ioannem Kielianek et Cathar[inam] Coniug[es] Actores et Gregorium Siadzik et Consort[em] eius Citatos.
W sprawie szacunku ćwierci roli po niegd. Janie Potoku [?] oszacowanej w r. 1679 przez Marcina Stadnickiego, Tomasza Jajczyka i Wawrzyńca Szafranka na złotych 100..."""),

    (432, "fol. 217v (217v)", "1683",
     "Dokończenie wyroku Jan Kielianek vs Grzegorz Siadzik (20 złp 5 gr i 12 złp na kościół); pełnomocnictwo Marianny Smolówny [Kowalikówny] dla Tomasza Jajczyka przeciw Andrzejowi Kowalikowi; relacja Jana Koczuły z Budzynia; sesja 9 kwietnia 1683 r.: Piasecki vs Lisek",
     "Jan Kielianek, Grzegorz Siadzik, Marianna Kowalikówna [Smolówna], Tomasz Jajczyk (pełnomocnik), Andrzej Kowalik, Grzegorz Kowalik (zmarły), Jan Koczuła (z Budzynia), Wojciech Kowalik, Wojciech Piasecki, Jakub Lisek",
     "20 złp 5 gr, 12 złp, 15–20 złp",
     "Pięć wpisów na fol. 217v: 1) dokończenie dekretu Jan Kielianek vs Grzegorz Siadzik (nakaz zapłaty 20 złp 5 gr oraz 12 złp czynszowych na kościół); 2) udzielenie pełnomocnictwa przez Mariannę Smolównę [Kowalikównę] Tomaszowi Jajczykowi przeciw stryjowi Andrzejowi Kowalikowi; 3) Tomasz Jajczyk vs Andrzej Kowalik; 4) relacja pracowitego Jana Koczuły ze wsi Budzyń o kupnie kwatery roli przez Wojciecha Kowalika od brata Grzegorza za 15 lub 20 złp; 5) sesja w piątek przed Niedzielą Palmową 1683 r. (9 kwietnia): zgoda Wojciecha Piaseckiego i Jakuba Liska.",
     """[fol. 217v]
[...] Sąd nakazuje Grzegorzowi Siadzikowi zapłacić Kieliankowi złotych dwadzieścia i groszy pięć (20 złp 5 gr) oraz złotych dwanaście (12 złp) na kościół.

Hnsta Marianna Smolówna [Kowalikówna] Plenipotent[iam] confert Hnsto Thomae Jajczyk.
Uczciwa Maryna Smolówna [Kowalikówna] daje pełnomocnictwo Tomaszowi Jajczykowi w sprawie o kwaterę roli po Grzegorzu Kowaliku przeciwko Andrzejowi Kowalikowi.

Inter Thomam Jajczyk Plenipotent[em] Marinae Kowalikówna Act[orem] et Andream Kowalik Citat[um].
Odesłanie sprawy do piątkowej sesyi na znalezienie zapisów w aktach.

Relatio Ioannis Koczuła de Villa Budzyń.
Pracowity Jan Koczuła ze wsi Budzynia zeznał, iż Wojciech Kowalik ojciec Andrzeja Kowalika kupił od brata swego Grzegorza kwaterę roli za złotych 15 albo 20.

Actum Feria Sexta ante Dnicam Palmarum [1683].
Inter Albertum Piasecki Actorem et Iacobum Lisek Citatum.
Strony zgadzają się na komplanacyą przyjacielską co do nakładów."""),

    (433, "fol. 218r (218)", "1683",
     "Ustąpienie placu na 100 złp przez Konwent Kraśnicki Kanoników Regularnych Laterańskich Szymonowi Soleckiemu; kwitacja Wojciecha Tuszyńskiego dla Mikołaja Mularza i jego żony Marianny z sumy 60 złp",
     "Konwent Kraśnicki Kanoników Regularnych, Szymon Solecki, Wojciech Tuszyński, Mikołaj Tuszyński (zmarły ojciec), Anna Tuszyńska (zmarła matka), Mikołaj Mularz [Macek], Marianna Mularzowa",
     "100 złp, 60 złp",
     "Dwa wpisy na fol. 218r: 1) Konwent Kraśnicki Kanoników Regularnych Laterańskich ustępuje plac obciążony sumą 100 złp Szymonowi Soleckiemu i jego sukcesorom; 2) kwitacja Wojciecha Tuszyńskiego (syna niegd. Mikołaja Tuszyńskiego i Anny) dla Mikołaja Mularza i jego żony Marianny z sumy 60 złp wypłaconej według testamentu matki i komplanacji.",
     """[fol. 218r]
Conventus Crasnicensis Canonicorum Regularium Lateran[ensium] cedit Aream a Summa Principali Floren[orum] Polonical[ium] centum sibi obligat[am] Hnsto Simoni Solecki eiusq[ue] Successoribus.

Quietatio Albertus Tuszyński Hnstum Nicolaum Mularz et Mariannam Consortem eius de Summa Floren[orum] Polon[icalium] 60.
Przed Urzędem i Aktami niniejszymi stanąwszy oblicznie uczciwy Wojciech Tuszyński niegdy Mikołaja Tuszyńskiego i Anny małżonków syn, kwituje uczciwych Mikołaja Mularza i Mariannę małżonkę jego z sumy złotych polskich sześćdziesiąt (60 złp) według testamentu zmarłej matki i komplanacyi przyjacielskiej, odstępując od wszelkich roszczeń do domu i dóbr Mularza."""),

    (434, "fol. 218v (218v)", "1683",
     "Tomasz Jajczyk (pełnomocnik Maryny Smolówny) vs Andrzej Kowalik; Stanisław Siadzik vs Andrzej Jasiewic; Maciej Szafranek vs Stanisław Siadzik; Adam Złobek vs Krzysztof Przyłuba; Bartłomiej Grudniewic vs Stanisław Cieszkowic (przysięga po Niedzieli Przewodniej)",
     "Tomasz Jajczyk, Marianna Kowalikówna [Smolówna], Andrzej Kowalik, Stanisław Siadzik, Andrzej Jasiewic [Jasiowic?], Maciej Szafranek, Adam Złobek [Złebik], Krzysztof Przyłuba [Przybył?], Bartłomiej Grudniewic, Stanisław Cieszkowic",
     "-",
     "Pięć wpisów na fol. 218v: 1) Tomasz Jajczyk (pełnomocnik Maryny Smolówny/Smółkówny) vs Andrzej Kowalik (dylacja na 4 niedziele); 2) Stanisław Siadzik vs Andrzej Jasiewic [Jasiowic?] o przesiedzenie kwatery roli; 3) Maciej Szafranek vs Stanisław Siadzik; 4) Adam Złobek vs Krzysztof Przyłuba (opiekun Kudrelików); 5) Bartłomiej Grudniewic vs Stanisław Cieszkowic (nakaz przysięgi po Niedzieli Przewodniej).",
     """[fol. 218v]
Inter Thomam Jajczyk Plenipotentem Marinae Smolówny [Smółkówny] et Andream Kowalik Citat[um].
W sprawie o kwaterę roli po Grzegorzu Kowaliku pozwany twierdzi iż ojciec jego dzierżył lat 19; sąd daje dylacyą do czterech niedziel.

Inter Stanislaum Siadzik Actorem et Andream Jasiewic [Jasiowic?] Citatum.
W sprawie o przesiedzenie kwatery roli dylacya do czterech niedziel na okazanie zapisu kupna.

Inter Mathiam Szafranek Actorem et Stanislaum Siadzik Citatum.
Sprawa o nieodbieranie pieniędzy według dekretu odesłana do przyszłego terminu.

Inter Adamum Złobek [Złebik] Actorem et Christophorum Przybył [Przyłubę] Tutorem Kudrelików.
Dylacya do bytności sukcesorów Kudrelików.

Inter Bartholomaeum Grudniewic Actorem et Stanislaum Cieszkowic Citatum.
W sprawie o kondemnatę i inkwizycyą, Sąd nakazuje pozwanemu złożyć przysięgę na przyszłym sądzie po Niedzieli Przewodniej."""),

    (435, "fol. 219r (219)", "1683",
     "Limitatio Causarum z okazji Świąt Wielkanocnych 1683 r. z mandatu wójta Walentego Janaszkowica do środy po Niedzieli Przewodniej (28 kwietnia 1683 r.)",
     "Walenty Janaszkowic (wójt)",
     "-",
     "Wpis limitacji wielkanocnej na fol. 219r (brak klatki fol. 219v między #435 a #436): zawieszenie spraw sądowych z rozkazania wójta Walentego Janaszkowica na Święta Wielkanocne 1683 r. aż do środy po Niedzieli Przewodniej (28 kwietnia 1683 r.).",
     """[fol. 219r]
Limitatio Causarum ex Mandato Famati Dni Valentini Janaszkowic Advocati et Iudicis Ordinarii Crasn[icensis] ob Imminentia Festa Sollennia Paschalia Usque ad Feriam 4tam post Dnicam Conductus proxime venturam in Anno Dni 1683."""),

    (436, "fol. 220r (220) [brak klatki fol. 219v]", "1683",
     "Dokończenie zapisu dla Piotrowczyka; sesja 24 [3?] maja 1683 r.: wyrok kontumacyjny Szymon Solecki vs dawny rajca Marcin Sitarski o plac (ogłoszenie infamii); sesja 4 czerwca 1683 r.: kwitacja Marianny Smokówny [Kowalikówny] dla stryja Andrzeja Kowalika",
     "Piotrowczyk, Szymon Solecki, Marcin Sitarski (dawny rajca), Marianna Kowalikówna [Smokówna], Tomasz Jajczyk (opiekun), Andrzej Kowalik",
     "-",
     "Trzy wpisy na fol. 220r (brak klatki fol. 219v): 1) dokończenie zapisu dla Piotrowczyka przez opiekunów; 2) sesja w poniedziałek po Niedzieli Krzyżowej 1683 r. (24 [3?] maja): wyrok kontumacyjny wójta w sprawie Szymona Soleckiego przeciw dawnemu rajcy Marcinowi Sitarskiemu o plac (Sitarski przegrywa sprawę i zostaje ogłoszony infamisem); 3) sesja 4 czerwca 1683 r. (piątek przed Zielonymi Świątkami): kwitacja Marianny Smokówny [Kowalikówny] w asystencji opiekuna Tomasza Jajczyka dla stryja Andrzeja Kowalika (dok. na fol. 220v).",
     """[fol. 220r]
[...] iż będzie chciał mieć sumy pomienionej pełen odkup, z którego targu strony obiedwie z opiekunami Piotrowczykowi zapis zeznać powinny.

Actum Feria Secunda post Dnicam Rogationum Die 3tia [24tia] May Ao Dni 1683.
Decretum Lucsubitionis ratione Areae inter Simonem Solecki Actorem et Martinum Sitarski Citatum.
Ad instantiam Hnsti Simonis Solecki Actoris, Famatus Martinus Sitarski Consul Antiquus Crasnicensis citatus non comparuit; proinde in causa succubuit, aream per citatum possessam ad Actorem adiudicavit et ipsum infamem declaravit.

Actum Feria Sexta ante Festum Pentecostes prox[ima] d. 4ta Iunii Ao Dni 1683.
Quietat Marianna Smokówna [Kowalikówna] cum assistentia Thomae Jajczyk Tutoris Andream Kowalik Patruum suum..."""),

    (437, "fol. 220v (220v)", "1683",
     "Dokończenie kwitacji Marianny Smokówny [Kowalikówny] dla stryja Andrzeja Kowalika z sumy 6 złp za połowę kwatery roli; sesja 11 czerwca 1683 r. przed połączonym sądem: Monika Kościerzanka (żona Macieja Lubowieckiego z Lublina) przez pełnomocnika Wojciecha Dziewanowskiego vs Marcin Sitarski",
     "Marianna Kowalikówna [Smokówna], Andrzej Kowalik, Monika Kościerzanka, Maciej Luboniecki [Lubowiecki] (szewc z Lublina), Wojciech Dziewanowski (pełnomocnik), Marcin Sitarski (dawny rajca)",
     "6 złp",
     "Dwa wpisy na fol. 220v: 1) dokończenie kwitacji Marianny Smokówny [Kowalikówny] dla stryja Andrzeja Kowalika z sumy 6 złp za połowę kwatery roli po ojcu (według dekretu z maja 1683 r.); 2) sesja połączonego urzędu wójtowsko-ławniczo-radzieckiego w piątek przed Trójcą Św. 1683 r. (11 czerwca): skarga Moniki Kościerzanki (żony szewca lubelskiego Macieja Lubowieckiego) przez pełnomocnika Wojciecha Dziewanowskiego przeciw dawnemu rajcy Marcinowi Sitarskiemu (dok. na fol. 221r–222r).",
     """[fol. 220v]
[...] recognovit Honestum Andream Kowalik Anteoppidanum Crasnicensem Patruum suum de Summa Florenorum Sex Polonicalium [6 złp] pro media quarta parte lanei ex successione parentis sui, de decreto Feria 4ta ante Dnicam Iubilate prox[ima] Die 2da May [1683].

Actum coram Composito Officio Advocatiali subinde Scabinali et Consulari Crasnicensi Feria Sexta ante Festum SSmae et Individuae Trinitatis prox[ima] Die 11ma Iunii Ao Dni 1683.
Monica Kościerzanka Actrix contra Fam[atum] Martinum Sitarski Citatum.
In termino hodierno ex dilatione... Honesta Monica Kościerzanka Famati Matthiae Lubowiecki [Luboniecki] Sutoris Civis Lublinensis Consors legitima per Famatum Albertum Dziewanowski Plenipotentem suum agens petit contra Famatum Martinum Sitarski Consulem Antiquum Crasnicensem..."""),

    (438, "fol. 221r (221)", "1683",
     "Ciąg dalszy procesu Moniki Kościerzanki (Lubowieckiej) przeciw Marcinowi Sitarskiemu przed połączonym sądem: odpowiedź Sitarskiego w sprawie 40 złp i rozliczeń z Dzierżkiem oraz replika pełnomocnika",
     "Monika Kościerzanka, Marcin Sitarski, Wojciech Dziewanowski (pełnomocnik), Dzierżek",
     "40 złp, 20 złp",
     "Dalszy ciąg sporu na fol. 221r: Marcin Sitarski broni się po polsku, że aktorka przyznała odbiór 20 złp od Dzierżka, a nie od niego, i protestuje przeciw ciąganiu go z Lublina; pełnomocnik Wojciech Dziewanowski replikuje na podstawie ksiąg miejskich, że Sitarski odebrał 40 złp i kwitował Dzierżka, a aktorce oddał tylko 20 złp; sąd przystępuje do wydania wyroku (dok. na fol. 221v–222r).",
     """[fol. 221r]
Ex adverso Citatus respondendo intulit że lubo mi Plenipotent Actrix zleca do zeznania zapisu Dzierżkowi na pomienioną sumę, jednakem sumy nie odbierał od mego ojca [?] złotych czterdziestu; a że Actrix przyznawa że odebrała złotych dwadzieścia, to z drugiej musiała odebrać albo też musi wiedzieć gdzie się podziały...

In oppositum Plenipotens Actricis replicando intulit że to constat ex Inscriptione officiosa że Citatus odebrał złotych czterdzieści i Dzierżka tanquam Emptorem quitował, a Actrici tylko złotych dwadzieścia oddał, zaczem ostatek sumy odebrać musiał.

Officium itaque Advocatiale et Scabinale Crasnicense partium ambarum controversiis auditis et intellectis..."""),

    (439, "fol. 221v (221v)", "1683",
     "Dekret połączonego sądu w sprawie Moniki Kościerzanki vs Marcin Sitarski (100 złp po Pawle Dzierżku): nakaz przysięgi Moniki na krucyfiksem co do odebrania tylko 20 złp z 40 złp oraz odesłanie co do 60 złp do sukcesorów Piotra Dzierżka",
     "Monika Kościerzanka, Marcin Sitarski, Paweł Dzierżek (zmarły), Piotr Dzierżek (zmarły), Jan Sitarski",
     "100 złp, 40 złp, 20 złp, 60 złp",
     "Sentencja dekretu na fol. 221v: sąd wójtowsko-ławniczy ustala, że Paweł Dzierżek kupił dom i plac za 100 złp, z czego 40 złp odebrał Marcin Sitarski; sąd nakazuje Monice Kościerzance złożyć przysięgę na kolanach przed krucyfiksem (w rocie po polsku), że od Sitarskiego otrzymała tylko 20 złp, po czym Sitarski musi oddać brakujące 20 złp; w sprawie reszty 60 złp sąd odsyła do sukcesorów Piotra Dzierżka (dok. na fol. 222r).",
     """[fol. 221v]
[...] habita Inscriptione venditionem super Domo Actricis desolata et Area Famato olim Paulo Dzierżek pro Summa Florenorum centum Polonicalium [100 złp], ad rationem Florenorum quadraginta [40 złp] peregit. Proinde Actricem ad comprobandum Iuramentum super Imagine Crucifixi Domini flexis genibus in eam Iuramenti Rotham: Iżem ja tylko złotych dwadzieścia od Pana Sitarskiego a nie czterdzieści ad rationem tych sta ze przedaży gruntu mego przychodzących od brata, drugich zaś dwadzieścia ani od niego ani od nieboszczyka Dzierżka y sukcesorów jego nie odbierała... Quo Iuramento praestito Citatus ad restitutionem aliorum viginti Florenorum [20 złp] in instanti debere teneri adinvenit; quantum autem attinet aliam residuitatem Summae Florenorum sexaginta [60 złp]..."""),

    (440, "fol. 222r (222)", "1684 [1683?]",
     "Dokończenie dekretu Kościerzanki; sesja 2 czerwca 1684 [1683?] r. (piątek w oktawie Bożego Ciała): stawienie się Moniki Kościerzanki z mężem Maciejem Lubowieckim do złożenia przysięgi przed sądem",
     "Monika Kościerzanka, Piotr Dzierżek (zmarły), Maciej Luboniecki [Lubowiecki] (szewc z Lublina)",
     "-",
     "Dwa wpisy na fol. 222r: 1) dokończenie dekretu w sprawie Moniki Kościerzanki (klauzula o 25 latach milczenia i 12 tygodniach na porozumienie z sukcesorami Piotra Dzierżka); 2) sesja w piątek po Bożym Ciele w oktawie, 2 czerwca 1684 r. [Ao Dni 1684 — możliwa późniejsza dopiska na wolnej karcie lub pomyłka roku zamiast 1683]: stawienie się Moniki Kościerzanki żony lubelskiego szewca Macieja Lubowieckiego do złożenia przysięgi (dok. na fol. 222v).",
     """[fol. 222r]
[...] residuitatem Summae eiusmodi a Famato olim Petro Dzierżek... per summam negligentiam viginti quinque Annis ea in causa siluit; nihilominus causa Actricis cum Citato ad duodecim septimanas iuris agendo esse debere adinvenit...

Actum Feria Sexta postridie Festi SSmi Corporis Christi sub Octava eiusdem Iunii Ao Dni 1684 [1683?].
In Termino hodierno praestandi Iuramenti legitime ad praesens iudicante Honesta Monica Famati Matthiae Lubowiecki [Luboniecki] Sutoris Civis Lublinensis Consors..."""),

    (441, "fol. 222v (222v)", "1684 [1683?]",
     "Złożenie przysięgi przed krucyfiksem przez Monikę Kościerzankę (z mężem Maciejem Lubowieckim i pełnomocnikiem Wojciechem Dziewanowskim), wypłata 20 złp przez Marcina Sitarskiego i kwitacja z całej sumy 40 złp",
     "Monika Kościerzanka, Maciej Luboniecki [Lubowiecki], Wojciech Dziewanowski (pełnomocnik), Marcin Sitarski",
     "20 złp, 40 złp, 60 złp",
     "Dokończenie aktu przysięgi i kwitacji na fol. 222v: Monika Kościerzanka w asystencji męża Macieja Lubowieckiego i pełnomocnika Wojciecha Dziewanowskiego złożyła na kolanach przed krucyfiksem przysięgę przeciw dawnemu rajcy Marcinowi Sitarskiemu, który natychmiast wypłacił jej zasądzone 20 złp; następnie aktorka pokwitowała Sitarskiego z łącznej sumy 40 złp, zachowując roszczenie do reszty 60 złp.",
     """[fol. 222v]
[...] dicti Mariti sui et Famati Alberti Dziewanowski Plenipotentis sui agens, praestitit Iuramentum in causa per se Actricem Famato Martino Sitarski Antiquo Consuli Crasnicensi intentata, flexis genibus et appositis manus dextrae super Imagine Crucifixi Christi Domini digitis.
Post quod quidem Iuramentum Citatus Summam Florenorum Viginti Polonicalium [20 złp] adiudicatam officiose Actrici reposuit; qua quidem Summa percepta de binis Summis totam Summam Florenorum Quadraginta [40 złp] realiter numeratis quietavit, salvis residuis Florenis Sexaginta [60 złp]."""),

    (442, "fol. 223r (223)", "1683",
     "Sesja 21 czerwca 1683 r. (w oktawie Bożego Ciała): skasowanie procesu kontumacyjnego i infamii Marcina Sitarskiego w sporze z Szymonem Soleckim o plac po Bełżeckim (brak pełnomocnictwa matki)",
     "Marcin Sitarski (dawny rajca), Szymon Solecki, Bełżecki (zmarły)",
     "-",
     "Wpis z 21 czerwca 1683 r. (fol. 223r): przed sądem staje dawny rajca Marcin Sitarski i żąda skasowania wyroku kontumacyjnego z maja 1683 r. (#436), w którym Szymon Solecki wygrał plac po niegd. Bełżeckim i doprowadził do ogłoszenia go infamisem; sąd kasuje proces kontumacyjny z powodu braku pełnomocnictwa matki Soleckiego (dok. na fol. 223v).",
     """[fol. 223r]
Actum Feria Secunda infra Octavas SSmi Corporis Christi Die 21 Iunii Ao Dni 1683.
Simon Solecki Actor contra Martinum Sitarski Citatum.
In Termino hodierno cassandi Processus Contumacialis ex citatione legitima ad praesens iudicante Famatus Martinus Sitarski Consul Antiquus Crasnicensis... proponit przeciw Szymonowi Soleckiemu o plac nieboszczyka sławetnego Bełżeckiego.
Officium auditis partium controversiis, ex quo Simon Solecki non habita Plenipotentia a Matre sua processum contumacialem perduxit, eiusmodi processum cassavit, nihilominus si originalis Actor..."""),

    (443, "fol. 223v (223v)", "1683",
     "Dokończenie dekretu Solecki vs Sitarski; sukcesorowie Wojciecha Sówki (Paweł Sówka i Maryna z opiekunem Tomaszem Jajczykiem) vs Stanisław Kowalik o ogród zastawiony w 6 złp i wypasienie łąki",
     "Szymon Solecki, Marcin Sitarski, Paweł Sówka, Maryna Sówkówna, Wojciech Sówka (zmarły), Tomasz Jajczyk (opiekun), Stanisław Kowalik",
     "6 złp",
     "Dwa wpisy na fol. 223v: 1) dokończenie dekretu w sprawie Szymona Soleckiego vs Marcina Sitarskiego (nakaz uzyskania plenipotencji od matki); 2) sprawa dzieci i sukcesorów niegd. Wojciecha Sówki (Paweł Sówka i Maryna w asystencji opiekuna Tomasza Jajczyka) przeciwko Stanisławowi Kowalikowi o ogród zastawiony w 6 złp i wypasienie łąki (nakaz przysięgi opiekuna na piątek; dok. na fol. 224r).",
     """[fol. 223v]
[...] plenipotentiam sibi a Matre procuraret, mandat Decreti sui praesentis vigore.

Successores Sowkowiani Actores contra Stanislaum Kowalik.
In Termino hodierno ex citatione legitima ad praesens iudicante Honesti Paulus Sowka et Marina Soror ipsius in assistentia Honesti Thomae Jajczyk Anteoppidani Crasnicensis Tutoris (liberi olim Alberti Sowka), contra Honestum Stanislaum Kowalik pro eo iż Ojciec nasz zastawiwszy w sumie złotych 6 [6 złp] ogród i łąkę do tego zażywa i wypasł ją.
Officium Advocatiale et Scabinale nakazuje opiekunowi w piątek przyszły przysięgą dowieść sumę zastawną..."""),

    (444, "fol. 224r (224)", "1683",
     "Dokończenie dekretu Sówków vs Stanisława Kowalika; Szymon Tokarczyk i Maciej Bernatek vs Szymon Starybrat o kradzież koła wozowego i żelaz płużnych",
     "Paweł Sówka, Maryna Sówkówna, Tomasz Jajczyk, Stanisław Kowalik, Szymon Tokarczyk, Szymon Starybrat [Starobrat], Maciej Bernatek [Biernatek]",
     "6 złp",
     "Dwa wpisy na fol. 224r: 1) dokończenie dekretu w sprawie sukcesorów Sówki vs Stanisława Kowalika (zwrot 6 złp i przysięga); 2) skarga przedmieszczanina Szymona Tokarczyka przeciwko Szymonowi Starybratowi [Starobratowi] o kradzież koła wozowego z podwórza, do której przyłączył się Maciej Bernatek [Biernatek] o kradzież żelaz płużnych z domu tej samej nocy (dok. na fol. 224v).",
     """[fol. 224r]
[...] exitu tamen decedere debent pro Anno praesenti... Quod Decretum Utraque Pars acceptavit.

Simon Tokarczyk Actor contra Simonem Starybrat Citatum.
In Termino hodierno Honestus Simon Tokarczyk Anteoppidanus Crasnicensis proposuit contra Simonem Starybrat pro eo citatum iż porwał Aktorowi koło wozowe z podwórza, które znalazł w słomie na podwórzu pozwanego.
Incidit se ad eandem causam etiam Honestus Matthias Bernatek [Biernatek] Anteoppidanus Crasnicensis pro eo iż jemu z tegoż domu gdzie koło zginęło, pokradziono żelaza płużne..."""),

    (445, "fol. 224v (224v)", "1683",
     "Wyrok na Szymona Starybrata (tydzień w gąsiorze na Ratuszu do południa za kradzież koła, zwrot 6 złp Maciejowi Bernatkowi za żelaza płużne); sesja 25 czerwca 1683 r.: stawienie się opiekuna Tomasza Jajczyka do przysięgi w sprawie Sówków",
     "Szymon Tokarczyk, Szymon Starybrat [Starobrat], Maciej Bernatek [Biernatek], Tomasz Jajczyk (opiekun), Wojciech Sówka (zmarły)",
     "6 złp",
     "Dwa wpisy na fol. 224v: 1) surowy wyrok urzędu wójtowsko-ławniczego w sprawie kradzieży koła i żelaz płużnych: Szymon Starybrat (już wcześniej karany za podobne kradzieże) ma przez cały tydzień do południa siedzieć w gąsiorze na Ratuszu, zwrócić koło i koszty Tokarczykowi oraz zapłacić 6 złp Maciejowi Bernatkowi za żelaza płużne; 2) sesja w piątek po św. Janie Chrzcicielu 1683 r. (25 czerwca): stawienie się opiekuna Tomasza Jajczyka do przysięgi w sprawie dzieci Wojciecha Sówki (dok. na fol. 225r).",
     """[fol. 224v]
Urząd tedy Wójtowski y Ławniczy Kraśnicki kontrowersyi obydwu stron wysłuchawszy, ponieważ pozwany ważył się swowolnie wziąć koło z podwórza, a w podobnych uczynkach kilkakrotnie już bywał karany: przeto pozwany Aktorowi koło zwrócić ma, naprzód pod pręgą przez cały tydzień do południa siedzieć w gąsiorze na Ratuszu, wydatki prawne wrócić y onego przeprosić; a za żelaza płużne Bernatkowi złotych sześć (zł 6) z nakładami prawnymi oddać ma. Który Dekret obiedwie stronie przyjęły.

Actum Feria Sexta postridie Festi Sancti Ioannis Baptistae d. 25 Iunii Ao Dni 1683.
In Termino hodierno praestandi Iuramenti legitime ad praesens iudicante Thomas Jajczyk Tutor Liberorum Honesti olim Alberti Sowka..."""),

    (446, "fol. 225r (225)", "1683",
     "Dekret Sówków vs Stanisława Kowalika (okazanie testamentu Sówki z zastawem 5 złp 12 gr); sesja 5 lipca 1683 r.: Żyd Herszkowic vs Wojciech Kogay o zbiegłego rzeźnika Stanisława Studzica (wzmianka o Janie Grymuzie i Wojciechu Kanaszkowicu)",
     "Tomasz Jajczyk, Wojciech Sówka (zmarły), Stanisław Kowalik, Herszkowic [Hertzkowicz] (Żyd), Wojciech Kogay, Stanisław Studzic (rzeźnik), Jan Grymuza (ławnik), Wojciech Kanaszkowic (ławnik)",
     "5 złp 12 gr",
     "Dwa wpisy na fol. 225r: 1) dokończenie dekretu w sprawie sukcesorów Wojciecha Sówki przeciw Stanisławowi Kowalikowi: okazano testament Sówki, według którego ogród zastawiono w 5 złp 12 gr; sąd nakazuje sukcesorom zapłacić 5 złp 12 gr przed św. Michałem, po czym Kowalik ma oddać ogród; 2) sesja w poniedziałek po Nawiedzeniu NMP 1683 r. (5 lipca, błędnie wpisano Iunii zamiast Iulii): Żyd Herszkowic vs Wojciech Kogay o wydanie rzeźnika Stanisława Studzica (wzmianka o ławnikach Janie Grymuzie i Wojciechu Kanaszkowicu; dok. na fol. 225v).",
     """[fol. 225r]
[...] Sowka Anteoppidani Crasnicensis Testamentum ipsius produxit, ex quo constat quod Hortus tantum in quinque Florenis et grossis duodecim [5 złp 12 gr] apud Honestum Stanislaum Kowalik oppignoravit; proinde dempto Iuramento successores eosdem Florenos quinque et grossos duodecim pro Festo S. Michaelis Honesto Kowalik praestent, ille autem Hortum in possessionem mittat.

Actum Feria Secunda post Festum Visitationis Beatissimae Mariae Virginis d. 5ta Iunii [Iulii] Ao Dni 1683.
Infidus Herszkowic [Hertzkowicz] Iudaeus Actor contra Albertum Kogay Citatum.
Żyd Herszkowic pozywa Wojciecha Kogaya o wydanie zbiegłego rzeźnika Stanisława Studzica; pozwany odpowiada że Stanisław Studzic ma jatkę i rzeźniczy zawód, powołując się na Jana Grymuzę i Wojciecha Kanaszkowica."""),

    (447, "fol. 225v (225v)", "1683",
     "Dokończenie sprawy Żyda Herszkowica vs Wojciecha Kogaya (areszt na jatce rzeźniczej Stanisława Studzica wartej 50 złp, wyjazd Andrzeja Studzica do Zamościa); nagłówek sesji 16 lipca 1683 r.",
     "Herszkowic [Hertzkowicz] (Żyd), Wojciech Kogay, Stanisław Studzic (rzeźnik), Andrzej Studzic (brat Stanisława)",
     "50 złp",
     "Dwa wpisy na fol. 225v: 1) dokończenie sprawy Żyda Herszkowica vs Wojciecha Kogaya: Kogay wyjaśnia, że Andrzej Studzic wyjechał z Kraśnika do Zamościa, ale Stanisław Studzic posiada wolną jatkę rzeźniczą wartości 50 złp; sąd nakłada areszt na jatkę w cechu rzeźników przez woźnego, uwalniając Kogaya; 2) nagłówek sesji po św. Małgorzacie 1683 r. (16 lipca).",
     """[fol. 225v]
[...] Duplicando Citatus intulit że lubo poszedł pomieniony Andrzej z Kraśnika do Zamościa, jednak posesyi swojej to jest jatki nie wziął z sobą, która w Zamościu sobie sprawiwszy...
Officium Advocatiale et Scabinale Crasnicense zważywszy iż Stanisław Studzic jest posesyonatus mając jatkę rzeźniczą wolną (wartości Quinquaginta Florenis [50 złp]), nakłada areszt w cechu rzeźników (in contubernio Laniatorum) przez woźnego, uwalniając pozwanego Kogaya.

Actum Feria Sexta post Festum Sanctae Margarethae Virginis et Martyris proxima [16 Iulii 1683]."""),

    (448, "fol. 226r (226)", "1683",
     "Sesja 16 lipca 1683 r.: Marcin Rymarczyk vs Jan Tokarczyk i Jan Wojtalik o trzy stajania roli zastawionej w 12 złp i sprzedanej za 10 złp",
     "Marcin Rymarczyk, Jan Tokarczyk, Jan Wojtalik",
     "12 złp, 10 złp",
     "Wpis z 16 lipca 1683 r. (fol. 226r): przedmieszczanin Marcin Rymarczyk pozywa Jana Tokarczyka o troje stajan roli zastawionej w 12 złp, którą Tokarczyk sprzedał Janowi Wojtalikowi; staje także Jan Wojtalik przyznając kupno za 10 złp; sąd przystępuje do rozstrzygnięcia (dok. na fol. 226v).",
     """[fol. 226r]
Die Decima Sexta Iulii Ao Dni 1683.
Martinus Rymarczyk Actor contra Ioannem Tokarczyk Citatum.
Honestus Martinus Rymarczyk Anteoppidanus Crasnicensis proposuit contra Ioannem Tokarczyk pro eo iż zastawiwszy u Aktora troje stajan roli we złotych dwanaście (12 złp), tę rolę sprzedał Janowi Wojtalikowi.
Wojtalik etiam personaliter comparens agnovit że kupił rolę za dziesięć złotych (10 złp), a te 12 złp darował Aktor Tokarczykowi.
Urząd tedy Wójtowski y Ławniczy Kraśnicki kontrowersyi stron obydwu przesłuchawszy..."""),

    (449, "fol. 226v (226v)", "1683",
     "Dokończenie wyroku Rymarczyk vs Tokarczyk i Wojtalik (10 złp w 1684 r.); sesja 6 sierpnia 1683 r. (Przemienienie Pańskie): początek procesu o czary przed sądem w Opolu — wdowa Elżbieta Skokowska vs Szymon Diak i Zofia o zgładzenie czarami szl. Andrzeja Skokowskiego",
     "Marcin Rymarczyk, Jan Tokarczyk, Jan Wojtalik, Elżbieta Skokowska (wdowa), Andrzej Skokowski (zmarły szlachcic), Szymon Diak, Zofia Diakowa",
     "10 złp, 12 złp",
     "Dwa wpisy na fol. 226v: 1) dokończenie dekretu między Marcinem Rymarczykiem, Janem Tokarczykiem i Janem Wojtalikiem (Rymarczyk zbierze zasiewy, a w 1684 r. Wojtalik odda mu 10 złp); 2) sesja 6 sierpnia 1683 r. (Przemienienie Pańskie): wpis dekretu sądu radzieckiego i wójtowskiego opolskiego z powództwa wdowy Elżbiety po szl. Andrzeju Skokowskim przeciwko małżonkom Szymonowi i Zofii Diakom o zgładzenie Andrzeja Skokowskiego czarami (dok. na fol. 227r).",
     """[fol. 226v]
[...] przeto co teraz Aktor zasiał zbierać z tych stajan powinien, a w roku przyszłym 1684 Wojtalik złotych dziesięć (10 złp) Rymarczykowi oddać powinien będzie. Quod Decretum Utraque Pars acceptavit.

Actum Feria Sexta ipso Die Transfigurationis Domini Sexta Augusti Ao Dni 1683.
W sprawie y Akcyi przez uczciwą Elżbietę niegdy slachetnego Andrzeja Skokowskiego małżonkę pozostałą wdowę y siostrę jego rodzoną stronę powodową z przytomnością instygatora czyniącą do Sądnego Urzędu to jest Radzieckiego y Wójtowskiego Opolskiego przeciwko Szymonowi Diakowi y Zophiey małżonkom o Czary któremi pomienionego niegdy slachetnego Skokowskiego z świata zgładzili..."""),

    (450, "fol. 227r (227)", "1683",
     "Wyrok sądu opolskiego w sprawie o czary (Elżbieta Skokowska vs Diakowie): skazanie Zofii Diakowej na spalenie żywcem na stosie (mimo wytrzymania tortur i próby samobójstwa nożem), a Szymona Diaka na ścięcie mieczem; apelacja do kasztelana Stanisława Dunina Borkowskiego",
     "Elżbieta Skokowska, Zofia Diakowa (skazana na spalenie), Szymon Diak (skazany na ścięcie), Stanisław Dunin Borkowski (kasztelan połaniecki)",
     "-",
     "Dalszy ciąg dekretu sądu opolskiego na fol. 227r (ciąg dalszy na fol. 227v w Partii 19): sąd stwierdza, że obwinieni wytrzymali tortury z uporu, nie z niewinności (Zofia Diakowa przed torturami dwukrotnie pchnęła się nożem, usiłując popełnić samobójstwo), i na podstawie zeznań świadków skazuje Zofię Diakową jako czarownicę na spalenie żywcem, a jej męża Szymona Diaka na ścięcie mieczem; obwinieni wnoszą apelację do kasztelana połanieckiego Stanisława Dunina Borkowskiego.",
     """[fol. 227r]
Decretum Inter Hnstam Skokowska Actricem et Diak Inculpatum.
[...] pomieniony Sąd Opolski zważywszy że Obwinieni skazani na Tortury byli, które nie tak z niewinności jako z uporu wytrzymawszy, nic na nich nie przyznali; zaczem stosując się do pomienionych świadków, Dekretem swoim naprzód samę Diakową jako Czarownicę na spalenie żywo (notabene że nim z nią do egzekucyi torturowej przyszło, nożem raz dwa razy pchnęła y gdyby nie Boska prowidencya była nie zachowała, sama by była sobie zabójstwo zadała), a zaś samego jej męża że jej w tychże Czarach dopomagał na ścięcie mieczem przeciwko stronie powodowej skazał. Od którego Dekretu strona obwiniona do Jaśnie Wielmożnego JMci Pana Stanisława Dunina Borkowskiego Kasztelana Połanieckiego jako Pana i Dobrodzieja swego dziedzicznego w Opolu będącego appellowała, którą appellacyą sąd dopuścił...""")
]

cat_map = {
    426: "Protestacja / Przysięga / Dylacja",
    427: "Spór o Plac / Submisja Mularza (30 złp)",
    428: "Protestacja / Sprawa z Tarnogrodu",
    429: "Submisje / Zeznania o Szafrankach",
    430: "Dekret / Relacja Ławnika",
    431: "Areszt / Dekret (Szafrankowie, Kielianek)",
    432: "Dekret / Pełnomocnictwo / Zeznania",
    433: "Ustąpienie Placu (Konwent) / Kwitacja (60 złp)",
    434: "Dylacje / Nakaz Przysięgi",
    435: "Limitatio Causarum (Wielkanoc 1683)",
    436: "Dekret Infamii (Sitarski) / Kwitacja",
    437: "Kwitacja (6 złp) / Proces Kościerzanki",
    438: "Połączony Sąd (Kościerzanka vs Sitarski)",
    439: "Dekret Przysięgi (Kościerzanka, 100 złp)",
    440: "Dekret / Przysięga 1684 [1683?]",
    441: "Przysięga i Kwitacja (40 złp)",
    442: "Kasacja Infamii Marcina Sitarskiego",
    443: "Spór Sukcesorów Sówki (6 złp)",
    444: "Kradzież Koła i Żelaz Płużnych",
    445: "Wyrok (Gąsior na Ratuszu) / Przysięga",
    446: "Dekret Sówków / Sprawa Rzeźnika Studzica",
    447: "Areszt na Jatce Rzeźniczej (50 złp)",
    448: "Spór o Rolę (Rymarczyk vs Tokarczyk)",
    449: "Dekret / Proces o Czary w Opolu (1683 r.)",
    450: "Wyrok Śmierci za Czary (Diakowie, Opole)"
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

with open("main_data_j21_part18.json", "w", encoding="utf-8") as f:
    json.dump(main_data, f, ensure_ascii=False, indent=2)

print(f"Zapisano main_data_j21_part18.json: {len(main_data)} skanow.")
