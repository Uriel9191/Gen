# -*- coding: utf-8 -*-
import json

with open("main_data_j21_part7.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

assert len(main_data) == 175, f"Oczekiwano 175 skanow, jest {len(main_data)}"

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6989934"
SYGN = "35/40/0/1/21"

raw_scans = [
    (176, "fol. 87r (79 / 87)", "1679",
     "Roty przysiąg Starszych Cechów i Sług Miejskich; przyjęcia do prawa miejskiego (Ius Civile) S. Sobieckiego, W. Kostki, Sz. Cwieki i S. Kwiatkowskiego (1679 r.)",
     "Starsi Cechów, Słudzy Miejscy, Stanisław Sobiecki, Wojciech Kostka, Szczepan Cwieka [Ćwieka?], Stanisław Kwiatkowski",
     "-",
     "Dwie pełne roty przysiąg miejskich (Przysięga Starszych Cechów oraz Przysięga Sług Miejskich) wpisane w księdze elekcyjnej 1679 r.; protokół sesji radzieckiej przed św. Grzegorzem Papieżem z przyjęciem do prawa miejskiego (Ius Civile) czterech nowych obywateli: Stanisława Sobieckiego, Wojciecha Kostki, Szczepana Cwieki i Stanisława Kwiatkowskiego.",
     """[fol. 87r]
Przysięga Starszych Cechów.
My przysięgamy Bogu Wszechmogącemu y Panu naszemu Miłościwemu, Panom Raycom y wszystkiemu Pospólstwu Miasta tego, że chcemy wiernie a sprawiedliwie rządzić w rzemieśle naszym, bez partactwa i niesprawiedliwości, tak bogatemu jako i ubogiemu... Tak nam P. Boże dopomoż.

Przysięga Sług Mieyskich.
Ja N. przysięgam P. Bogu Wszechmogącemu, że Panom Raycom Miasta tego chcę być wierny i posłuszny, rozkazania pilnie wykonywać i tajemnic miejskich nie objawiać... Tak mi P. Boże dopomoż.

Actum coram Off[ici]o Consulari Feria Sexta ante Festum Gregorii Papae [1679].
Hon[estus] Stanislaus Sobiecki Ius Civile Suscepit Iuramentumq[ue] fecit.
Hon[estus] Albertus Kostka Ius Civile Suscepit Iuramentumq[ue] fecit.
Hon[estus] Stephanus Cwieka [Ćwieka?] Ius Civile Suscepit Iuramentumq[ue] fecit.
Hon[estus] Stanislaus Kwiatkowski Ius Civile Suscepit Iuramentumq[ue] fecit."""),

    (177, "fol. 87v (79v / 87v)", "1679",
     "Przyjęcie do prawa miejskiego M. Mikowskiego (1679 r.); relacja W. Kogaya [Zogaya?] o pobiciu Żyda A. Gąsiorka pod gospodą E. Korzennika",
     "Maciej Mikowski [Mikorski?], Jan Brzeziński [?], Marcin Sitarski, Paweł Chmarowic, Jakub Krosnowski [?], Wojciech Kogay [Zogay?], Abram Gąsiorek [Gąsiorowski?] (Żyd), Eliasz Korzennik (Żyd)",
     "-",
     "Sesja radziecka przed Niedzielą Przewodnią 1679 r.: przyjęcie do prawa miejskiego Macieja Mikowskiego w obecności J. Brzezińskiego, M. Sitarskiego, P. Chmarowica i J. Krosnowskiego; sesja we wtorek po Niedzieli Przewodniej 1679 r.: zeznanie przedmieszczanina Wojciecha Kogaya [Zogaya?] o kłótni pod gospodą Żyda Eliasza Korzennika i pobiciu Żyda Abrama Gąsiorka.",
     """[fol. 87v]
Actum Crasnicii coram Off[ici]o Consulari Feria Sexta ante Dnicam Conductus Anno Dni 1679.
Hon[estus] Mathias Mikowski [Mikorski?] Civis Crasn[icensis] Ius Civile Suscepit w obecności Jana Brzezińskiego [?], Marcina Sitarskiego, Pawła Chmarowica i Jakuba Krosnowskiego [?].

Actum Feria Tertia post Dnicam Conductus prox[ima] Anno 1679.
Relatio Hon[esti] Alberti Kogay [Zogay?].
Wojciech Kogay [Zogay?] przedmieszczanin kraśnicki zeznał pod przysięgą, że gdy Abram Gąsiorowski [Gąsiorek?] Żyd stał przed gospodą Heliasza Korzennika, wszczęła się kłótnia pod Łaźnią, gdzie Abram Gąsiorek za korę został pobity."""),

    (178, "fol. 88r (80 / 88)", "1679",
     "Zeznanie T. Tarzanowskiego; wyrok Żyd Mosiek Lorkowic vs winiarz J. Chudzik (tydzień więzienia); W. Świechowicz vs G. Wolak o grunt",
     "Tomasz Tarzanowski [Baranowski?], Wojciech Kogay [Zogay?], Mosiek Lorkowic [Borkowic?] (Żyd), Jan Chudzik (winiarz), Walenty Świechowicz [Swiechowic?], Grzegorz Wolak",
     "16 złp",
     "Potwierdzenie zeznania Wojciecha Zogaya przez Tomasza Tarzanowskiego [Baranowskiego?]; sesja ze środy po Niedzieli Przewodniej 1679 r.: wyrok nakazujący winiarzowi Janowi Chudzikowi zapłatę za gorzałkę Żydowi Mośkowi Lorkowicowi i tydzień więzienia za zwłokę; sesja z czwartku po Przewodniej 1679 r.: początek sprawy Walentego Świechowicza przeciw Grzegorzowi Wolakowi o sprzedaż gruntu za 16 złp.",
     """[fol. 88r]
Hon[estus] Thomas Tarzanowski [Baranowski?] potwierdził przysięgą świadectwo Wojciecha Zogaya.

Actum Crasnicii coram Off[ici]o Consulari Feria Quarta post D[omi]nicam Conductus prox[im]a Anno Dni 1679.
Inter Iudaeum Mosiek Lorkowic [Borkowic?] Actorem et Ioannem Chudzik Winiarza Citat[um]: wyrok nakazujący winiarzowi Janowi Chudzikowi zapłacić Żydowi Mośkowi za gorzałkę oraz tydzień więzienia za zwłokę i złe oddanie.

Actum Feria Quinta post D[omi]nicam Conductus prox[ima] Anno Dni 1679.
Inter Valentinum Świechowicz [Swiechowic?] Actorem et Gregorium Wolak: spór o sprzedaż gruntu za złotych 16, na który Wolak wziął zadatek."""),

    (179, "fol. 88v (80v / 88v)", "1679",
     "Wyrok W. Świechowicz vs G. Wolak (16 złp i 16 łokci płótna); J. Lisek vs E. Waliszczyńska (służba chłopca Jana); M. Mikowski vs A. Skrzypkowa",
     "Walenty Świechowicz, Grzegorz Wolak, Jakub Lisek, Ewa Waliszczyńska [Waliszewska?] (wdowa), Jan (chłopiec służący), Maciej Mikowski (instygator), Anna Skrzypkowa",
     "16 złp, 16 łokci płótna",
     "Dokończenie dekretu nakazującego Grzegorzowi Wolakowi zapłatę 16 złp i 16 łokci płótna Walentemu Świechowiczowi; sesja po niedzieli Misericordiae 1679 r.: wyrok w sporze Jakuba Liska przeciw wdowie Ewie Waliszczyńskiej o chłopca służącego Jana (ma dosłużyć roku lub zapłacić); dylacja w sprawie instygatora Macieja Mikowskiego przeciw Annie Skrzypkowej.",
     """[fol. 88v]
[...] Sąd Radziecki nakazał dekretem, aby Grzegorz Wolak zapłacił Walentemu Świechowiczowi złotych szesnaście (16 złp) i płótna łokci 16 oraz pokrył wszelkie szkody i koszta prawne.

Actum Feria Quarta post Dnicam Misericordiae Anno Dni 1679.
Inter Iacobum Lisek Actorem et Evam Viduam Waliszczyńską [Waliszewską?]: spór o chłopca służącego Jana, który ma dosłużyć do św. Jana albo zapłacić.
Inter Instigatorem Off[ic]ii Mathiam Mikowski et Annam Skrzypkowa Cit[atam]: dylacja do przyszłego sądu."""),

    (180, "fol. 89r (81 / 89)", "1679",
     "Proces o fałszywy korzec na targu i rzucenie się z kamieniem na sługę miejskiego (M. Mikowski vs M. Skrzypek: tydzień więzienia i 12 grzywien); sprzedaż gruntu G. Wolaka W. Świechowiczowi (20 złp)",
     "Maciej Mikowski (instygator), Maciej Skrzypek, Grzegorz Wolak, Sumisława Wolakowa [?], Walenty Świechowicz",
     "12 grzywien, 12 gr, 20 złp, 8 złp, 12 złp",
     "Sesja przed św. Wojciechem 1679 r.: wyrok skazujący Macieja Skrzypka i jego żonę (używającą fałszywego korca na targu i rzucających kamieniami w sługę miejskiego) na tydzień więzienia, 12 grzywien kary i 12 gr dla sług miejskich; sesja w sobotę przed św. Wojciechem 1679 r.: kontrakt sprzedaży ogródka przez Grzegorza Wolaka z małżonką Walentemu Świechowiczowi za 20 złp (8 złp zapłacono, 12 złp na św. Bartłomieja).",
     """[fol. 89r]
Actum Crasnicii coram Off[ici]o Consulari Crasn[icensi] Feria Quinta ante Festum S. Adalberti prox[ima] Anno Dni 1679.
Inter Instigatorem Off[ic]ii Mathiam Mikowski et Mathiam Skrzypek Cit[atum]: za używanie fałszywego korca na targu przez żonę Skrzypka oraz rzucenie się z kamieniem na sługę miejskiego skazani na tydzień więzienia, 12 grzywien kary oraz 12 groszy sługom miejskim i przeprosiny.

Actum die Sabbato ante Festum S. Adalberti Episcopi Anno 1679.
Grzegorz Wolak z małżonką swoją Sumisławą [?] sprzedają grunt/ogródek Walentemu Świechowiczowi za złotych polskich dwadzieścia (20 złp), z których 8 złp już odebrali, a 12 złp na św. Bartłomieja."""),

    (181, "fol. 89v (81v / 89v)", "1679",
     "Dokończenie kontraktu W. Świechowicza; Sz. Rymarzek vs J. Robak o miedzę; areszt W. Wardęgi; wyrok H. Kucharskówna vs K. Pabianowska o kradzież chust (1679 r.)",
     "Grzegorz Wolak, Walenty Świechowicz, Szczepan Rymarzek, Józef Robak [Bobak?], Wojciech Wardęga, Helena Kucharskówna [Kucharkowna?], Katarzyna Pabianowska [Babiarzowa?]",
     "-",
     "Dokończenie kontraktu Grzegorza Wolaka z Walentym Świechowiczem; spór Szczepana Rymarzka z Józefem Robakiem [Bobakiem?] o miedzę; założenie aresztu przez Wojciecha Wardęgę; sesja przed Zielonymi Świątkami 1679 r.: wyrok w sprawie Heleny Kucharskówny przeciw Katarzynie Pabianowskiej [Babiarzowej?] o kradzież chust i płócien.",
     """[fol. 89v]
[...] na Dzień Świętego Jana... Walentemu Świechowiczowi... ostatnia rata od Grzegorza Wolaka.
Inter Stephanum Rymarzek Actorem et Iosephum Robak [Bobak?] Citat[um]: spór o miedzę, dylacja na świadectwo.
Hon[estus] Albertus Wardęga posuit Arestum na brata swego do rozprawy.

Actum Crasnicii coram Off[ici]o Consulari Feria Tertia ante Festum Pentecostes 1679.
Inter Helen[am] Kucharskowna [Kucharkowna?] Actorem et K[atarzynę?] Pabianowską [Babiarzową?] Citatam: wyrok nakazujący zwrot skradzionych chust i płócien."""),

    (182, "fol. 90r (82 / 90)", "1679",
     "Protestacja Katarzyny z Sulisławic i wyrok służącej Marianny vs B. Świderski; Żyd Smul vs W. Łaziński; Żyd M. Koplikowic vs J. Pieniążek (2 korce słodu)",
     "Katarzyna (z Sulisławic), Bartłomiej Świderski, Marianna (służąca z Trzebienia), Smul (Żyd), Wojciech Łaziński (młynarz), Moszek Koplikowic (Żyd), Jan Pieniążek",
     "2 korce słodu",
     "Protestacja Katarzyny ze wsi Sulisławice [Strzyżowice?] przeciw Bartłomiejowi Świderskiemu o publiczne zelżenie na rynku; sesja przed św. Trójcą 1679 r.: wyrok dla służącej Marianny przeciw Bartłomiejowi Świderskiemu o zniewagę i remissa sprawy Żyda Smula z młynarzem Wojciechem Łazińskim do sądu wójtowskiego; sesja przed Bożym Ciałem 1679 r.: proces Żyda Mośka Koplikowica przeciw Janowi Pieniążkowi o 2 korce słodu i szkodę w stodole.",
     """[fol. 90r]
Protestatio Publica K[atarzyny?] de Villa Sulisławice [Strzyżowice?] Contra Bartholomeum Świderski: o publiczne zelżenie na rynku.
Actum Crasnicii coram Off[ici]o Consulari Feria Sexta ante Festum S. Trinitatis Anno Dni 1679.
Inter Publicam Ancillam Mariannam de Villa Tabennik [Trzebień?] ac Bartholomeum Świderski Citat[um]: nakaz zwrotu kosztów i przeproszenia za zniewagę.
Inter Infidelem Smul Actorem et Albertum Łaziński Citat[um]: remissa do sądu wójtowskiego.

Actum Feria Quarta ante Festum Corporis Christi Anno Dni 1679.
Inter Infidelem Moszek Koplikowicz Actorem et Ioannem Pieniążek Citat[um]: o dwa korce słodu i szkodę w stodole."""),

    (183, "fol. 90v (82v / 90v)", "1679",
     "Wyrok Żyd M. Koplikowic vs J. Pieniążek (5 grzywien); protestacja Żyda Mośka vs Janowa Winiarka; skarga przeciw T. Jaskowi o płótno i suknie",
     "Moszek Koplikowic (Żyd), Jan Pieniążek, Janowa Winiarka, Grzegorz Winiarz, Tomasz Jasek [Jasiek?], Wojciech Kołodziej",
     "5 grzywien",
     "Wyrok nakazujący Janowi Pieniążkowi zwrot 2 korców słodu Żydowi Mośkowi Koplikowicowi i naprawę stodoły pod winą 5 grzywien; protestacja Żyda Mośka przed św. Janem Chrzcicielem przeciw Janowej Winiarce o obelgi w domu Grzegorza Winiarza; skarga przeciw Tomaszowi Jaskowi o niewypłacone płótno i suknie dla Wojciecha Kołodzieja.",
     """[fol. 90v]
[...] Jan Pieniążek przyznał się do 2 korców słodu; sąd nakazał zwrot lub zapłatę oraz naprawę szkód w stodole pod winą 5 grzywien.
Actum coram Off[ici]o Consulari Feria 2da ante Festum S. Ioannis Baptistae.
Protestatio Infidelis Iudaei Moskonis [Mośka] Contra Ionowa [Janową] Winiarka: o obelgi i rzucanie w niego w domu Grzegorza Winiarza.
Actum coram Off[ici]o Consulari Feria 2da in Vigilia ante Festum S. Mathiae: skarga przeciw Tomaszowi Jaskowi [Jaśkowi?] o niewypłacone płótno i suknie Wojciechowi Kołodziejowi."""),

    (184, "fol. 91r (83 / 91)", "1679",
     "Wyrok Żyd Ancel vs G. Pyzik o konia (3 dni więzienia); protestacja burmistrza J. Chrzelewskiego vs J. Curelik o najście z obuchem; Żyd M. Ularowski vs J. Kłopot",
     "Ancel (Żyd), Grzegorz Pyzik [Pezik?], Krzysztof Troyczak, Jan Chrzelewski (burmistrz / ławnik), Zapłacki [?], Józef Curelik [Kurelik?], Mosiek Koplowicz (Żyd), Marek Ularowski (Żyd), Jakub Kłopot",
     "0.5 talara, 1 grzywna, 1 talar",
     "Sesja przed św. Jakubem Apostołem 1679 r.: wyrok dla Żyda Ancla przeciw Grzegorzowi Pyzikowi o zatrzymanie konia (zapłata półtalara, 3 dni więzienia, grzywna i wynagrodzenie szkody Krzysztofowi Troyczakowi); protestacja Jana Chrzelewskiego przeciw Józefowi Curelikowi o zniewagę i napad z obuchem w domu Żyda Mośka Koplowica; sesja przed Narodzeniem NMP 1679 r.: spór Żyda Marka Ularowskiego z Jakubem Kłopotem o talar za słód i pszenicę.",
     """[fol. 91r]
Actum coram Off[ici]o Consulari Feria 2da in Vigilia ante Festum S. Iacobi Apostoli [1679].
Infidelis Ancel Iudaeus Actor et Gregorius Pyzik [Pezik?] Citatus Decretum: za zatrzymanie konia w robocie nakaz zapłaty półtalara, 3 dni więzienia, grzywny i wynagrodzenia szkody Krzysztofowi Troyczakowi.
Sub Eodem Actu Protestatio Famati Ioannis Chrzelewski Contra Iosephum Curelik [Kurelik?]: w obecności Zapłackiego [?] protestacja o zniewagę i rzucenie się z obuchem w domu Żyda Mośka Koplowica.
Actum coram Off[ici]o Consulari Crasn[icensi] Feria 6ta ante Festum Sanctae Mariae Virginis Nativitatis [1679]:
Inter Perfidum Iudaeum Marek Ularowski Actorem et Iacobum Kłopot et Consortem eius Citatos: spór o talar za słód i pszenicę."""),

    (185, "fol. 91v (83v / 91v)", "1679",
     "Areszt Żyda Feliksa na zbożu J. Lisa (ćwierć Balajowska); proces M. Stadnickiego vs B. Hubka z Modliborzyc o zgubione konie (zeznanie S. Magierowskiego)",
     "Feliks (Żyd), Jakub Lis, Marcin Stadnicki, Bartłomiej Hubka [Subka?] (z Modliborzyc), Stanisław Magierowski",
     "-",
     "Sesja przed św. Wawrzyńcem 1679 r.: areszt Żyda Feliksa na zbożu na ćwierci Balajowskiej przeciw przedmieszczaninowi Jakubowi Lisowi; sesja po Wniebowzięciu NMP 1679 r.: wyrok w sporze Marcina Stadnickiego przeciw Bartłomiejowi Hubce [Subce?] z Modliborzyc o uszkodzenie i zgubienie koni przez parobka (zeznanie Stanisława Magierowskiego na rzecz Hubki).",
     """[fol. 91v]
Actum coram Off[ici]o Consulari Crasnicen[si] Feria 3tia ante Festum Sancti Laurentii Confessoris prox[ima] A.D. 1679.
Arestum Infidelis Iudaei Felicis Contra Iacobum Lis Ante Oppidanum Crasnicen[sem] Ratione Cereri Balaiewskiey: areszt na zbożu na ćwierci Balajowskiej do zapłaty długu.
Actum coram Off[ici]o Consulari Crasn[icensi] Feria 4ta post Festum Assumptionis Beatae Mariae Virginis Proxima [1679].
Inter Martinum Stadnicki Actorem et Bartolomaeum Hubka [Subka?] Citatum de Modliborzyce: o zgubienie i uszkodzenie koni przez parobka; po zeznaniu Stanisława Magierowskiego sąd nakazał Stadnickiemu zwrot kosztów Hubce."""),

    (186, "fol. 92r (84 / 92)", "1679",
     "Kontumacje B. Wilczka i S. Kilianka vs Żyd Feliks; sprawa o czary B. Kłopotowej vs Balajowa; manifestacja ks. A. Pomorackiego vs G. Fox o dekret Trybunału Zamojskiego",
     "Bartłomiej Wilczek (młynarz), Feliks (Żyd), Sebastian Kilianek, Bartoszowa Kłopotowa, Balajowa, Augustyn Pomoracki (kanonik regularny), Grzegorz Fox (rajca)",
     "-",
     "Kontumacje młynarza Bartłomieja Wilczka oraz Sebastiana Kilianka z pozwu Żyda Feliksa (egzekucja na osobie i dobrach); dylacja w sprawie Bartoszowej Kłopotowej przeciw Balajowej o czary i odbieranie mleka krowom; manifestacja ks. Augustyna Pomorackiego kanonika regularnego przeciw rajcy Grzegorzowi Foxowi o niewykonanie dekretu Trybunału Zamojskiego.",
     """[fol. 92r]
Bartholomaeus Wilczek Molitor Grabiczny [?] Contumax ex instantia Infidelis Felicis Iudaei.
Sebastianus Kilianek ex instantia Infidelis Iudaei Felicis: skazany zaocznie na egzekucję na dobrach.
Inter Bartholomei Kłopot Consortem actricem et Balajową Citatam: dylacja w sprawie o czary i odbieranie mleka krowom.
Admodum R[evere]ndus D. Augustinus Pomoracki Canonicus Regularis manifestat contra Fam[atum] Gregorium Fox o niewykonanie dekretu Trybunału Zamojskiego (Supremi Iudicii Trib. Zamoscensis)."""),

    (187, "fol. 92v (84v / 92v)", "1679",
     "Oblata dekretu komisarskiego S. Koniecpolskiego (z 25 VI 1672 r.) przez rajców G. Foxa i M. Dubielowica dla miasta Kraśnika",
     "Grzegorz Fox (rajca), Michał Dubielowic (rajca), Stanisław Koniecpolski (starosta doliński), Jerzy Szwed [?]",
     "-",
     "Rajcy kraśniccy Grzegorz Fox i Michał Dubielowic przedkładają do akt wójtowsko-ławniczych oblatę oryginalnego dekretu sądu komisarskiego J.W. Stanisława Koniecpolskiego starosty dolińskiego z 25 VI 1672 r. dla miasta Kraśnika (wzmiankowany Jerzy Szwed).",
     """[fol. 92v]
Famati Gregorius Fox et Michael Dubielowic Consules Crasnicenses przedkładają do akt miejskich oblatę dekretu Sądu Komisarskiego J.W. Pana Stanisława na Zamościu i Koniecpolu Koniecpolskiego Starosty Dolińskiego z dnia 25 Iunii 1672 r. (w obecności Jerzego Szweda [?]), z adnotacją: Działo się w Kraśniku na Kommissyej Jasnie Wielmożnego Pana Starosty Dolińskiego."""),

    (188, "fol. 93r (85 / 93)", "1679",
     "Sesja po Nawiedzeniu NMP: ks. A. Pomoracki vs T. Jajczyk (30 złp) i G. Fox (dekret trybunalski i bractwo); Żyd Feliks vs G. Sadzik (12 złp) i R. Karol (10 złp)",
     "Augustyn Pomoracki (kanonik regularny), Tomasz Jajczyk, Grzegorz Fox (rajca), Feliks (Żyd), Grzegorz Sadzik, Karol [?]",
     "30 złp, 12 złp, 10 złp",
     "Sesja z poniedziałku po Nawiedzeniu NMP: sprawa ks. Augustyna Pomorackiego przeciw Tomaszowi Jajczykowi o 30 złp zapisanych przez teścia; submisja rajcy Grzegorza Foxa według dekretu trybunalskiego oraz dylacja w sprawie reszty długu Bractwu Różańcowemu; spór Żyda Feliksa z Grzegorzem Sadzikiem o 12 złp oraz wyrok przeciw Karolowi na 10 złp pod rygorem banicji lub więzienia.",
     """[fol. 93r]
Actum F[e]ria 2da post Festum Visitationis B.V. Mariae prox[ima].
Inter Adm[odum] R[evere]ndum Augustinum Pomoracki Can[onicum] Reg[ularem] Actorem et Thomam Jajczyk Citatum: o złotych 30 zapisanych przez ojca żony pozwanego, dylacja.
Inter eundem Rndum Actorem et Famatum Gregorium Fox: submisja według dekretu trybunalskiego oraz dylacja w sprawie reszty Bractwu Różańcowemu.
Inter Felicem Iudaeum Actorem et Gregorium Sadzik Citatum: o dług zł 12, dylacja na świadków.
Inter Felicem Iudaeum Actorem et R. Karola [?] Citatum: wyrok nakazujący zapłatę 10 złp pod rygorem banicji lub więzienia."""),

    (189, "fol. 93r bis (dublet mikrofilmu skanu #188)", "1679",
     "Dublet mikrofilmu karty fol. 93r (identyczna treść jak skan #188)",
     "Augustyn Pomoracki, Tomasz Jajczyk, Grzegorz Fox, Feliks (Żyd), Grzegorz Sadzik",
     "30 złp, 12 złp, 10 złp",
     "Powtórna klatka mikrofilmu (dublet) strony fol. 93r — treść identyczna ze skanem #188.",
     """[fol. 93r bis — Dublet mikrofilmu skanu #188]
Klatka powtórnie sfotografowana przez operatora mikrofilmu (identyczna karta jak skan #188: ks. A. Pomoracki vs T. Jajczyk i G. Fox, Żyd Feliks vs G. Sadzik i Karol)."""),

    (190, "fol. 93v (85v / 93v)", "1679",
     "Dylacja B. Kłopotowa vs Balajowa o czary; kontumacja G. Wolaka (5 złp dla Żyda Feliksa); kontumacja młynarza B. Wilczka (20 złp arendy dla M. Dubielowica)",
     "Bartoszowa Kłopotowa, Balajowa, Grzegorz Wolak, Feliks (Żyd), Bartłomiej Wilczek (młynarz), Michał Dubielowic (rajca), Jan Kresowski (bedel)",
     "5 złp, 20 złp",
     "Dylacja na świadków w procesie Bartoszowej Kłopotowej przeciw Balajowej o czary; kontumacja Grzegorza Wolaka na 5 złp długu Żydowi Feliksowi; kontumacja młynarza Bartłomieja Wilczka z instancji rajcy Michała Dubielowica (według relacji bedela Jana Kresowskiego) o arendę półtanka i 20 złp długu.",
     """[fol. 93v]
Inter Bartholom[ei] Kłopot Consortem actricem et Balajową Citatam: dylacja na świadków w sprawie o czary.
Gregorius Wolak contumax ter adcitatus ex instantia Iudaei Felicis ratione debiti Florenorum quinq[ue] (5 złp).
Bartholomaeus Wilczek Molitor Grabiczny [?] Citatus Contumax ex instantia Famati Dubielowic (relacja bedela Jana Kresowskiego): skazany zaocznie o arendę półtanka i dług 20 złp."""),

    (191, "fol. 94r (86 / 94)", "1674–1679",
     "Zeznania J. Kłopotka i T. Baczka o bójce M. Sopelki z Młynarzem w domu żydowskim; Sz. Więzikowic vs Kanaszek; Żyd M. Koplik vs Sobotka alias Rożniatowski (rabunek w czasie trwogi)",
     "Marcin Sopelka, Jakub Kłopotek, Sosnowic, Tomasz Baczek [Bączek?], Szymon Więzikowic, Kanaszek [Kanasiek?], Moszek Koplik (Żyd), Sobotka alias Rożniatowski [Rozniatowski?]",
     "-",
     "Zeznania przedmieszczanina Jakuba Kłopotka i Tomasza Baczka [Bączka?] o bójce Marcina Sopelki (pijącego gorzałkę z Sosnowicem) z Młynarzem w domu żydowskim i osadzeniu Sopelki w więzieniu; sesja przed św. Marcinem: dylacja Szymona Więzikowica z Kanaszkiem oraz skarga Żyda Mośka Koplika przeciw Sobotce alias Rożniatowskiemu o rabunek i zburzenie domu w czasie trwogi.",
     """[fol. 94r]
Testimonium ex p[ar]te Martini Sopelka.
1mus [Testis] Jakub Kłopotek Przedmieszczanin Kraśnicki zeznał, że gdy w domu żydowskim Sopelka z Sosnowicem pili gorzałkę, Młynarz uderzył Sopelkę o ziemię i oddano Sopelkę do więzienia.
2dus Testis Tomasz Baczek [Bączek?] potwierdził zeznanie.

Actum F[e]ria 6ta ante Festum S. Martini Episcopi.
Inter Simonem Więzikowic actorem et Kanaszek [Kanasiek?] Citatum: dylacja.
Inter Moszek Koplik Iudaeum actor[em] et Sobotka alias Rożniatowski [Rozniatowski?] Citatum: skarga o rabunek i zburzenie domu podczas trwogi."""),

    (192, "fol. 94v (86v / 94v)", "1674–1679",
     "Dokończenie skargi Żyda M. Koplika vs Sobotka alias Rożniatowski; Żyd Moszko vs M. Szypska (rabunek 3 garców gorzałki i 6 garców żyta w czasie trwogi)",
     "Moszek Koplik (Żyd), Sobotka alias Rożniatowski, Maciej Szypska [Szyszka?], Jakub Wolak, Partyka",
     "3 garce gorzałki, 6 garców żyta",
     "Nakaz okazania rejestru strat w sprawie Żyda Mośka Koplika przeciw Sobotce alias Rożniatowskiemu; skarga Żyda Mośka przeciw Maciejowi Szypsce [Szyszce?] o zrabowanie podczas trwogi 3 garców gorzałki i 6 garców żyta z domu (wzmiankowani Jakub Wolak i Partyka).",
     """[fol. 94v]
[...] Sobotka alias Rożniatowski zaprzeczył rabunkowi; sąd nakazał aktorowi okazanie rejestru strat w poniedziałek.
Inter eundem Actorem Moszko et Mathiam Szypska [Szyszka?] Citatum: skarga o zrabowanie podczas trwogi 3 garców gorzałki, 6 garców żyta i innych rzeczy z domu (wzmiankowani Jakub Wolak i Partyka); dylacja do poniedziałku."""),

    (193, "fol. 95r (87 / 95)", "1674–1679",
     "Zeznanie J. Wolskiego dla Żyda Mośka o rabunku garców gorzałczanych przez Partykę i Macala podczas trwogi tatarskiej",
     "Moszek (Żyd), Jakub Wolski [Wolak?], Partyka, Macal, Tomasz Zając, Orzechowski [?]",
     "-",
     "Zaprzysiężone zeznanie mieszczanina Jakuba Wolskiego [Wolaka?] na rzecz Żyda Mośka, opisujące ucieczkę mieszkańców Kraśnika podczas trwogi od Tatarów i niesienie przez Partykę oraz Macala w płachtach i workach garców gorzałczanych i naczyń z domu Żyda Mośka.",
     """[fol. 95r]
Testimonium ex p[ar]te Infid[elis] Moszko Iud[aei].
1mus [Testis] Jakub Wolski [Wolak?] Mieszczanin Kraśnicki zeznał pod przysięgą: Podczas trwogi przyszłey od Tatarow, gdy ludzie uciekali z miasta, widział przed Stolarzem i Kołodziejem Partykę i Macala niosących w płachtach i workach garce gorzałczane i dwoje naczyń z domu Żyda Mośka (wzmiankowani Tomasz Zając i Orzechowski [?])."""),

    (194, "fol. 95v (87v / 95v)", "1674–1679",
     "Zeznanie W. Butki dla Żyda Mośka; Żyd Moszko vs G. Wolak (koła od wozu) i vs Macal (garce gorzałczane)",
     "Jakub Wolski [Wolak?], Wojciech Butka, Partyka, Macal, Winiarka Kołodziejowa, Moszek (Żyd), Grzegorz Wolak, Maciej Żydowski [?]",
     "-",
     "Dokończenie zeznania Jakuba Wolskiego oraz zeznanie drugiego świadka Wojciecha Butki dla Żyda Mośka o pobycie Partyki i Macala u Winiarki Kołodziejowej po trwodze; dylacje w sprawach Żyda Mośka przeciw Grzegorzowi Wolakowi (o koła od wozu) i przeciw Macalowi (o garce gorzałczane).",
     """[fol. 95v]
[...] widziałem bardzo dobrze że oni te garce które u Mośka...
2dus Testis Wojciech Butka zeznał, że w piątek wieczorem po trwodze widział u Winiarki Kołodziejowej Partykę i Macala pytających o żyto ze wsi.
Inter eundem Actorem [Moszko] et Gregorium Wolak Citatum: o koła od wozu zabrane podczas ucieczki, dylacja.
Inter eundem Actorem Iudaeum et Macal Citatum: o zabranie garców gorzałczanych podczas ucieczki, dylacja."""),

    (195, "fol. 96r (88 / 96)", "1674",
     "P. Różyński vs G. Stryjowski (1674 r.); kontumacja M. Brzęczka; protestacja P. Różyńskiego i zeznanie J. Sobola o bójce w gospodzie",
     "Sołtysowski, Paweł Różyński, Grzegorz Stryjowski [Strzegowski?], Maciej Brzęczek [Brezaczek?], Jan Kresowski (woźny), Jakub Sobol",
     "-",
     "Dokończenie wpisu z poprzedniej karty (wzmiankowany Sołtysowski); sprawa Pawła Różyńskiego przeciw Grzegorzowi Stryjowskiemu o pobicie i zniesławienie oraz protestacja Różyńskiego; kontumacja Macieja Brzęczka według relacji woźnego Jana Kresowskiego; sesja przed św. Janem Chrzcicielem 1674 r.: zeznanie przedmieszczanina Jakuba Sobola dla Pawła Różyńskiego o bójce w gospodzie.",
     """[fol. 96r]
[...] wzmiankowany Sołtysowski.
Inter Paulum Różyński Actorem et Gregorium Stryjowski [Strzegowski?] Citatum (1674): o pobicie i zniesławienie, dylacja.
Mathias Brezaczek [Brzęczek?] Contumax ex Instantia Ioanni... (relacja woźnego Jana Kresowskiego).
Protestatio Paulus Różyński contra Stryjowski: o zniewagę na urzędzie przed burmistrzem.
Actum Crasnicii Feria 2da ante Festum S. Ioannis Anno Dni 1674.
Testimonium ex parte Pauli Różyński: Iacobus Sobol anteoppidanus zeznał o bójce w gospodzie przy strzelaniu z udziałem Pawełka i Stryjowskiego."""),

    (196, "fol. 96v (88v / 96v)", "1674–1678",
     "Dokończenie zeznań dla P. Różyńskiego; J. Smoczek vs J. Wojtalik; dwie sprawy A. Panka vs T. Jaszek o zabranie 45 snopów żyta i owsa na polu",
     "Jan Różyński, Paweł Różyński, Grzegorz Stryjowski, Jan Smoczek [Smoszek?], Jakub Wojtalik, Andrzej Panek, Tomasz Jaszek [Jasiek?]",
     "45 snopów żyta",
     "Dokończenie zeznań (Jan Różyński) i dylacja w sporze Pawła Różyńskiego z Grzegorzem Stryjowskim; dylacja Jana Smoczka z Jakubem Wojtalikiem; dwie dylacje w procesie Andrzeja Panka przeciw Tomaszowi Jaszkowi o skradzione na polu 45 snopów żyta i owsa.",
     """[fol. 96v]
[...] Jan Różyński zeznał o zajściu z synami Pawła Różyńskiego.
Inter eundem Paulum Różyński Actorem et Gregor[ium] Stryjowski Citat[um]: odłożono do środy.
Inter Ioannem Smoczek [Smoszek?] Actorem et Iacobum Wojtalik Citatum: dylacja na świadków do środy.
Inter Andream Panek Actorem et Thomam Jaszek [Jasiek?] Citatum: o skradzione 45 snopów żyta, dylacja na świadków.
Inter Andream Panek et Thomam Jaszek Citatum: druga sprawa o 45 snopów żyta i owsa na polu."""),

    (197, "fol. 97r (89 / 97)", "1678",
     "Sesja po św. Marcinie 1678 r.: zeznania M. Słabka (dla A. Panka) i parobka G. Kłopotka (dla T. Jaszka) w sprawie 45 snopów żyta i owsa",
     "Andrzej Panek, Tomasz Jaszek [Jasiek?], Maciej Słabek [Stabek?], Grzegorz Kłopotek (parobek T. Jaszka)",
     "-",
     "Dokończenie dylacji z poprzedniej karty; sesja z piątku po św. Marcinie 1678 r.: przeciwstawne zeznania Macieja Słabka na rzecz Andrzeja Panka (widział wywóz żyta i owsa z pola Panka) oraz parobka Grzegorza Kłopotka na rzecz Tomasza Jaszka (wozili wyłącznie własne zboże Jaszka); kolejna dylacja na stawienie żony i dziewki Panka.",
     """[fol. 97r]
[...] dylacja w sprawie A. Panka z T. Jaszkiem.
Actum Crasnicii coram Off[ici]o Advocat[i] et Scab[inorum] Iurat[orum] Feria 6ta post Festum S. Martini Anno 1678.
Testimonium ex parte Andreae Panek: Maciej Słabek [Stabek?] zeznał pod przysięgą, że widział jak Jaszek wiózł z pola Panka żyto i owies.
Testimonium ex parte Thomae Jaszek: Grzegorz Kłopotek parobek Jaszka zeznał, że wozili z gospodarzem własne żyto i owies, a z pola Panka nie brali.
Inter Andream Panek et Thomam Jaszek Citat[um]: dylacja na stawienie żony i dziewki do poniedziałku."""),

    (198, "fol. 97v (89v / 97v)", "1678",
     "M. Skrzypek vs T. Jaszek (żyto przy miedzy Wójtowskiej); M. Potocki vs M. Skrzypek; zeznanie T. Jajczyka dla J. Smoczka (40 złp)",
     "Maciej Skrzypek, Tomasz Jaszek, Marcin Potocki, Jan Smoczek [Smoszek?], Tomasz Jajczyk, Jakub Wojtalik",
     "40 złp",
     "Sprawa Macieja Skrzypka przeciw Tomaszowi Jaszkowi o zabranie żyta przy miedzy Wójtowskiej; spór Marcina Potockiego przeciw Maciejowi Skrzypkowi o porwanie rzeczy z komory; zaprzysiężone zeznanie Tomasza Jajczyka na rzecz Jana Smoczka w sprawie długu 40 złp u Wojtalika.",
     """[fol. 97v]
Inter Mathiam Skrzypek Actorem et Thomam Jaszek Citat[um]: o zabranie żyta z pola przy miedzy Wójtowskiej, dylacja.
Inter Martinum Potocki Actorem et Mathiam Skrzypek Citat[um]: o porwanie rzeczy z komory, dylacja do poniedziałku.
Testimonium ex parte Ioannis Smoczek: Thomas Jajczyk zeznał pod przysięgą, że w domu Wojtalika obiecano zapłacić 40 złp w ratach."""),

    (199, "fol. 98r (90 / 98)", "1678",
     "Wyrok chłosty (30 plag) za kradzież sukni z komory; sesja przed św. Marcinem 1678 r.: W. Wardęga vs M. Stadnicki, W. Kieleński i B. Rodzonek; zeznanie T. Dębskiego dla A. Panka",
     "Wojciech Wardęga, Marcin Stadnicki, Wawrzyniec Kieleński [?], Bartłomiej Rodzonek, Madeyczyk, Andrzej Panek, Tomasz Dębski [?], Tomasz Jaszek",
     "30 plag",
     "Wyrok skazujący na 30 plag i zwrot sukni z komory; sesja ze środy przed św. Marcinem 1678 r.: dylacja w sprawie Wojciecha Wardęgi przeciw Marcinowi Stadnickiemu, Wawrzyńcowi Kieleńskiemu i Bartłomiejowi Rodzonkowi o szkodę w owsie; zeznanie parobka Tomasza Dębskiego na rzecz Andrzeja Panka o zabraniu snopów przez parobka Jaszka.",
     """[fol. 98r]
Sub Eodem Actu: ponieważ obwiniony fermiter negat kradzież sukni z komory, ma być karany trzydziestu plag (30 plag) z nakazem zwrotu sukni.

Actum Crasnicii coram Off[ici]o Advocat[i] et Scab[inorum] Iurat[orum] Crasn[icensium] Feria Quarta ante Festum S. Martini Episcopi prox[ima] Anno 1678.
Inter Albertum Wardęga Actorem et Martinum Stadnicki et Laurent[ium] Kieleński [?] et Bartholom[aeum] Rodzonek Citatos: o szkodę w owsie (wzmiankowany Madeyczyk), dylacja do poniedziałku.
Testimonium ex parte Andreae Panek: Tomasz Dębski [?] zeznał, że orząc na polu widział jak Jaszek wiózł owies z pola Panka."""),

    (200, "fol. 98v (90v / 98v)", "1678",
     "Zeznanie W. Dudka dla T. Jaszka (45 snopów żyta i owsa); nakaz stawienia parobka Jaszka; kontumacja Jana Okunia vs M. Skrzypek",
     "Tomasz Jaszek, Wawrzyniec Dudek, Jakub Kłopot, Andrzej Panek, Jan Okuń [?], Maciej Skrzypek",
     "45 snopów żyta",
     "Zeznanie Wawrzyńca Dudka na rzecz Tomasza Jaszka (widział dwa wozy ze zbożem z udziałem Żyda i Jakuba Kłopota, ale Jaszek woził własne zboże); nakaz sądu w procesie Andrzeja Panka vs Tomasz Jaszek o 45 snopów żyta (stawienie parobka w poniedziałek); kontumacja Jana Okunia z instancji Macieja Skrzypka.",
     """[fol. 98v]
Testimonium ex parte Thomae Jaszek.
Wawrzyniec Dudek zeznał pod przysięgą, że w sobotę w nocy parobek Jaszkowy prowadził dwa wozy ze zbożem (żyto i owies), a na drugim wozie był Żyd i Jakub Kłopot, lecz Jaszek woził swoje zboże.
Inter Andream Panek Actorem et Thomam Jaszek Citatum: o 45 snopów żyta, nakaz stawienia parobka w poniedziałek.
Ioannes Okuń [?] Contumax ex Instantia Mathiae Skrzypek.""")
]

for nr, pag, rok, opis, osoby, kwoty, regest, trans in raw_scans:
    if any(x in opis.lower() for x in ["dekret", "wyrok", "proces", "bójk", "pobic", "kradzież", "skarga", "kontumac", "chłost", "rabun", "areszt", "fałszyw", "zniewag", "czary"]):
        kat = "Sądownictwo i Sprawy Karne"
    elif any(x in opis.lower() for x in ["kontrakt", "sprzedaż", "dług", "złp", "oblat", "przysięg"]):
        kat = "Gospodarka, Obrót i Podatki"
    else:
        kat = "Akta Miejskie i Rodzinne"

    main_data.append({
        "nr_skanu": nr,
        "strona_pagina": pag,
        "data_rok": rok,
        "kategoria": kat,
        "opis_pozycji": opis,
        "osoby_podmioty": osoby,
        "kwoty_miary": kwoty,
        "regest": regest,
        "transkrypcja": trans,
        "link_swa": LINK_SWA,
        "sygnatura": SYGN
    })

assert len(main_data) == 200, f"Blad: oczekiwano 200 skanow, jest {len(main_data)}"

with open("main_data_j21_part8.json", "w", encoding="utf-8") as f:
    json.dump(main_data, f, ensure_ascii=False, indent=2)

print(f"Zapisano main_data_j21_part8.json: {len(main_data)} skanow.")
