# -*- coding: utf-8 -*-
import json

with open("main_data_j21_part4.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

assert len(main_data) == 100, f"Oczekiwano 100 skanow, jest {len(main_data)}"

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6989934"
SYGN = "35/40/0/1/21"

raw_scans = [
    (101, "fol. 49r (41 / 49)", "1672",
     "Sesja w dzień św. Agaty 1672 r.: M. Kowalczyńska vs J. Pieniążek; zeznania dla A. Zdeba (wieprz M. Dubielowica); wyrok B. Rodzonek vs S. i Z. Majerowscy",
     "Marianna Kowalczyńska, Jan Pieniążek, Błażej Kołodziejczyk, Bartosz Wielicki [Winiączek?], Adam Zdeb [Zdebik?], Samuel Winiarz [Winiarski?], Błażej Zdebik, Matys Jabłonic [Jabłoński?], Michał Dubielowic (rajca), Jan Brzękowski [Brzękowic?], Stanisław Biały, Jerzy Targosz, Marianna Kukułkowa [Kukułka?], Stanisław Majerowski, Zuzanna Majerowska, Katarzyna Szwedowa, Jakub (bedel), Bartłomiej Rodzonek, Benedykt Nowak",
     "-",
     "Sesja z piątku w dzień św. Agaty 1672 r.: sprawa Marianny Kowalczyńskiej przeciw Janowi Pieniążkowi o najem roli; dylacje Błażeja Kołodziejczyka, Jana Brzękowskiego i Jerzego Targosza; trzy zeznania (Samuela Winiarza stolarza, Błażeja Zdebika i Matysa Jabłonica) dla Adama Zdeba oraz zeznania bedela Jakuba i Benedykta Nowaka dla rajcy Michała Dubielowica w sprawie wieprza; obszerny wyrok w procesie Bartłomieja Rodzonka z żoną przeciw Stanisławowi i Zuzannie Majerowskim.",
     """[fol. 49r]
Actum Feria 6ta ipso die S. Agathae Virginis et Martyris prox[ima] 1672.
Inter Mariannam Kowalczyńską Actricem et Ioannem Pieniążek Citt[atum]. Michael Dei Gratia Rex Poloniae. Ponieważ Pozwany nie zapiera się że rolę naimował i arendował Aktorce, Sąd nakazał do środy zapłacić.
Inter Blasium Kołodziejczyk actorem et Bartosz Wielicki [Winiączek?] Citt[atum]. Dilatio do środy.

Testimonium pro parte Adami Zdebik [Zdeb?].
1mus Testis Samuel Winiarz [Winiarski?] Stolarz: zeznał, że Adam Zdebik nie uderzył ani się nie wadził.
2dus Testis Błażej Zdebik: zeznał, że Adam był w domu, widział jak P. Dubielowic wziął wieprza.
3tius Testis Matys Jabłonic [Jabłoński?]: zeznał o wieprzu u Adama Zdeba, że to jego własny.

Inter Ioannem Brzękowski [Brzękowic?] Actorem et Stan[islaum] Biały Citt[atum]. Dilatio.
Inter Jerzy Targosz Actorem et Marianam Kukułkową [Kukułka?] Citt[atam]. Mają się zgodzić do poniedziałku.
Testimonia ex parte Stan[islai] Majerowski: Katarzyna Szwedowa zeznała o kłótni między Maryną a Rodzonkową.
Testimonium ex parte Michaelis Dubielowic Consulis Crasnicensis: Providus Iacobus Bedellus zeznał o wieprzu P. Dubielowica u Adama Zdeba.

Inter Bart[olomaeum] Rodzonek cum consorte Actores et Stan[islaum] Majerowski cum Zuzanna coniuge Citt[atos].
In causa et actione iudiciaria inter partes... Sąd nakazał zapłatę kosztów, przeprosiny i przysięgę.
2dus testis Bedellus Iacobus oraz H[onestus] Bene[dictus] Nowak: zeznania w sprawie wieprza P. Dubielowica."""),

    (102, "fol. 49v (41v / 49v)", "1672",
     "Uwolnienie A. Zdeba (wieprz M. Dubielowica); przysięga S. Kilianka; sesja w dzień św. Scholastyki 1672 r.: manifestacja K. Troickiego o podpalenie przez dziewkę z namowy Balaja",
     "Michał Dubielowic, Adam Zdeb [Zdebik?], Balajowa, Błażej Kołodziejczyk, Sebastian Kilianek, Tomasz Taiczykowic, Paweł Tonkowski, Łukasz Pacanowski, Sebastian Pacanowski, Krzysztof Troicki, Balaj",
     "-",
     "Wyrok uwalniający Adama Zdeba z pozwu rajcy Michała Dubielowica o wieprza; dylacja Balajowej z Błażejem Kołodziejczykiem; przysięga Sebastiana Kilianka przeciw Tomaszowi Taiczykowicowi; sesja z 10 II 1672 r. (św. Scholastyki): sprawa Pawła Tonkowskiego przeciw Łukaszowi Pacanowskiemu o fartuszek i chustki oraz manifestacja Sebastiana Pacanowskiego, Pawła Tonkowskiego i Krzysztofa Troickiego przeciw podpalaczce z namowy Balaja, która spaliła dom Troickiego w Kraśniku.",
     """[fol. 49v]
1672. Inter Fam[atum] Michaelem Dubielowic Actorem et Adamum Zdebik Citt[atum] Decretum.
Liber ab impetitione Actoris pronunciatur.
Inter Balajowam actricem et Blasium Kołodzieyczyk citt[atum] Dilatio.
Iuramentum Seb[astiani] Kilianek con[tra] Thomam Taiczykowic. Sebastian Kilianek złożył przysięgę według dekretu i został uwolniony.

Actum Feria quarta ipso die festi S. Scolasticae V[irginis] 1672.
Inter H[onestum] Paulum Tonkowski et Famatum... Actores et Lucam Pacanowski cum coniuge eius Citt[atos].
Sprawa o fartuszek i chustki wzięte w domu P. Tonkowskiego; dylacja na inkwizycję.

Manifestatio Sebastiani Pacanowski et Pauli Tonkowski fratris...
H[onestus] Christophorus Troicki złożył manifestację przeciw podpalaczce [Agnieszce], iż porwała się i podpaliła dom Krzysztofa Troickiego w Kraśniku, a przed urzędem wyznała, że z namowy Balaja i jego żony podpaliła dom."""),

    (103, "fol. 50r (42 / 50)", "1672",
     "Dokończenie manifestacji K. Troickiego (tortury i udział Balaja); protestacja Sz. Wiązkowica vs T. Łążkowic; sesja po św. Walentym 1672 r. (S. Nawrocki vs T. Paichowic; G. Fox vs T. Łążkowic)",
     "Krzysztof Troicki, Balaj, Łapka, Szymon Wiązkowic (rajca), Tomasz Łążkowic (kuśnierz), Stanisław Nawrocki, Tomasz Paichowic (kuśnierz), Grzegorz Fox (rajca), Anna Foxowa",
     "300 złp, 16 złp, 30 grzywien",
     "Dokończenie manifestacji Krzysztofa Troickiego o podpalenie (badanie na torturach i namowa Balaja); protestacja rajcy Szymona Wiązkowica przeciw kuśnierzowi Tomaszowi Łążkowicowi; sesja po św. Walentym 1672 r.: wyroki w sprawach Stanisława Nawrockiego przeciw kuśnierzowi Tomaszowi Paichowicowi (o 16 złp i 30 grzywien pod groźbą wieży) oraz Grzegorza i Anny Foxów przeciw Tomaszowi Łążkowicowi.",
     """[fol. 50r]
1672. [...] przyznać kto ją namówił do zapalenia ognia... gdzie na tortury dana nie przyznała... że z namowy Balaja dom zapaliła; wzmiankowany P. Łapka.

Actum Heri et Hodie.
Protestatio Fam[ati] Simeonis Wiązkowic con[tra] Thomam Łążkowic pellionem.
Protestacja rajcy Szymona Wiązkowica przeciw kuśnierzowi Tomaszowi Łążkowicowi o zł 300 [?] i dekret.

Actum Crasnicy coram Officio Advocatiali et Scabinali Feria 4ta post festum S. Valentini Martyris prox[ima] Anno 1672.
Inter Stan[islaum] Nawrocki Actorem et Thomam Paichowic pellionem Citt[atum]. O dług zł 16, wyrok nakazujący zapłatę.
Inter Fam[atum] Gregorium Fox et Annam Consortem Actrices et Thomam Łążkowic Citt[atum] Decretum. Nakaz zapłaty długu kuśnierza Łążkowica dla Grzegorza Foxa i żony Anny.
Inter Stan[islaum] Nawrocki Actorem et Thomam Paichowic... Decretum. W sprawie o zł 16 i 30 grzywien; Paichowic ma zapłacić lub iść do wieży (in publicam turrim)."""),

    (104, "fol. 50v (42v / 50v)", "1672",
     "M. Kępka vs B. Kępka (40 złp); M. Sitarski vs T. Paichowic; sesja po Septuagesima 1672 r.: T. Paichowic vs Sz. Więzikowic (40 złp); wyrok B. Kołodziejczyk vs Maryna Balajowa",
     "Maciej Kępka, Bartłomiej Kępka, Marcin Sitarski, Tomasz Paichowic, Stanisław Balajowski [Balajowic?], Szymon Więzikowic, Błażej Kołodziejczyk, Maryna Balajowa, Jan Balaj",
     "40 złp, 2 grzywny",
     "Wyrok dla Macieja Kępki przeciw stryjecznemu Bartłomiejowi Kępce o 40 złp na wykup roli; przysięga Tomasza Paichowica przeciw Marcinowi Sitarskiemu; kontumacja Stanisława Balajowskiego; sesja z piątku po Septuagesima 1672 r.: wyrok dla Tomasza Paichowica przeciw Szymonowi Więzikowicowi oraz finałowy wyrok w sprawie Błażeja Kołodziejczyka przeciw Marynie żonie Jana Balaja za oszczercze pomówienie o podpalenie (2 tygodnie więzienia, grzywna i zwrot kosztów).",
     """[fol. 50v]
Inter Math[iam] Kępka Actorem et Barthol[omaeum] Kępka patruelem eius Citt[atum]. O zł 40 pożyczonych na wykup roli, nakaz zapłaty.
Inter Fam[atum] Martinum Sitarski Actorem et Thomam Paichowic Citt[atum]. Sąd dopuścił przysięgę oczyszczającą.
Protestatio Fam[ati] Martini Sitarski contra Thomam Paichowic.
Contumacia Stan[islai] Balajowskiego [Balajowica?] ex p[ar]te Fam[ati] Blasii Kołodzieyczyk.

Actum Crasnicy Feria 6ta post Dnicam Septuagesimam prox[ima] Anno 1672.
Inter Thomam Paichowic Actorem et Simonem Więzikowic Citt[atum] Decretum. Spór o zł 40 i areszt, wyrok na korzyść Paichowica.
Inter Blasium Kołodzieyczyk Actorem et Ioannis Balai Marinam Consortem eius Citt[atam].
Sąd wójtowsko-ławniczy uznał Marynę Balajową za winną oszczerstwa przeciw Błażejowi Kołodziejczykowi i jego żonie, skazując ją na 2 tygodnie więzienia (in carcerem per duas hebdomadas), grzywnę urzędową, publiczne przeprosiny i zwrot kosztów."""),

    (105, "fol. 51r (43 / 51)", "1673",
     "Sesje z VI 1673 r.: wyrok spadkowy Katarzyny Kiliankowej vs Wojciech Kilian (100 złp, 15 kóp żyta, inwentarz); S. Mazianowski vs J. Wilczek i J. Lisek (poręka)",
     "Katarzyna Kiliankowa, Wojciech Kilian, Sebastian Kilianek (zm.), Maciej Kilianek (zm.), Sebastian Mazianowski [Mazianowicz?], Jan Wilczek, Jakub Lisek, Maciej Wilczek",
     "100 złp, 15 kóp żyta",
     "Sesja ze środy i piątku przed św. Janem Chrzcicielem 1673 r.: obszerny wyrok spadkowy w sprawie Katarzyny Kiliankowej (matki śp. Sebastiana Kilianka) przeciw Wojciechowi Kilianowi i jego żonie o parę wołów, krowę, klacz, wóz, pług, radło, brony, 100 złp długu u Żydów po śp. mężu Macieju oraz 15 kóp żyta; sesja przed św. Piotrem i Pawłem 1673 r.: spór Sebastiana Mazianowskiego przeciw Janowi Wilczkowi i Jakubowi Liskowi jako rękojmiom za Macieja Wilczka.",
     """[fol. 51r]
Actum Crasnicii Feria quarta ante festum Nat. S. Ioannis Baptistae prox[ima] 1673.
Inter Catharinam Kiliankową Actricem et Albertum Kilian consortem eius Citt[atos]. Limitata causa ad Feriam Sextam.

Actum Feria Sexta ante Festum Nat. S. Ioannis Baptistae prox[ima] 1673.
W sprawie toczącej się przez Aktorkę Katarzynę Kiliankową matkę męża swego nieboszczyka Kilianka pozwanych o zabranie pary wołów, krowy, klaczy, woza, pługa, radła, bron... Sąd wójtowski i ławniczy rozstrzyga podział inwentarza, 100 złp długu u Żydów z gruntu po nieboszczyku Macieju oraz 15 kóp żyta.

Actum Feria 2da ante Festum SS. Petri et Pauli Aplorum prox[ima] 1673.
Inter Sebastianum Mazianowski [Mazianowicz?] Actorem et Ioannem Wilczek ac Iacobum Lisek fideiussores Matthiae Wilczek Citt[atos]. Spór o porękę za dług Macieja Wilczka."""),

    (106, "fol. 51v (43v / 51v)", "1673",
     "J. Kulka vs P. Tokarz (kozy i Balaj); Bractwo Różańcowe vs W. Zwięglowicz; Smoczek vs Sz. Szczygieł; W. Szafankowic vs Sz. Sasiolski; J. Wilczek vs G. Wolak; kontrakt sprzedaży roli Grzebieniowskiej (60 złp)",
     "Jakub Kulka [Jan Kulka?], Piotr Tokarz, Balaj, Wojciech Zwięglowicz [Zwięzłowicz?], Poddubski [Poddębski?], Smoczek [Smoszek?], Szymon Szczygieł, Wojciech Szafankowic, Szymon Sasiolski [Jasielski?] alias Porecza, Jan Wilczek, Grzegorz Wolak, Regina Olechowa, Marcin Olech, Piotr Srebiński [?], Jakub Wardęszka",
     "60 złp",
     "Sprawa Jakuba Kulki przeciw Piotrowi Tokarzowi o dwie kozy i udział Balaja; nakaz okazania rejestru przez Wojciecha Zwięglowicza dla bractwa różańcowego; sprawa Smoczka przeciw Szymonowi Szczygłowi o żyto; spór Wojciecha Szafankowica przeciw Szymonowi Sasiolskiemu alias Poreczy o wycinanie drzew w sadzie; sprawa Jana Wilczka przeciw Grzegorzowi Wolakowi o pomówienie o kradzież jęczmienia w szpitalu; kontrakt sprzedaży ćwierci roli Grzebieniowskiej przez Reginę żonę Marcina Olecha Jakubowi Wardęszce za 60 złp.",
     """[fol. 51v]
Inter Ioannem [Iacobum] Kulka Actorem et Petrum Tokarz Citt[atum]. Jakub Kulka skarżył się na Piotra Tokarza o dwie kozy, przy czym Balaj jako złodziej był wzmiankowany.
Inter Procuratores SS. Rosarii Actores et Albertum Zwięglowicz [Zwięzłowicz?] Citt[atum]. Nakaz okazania rejestru i zapłaty P. Poddubskiemu [Poddębskiemu?].
Inter Smoczek [Smoszek?] Actorem et Simonem Szczygieł Citt[atum]. Nakaz oddania ćwiertni żyta na żniwa.
Inter Fam[atum] Albertum Szafankowic Actorem et Citt[atum] Simonem Sasiolski [Jasielski?] alias Porecza. Spór o wycinanie drzewa w sadzie i zabieranie płotów.
Inter Ioannem Wilczek et Consortem eius Actores et Gregorium Wolak Citt[atum]. Skarga o pomówienie żony o kradzież jęczmienia w szpitalu.

Contractus Venditionis Fundi certi inter Reginam Olechową Martini Olech Consortem ex una et Iacobum Wardęszka ex altera parte.
Regina z domu Srebiński [?] małżonka Marcina Olecha sprzedaje ćwierć roli zwanej Grzebieniowska Jakubowi Wardęszce za sześćdziesiąt złotych polskich (60 złp)."""),

    (107, "fol. 52r (44 / 52)", "1673",
     "Dokończenie kontraktu R. Olechowej (40 + 20 złp); areszty G. Szadzika i W. Bartoszka na rolę Grzebieniowską; wyrok M. Kępka vs M. Decek",
     "Regina Olechowa, Jakub Wardęszka, Grzegorz Szadzik, Wojciech Bartoszek, Zofia Bartoszkowa, Maciej Kępka, Marcin Decek [Dec?]",
     "40 złp, 20 złp, 30 złp",
     "Dokończenie kontraktu sprzedaży ćwierci roli Grzebieniowskiej (40 złp zapłacono, 20 złp na św. Bartłomieja 1674 r.); założenie aresztów na tę rolę przez Grzegorza Szadzika (o 30 złp długu) oraz Wojciecha i Zofię Bartoszków z tytułu prawa bliskości; wyrok w sprawie Macieja Kępki przeciw Marcinowi Deckowi za pobicie córki powoda (3 dni więzienia, przeprosiny i koszty).",
     """[fol. 52r]
[...] z rationem którego targu odebrała od kupca zł 40, a zł 20 ostatnia rata ma być oddana na św. Bartłomieja w roku 1674.

Gregorius Szadzik Arest[um] imponit super Residuitatem fundi suo quarta agri apud Iacobum Wardęszka.
Grzegorz Szadzik zakłada areszt na resztę raty u Jakuba Wardęszki o dług zł 30.

Albertus Bartoszek Arest[um] imponit super Venditionem quartae Agri Grzebieniowskiey.
Wojciech Bartoszek z małżonką Zofią zakładają areszt na ćwierć roli Grzebieniowskiej z racji bliskości.

Inter Mathiam Kępka Actorem et Martinum Decek [Dec?] Citt[atum].
W sprawie o pobicie córki przez pozwanego: skazany na więzienie trzydniowe, przeprosiny i nakłady prawne."""),

    (108, "fol. 52v (44v / 52v)", "1673",
     "Najazd chorągwi starosty wolbromskiego na Kraśnik (25 VI 1673 r.): znieważenie uniwersału hetmańskiego, wybicie bramy i obdukcja ran W. Zydkowicza, K. Kędziory, T. Kochańskiego i J. Kamieńskiego",
     "Dobroski (namiestnik chorągwi), Psarski (starosta wolbromski), Zaleski, Dymitr Wiśniowiecki (hetman polny koronny), Wawrzyniec Zydkowicz (burmistrz), Sebastian Balusik (ławnik), Krzysztof Kędziora [Królik?], Tomasz Kochański, Jan Kamieński (kowal)",
     "-",
     "Dramatyczny protokół z 25 VI 1673 r. opisujący zbrojny najazd chorągwi starosty wolbromskiego Psarskiego pod dowództwem namiestnika Dobroskiego i sługi wojewodzińskiego Zaleskiego na Kraśnik: rzucenie o ziemię uniwersału hetmana polnego koronnego przez Dobroskiego, rozbicie kłódki w bramie miejskiej i rabunek miasta z dobytymi szablami; szczegółowa obdukcja uszkodzeń bramy i ran burmistrza Wawrzyńca Zydkowicza, Krzysztofa Kędziory, mieszczanina Tomasza Kochańskiego oraz kowala Jana Kamieńskiego.",
     """[fol. 52v]
Działo się w Kraśniku d. 25 Iunii Anno 1673.
Przyiechali na przod dnia wczorayszego rano chorągwie JM P. Psarskiego Starosty Wolbromskiego, ktorym Miasto wszelkie opatrzenie do żywności dało pilnie... Dnia dzisiejszego nie zważywszy na Uniwersał J.O. Księcia Jmci Hetmana Polnego Koronnego... gdy Pan Burmistrz Kraśnicki okazał Uniwersał, JM P. Dobroski namiestnik chorągwi cisnął go na ziemię, a żołnierze z dobytymi szablami odbili kłódkę w Bramie Mieyskiej, wrota rozbili i wpadli z chorągwią na Miasto rąbiąc i grabiąc...
Naprzód przed Bramą Miejską kłódka odbita i wrota wyważone.
Rany zaś takowe:
Naprzód P. Wawrzyńca Zydkowicza Burmistrza Kraśnickiego na głowie cięta rana i na palcach... przy czym byli ławnicy Sebastian Balusik...
Krzysztofa Kędziory [Królik?] rany niebezpieczne i pobity...
Pana Tomasza Kochańskiego mieszczanina kraśnickiego na prawej ręce pod pięścią rana krwawa, na lewej ręce dwie rany i na plecach cztery razy płazem...
Jana Kamieńskiego Kowala na głowie stłuczenie i na lewej ręce rana krwawa."""),

    (109, "fol. 53r (45 / 53)", "1673",
     "Dokończenie obdukcji ran po najeździe (K. Koziński, A. Macala, S. Częstkowski, Żydzi J. Horowicz i A. Necha); manifestacja S. Dzierżanowskiego o 332 czerwone złote (13 VI 1673 r.)",
     "Kazimierz Koziński, Andrzej Macala, Stanisław Częstkowski, Jakub Horowicz (Żyd), Abraham Necha [Neika?] (Żyd), Piotr Dzierżek, Marcin Kowalik (woźny), Zaleski, Psarski (starosta wolbromski), Stanisław Dzierżanowski, Jakub Dzierżanowski (burmistrz bełżycki), Grzegorz Dęmba (kowal), Michałowski",
     "332 czerwone złote",
     "Dokończenie obdukcji ofiar najazdu chorągwi starosty wolbromskiego z 25 VI 1673 r.: rany Kazimierza Kozińskiego, Andrzeja Macali, wdowca Stanisława Częstkowskiego oraz Żydów Jakuba Horowicza i Abrahama Nechy (z protestacją do akt grodzkich i trybunalskich przez szl. Piotra Dzierżka i woźnego Marcina Kowalika); manifestacja z 13 VI 1673 r. Stanisława Dzierżanowskiego (syna burmistrza bełżyckiego Jakuba Dzierżanowskiego) o odebranie mu w gospodzie u kowala Grzegorza Dęmby 332 czerwonych złotych do sekwestru i zabranie konia przez P. Michałowskiego.",
     """[fol. 53r]
[...] P. Kazimierza Kozińskiego na głowie stłuczenie, rana krwawa, czapka z głowy wzięta.
Andrzeja Macali na prawej stronie głowy rana i na prawej ręce stłuczenie, czapka zdartą.
Stanisława Częstkowskiego wdowca mieszczanina kraśnickiego ręka lewa stłuczona.
Niewiernego Jakuba Horowicza Żyda na głowie stłuczenie i na prawej ręce pod ramieniem rana krwawa.
Niewiernego Abrahama Nechy [Neika?] Żyda na głowie, szyi, plecach między łopatkami i lewym boku ciężkie rany krwawe, czapka zdartą.
Obducenci: szl. Piotr Dzierżek i woźny Marcin Kowalik protestują przeciw chorągwi JM P. Starosty Wolbromskiego i JM P. Zaleskiemu do akt grodzkich lubelskich i trybunalskich.

Manifestatio strony Czerwonych Złotych Dzierżanowskiemu odebranych.
Działo się w Kraśniku dnia 13 czerwca Roku Pańskiego 1673.
Przyjechał do Kraśnika Stanisław Dzierżanowski syn Sławetnego Jakuba Dzierżanowskiego Burmistrza Bełżyckiego i stanął gospodą u Grzegorza Dęmby Kowala, gdzie P. Michałowski sługa JM P. Zaleskiego odebrał od młodego Dzierżanowskiego czerwone złote w liczbie 332 (in Numero 332) do sekwestru zapieczętowane i na koniu jego pobiegł."""),

    (110, "fol. 53v (45v / 53v)", "1673",
     "Zwrot 332 czerw. zł Dzierżanowskiemu; Laudum Commune pospólstwa o pożyczce 600 złp u proboszcza na podymne i wyprawę wojenną; areszt G. Foxa i M. Dubielowica przeciw Zofii i Balajowej",
     "Michałowski, Feliks (Żyd), Stanisław Dzierżanowski, Jakub Dzierżanowski (burmistrz bełżycki), Wojciech Kurewic (burmistrz kraśnicki), Proboszcz kraśnicki, Grzegorz Fox (rajca), Michał Dubielowic (rajca), Zofia (siostra Błażeja), Błażejowa Kołodziejczykowa, Jan Świdnicki, Balajowa",
     "332 czerwone złote, 600 złp",
     "Dokończenie relacji o zwrocie 332 czerwonych złotych w Bełżycach w obecności Żyda Feliksa i sędziego ziemskiego lubelskiego; uchwała wspólna (Laudum Commune) obu urzędów, cechmistrzów, wójtów przedmiejskich i całego pospólstwa w domu burmistrza Wojciecha Kurewica (po św. Antonim 1673 r.) o zaciągnięciu 600 złp pożyczki u proboszcza kraśnickiego na podymne i wyprawę wojenną; areszt rajców Grzegorza Foxa i Michała Dubielowica (opiekunów wdowy Błażejowej Kołodziejczykowej) przeciw Zofii siostrze Błażeja, Janowi Świdnickiemu i Balajowej o kradzież krowy.",
     """[fol. 53v]
[...] a P. Michałowski na koniu Dzierżanowskiego wziąwszy z sobą Żyda Felixa do Bełżyc pobiegł... gdzie Jakub Dzierżanowski Burmistrz Bełżycki za kwitem odebrał czerwone złote przy bytności JM P. Sędziego Ziemskiego Lubelskiego.

Actum coram Off[ici]o Cons[ulari] et Advoc[atiali] in praesentia Communitatis ac Seniorum totius Communitatis Crasnicen[sis] Feria quinta post Festum S. Antonii de Padua Confessoris prox[ima] 1673.
Laudum Commune strony zaciągnienia długu na zapłacenie Podymnego i na Wyprawę Wojenną uchwalonego.
W domu Sławetnego P. Wojciecha Kurewica Burmistrza na ten czas rezydującego, za wspólnym zezwoleniem obu urzędów radzieckiego i wójtowskiego, starszych cechmistrzów, wójtów przedmiejskich i wszystkiego pospólstwa uchwalono pożyczyć u Wielebnego JM X. Proboszcza Kraśnickiego sumy złotych sześćset (600 złp) na zapłacenie Podymnego i wyprawę wojenną.

Actum Feria tertia ante Festum SS. Petri et Pauli Aplorum prox[ima] 1673.
Arestum impositum una cum Manifestatione Gregorii Fox et Michaelis Dubielowic Tutor[um] Zofiae...
Rajcy Grzegorz Fox i Michał Dubielowic opiekunowie Błażejowej Kołodziejczykowej oskarżają Zofię siostrę Błażeja i Jana Świdnickiego o kradzież krowy w domu Balajowej."""),

    (111, "fol. 54r (46 / 54)", "1673",
     "Dokończenie aresztu u Balajowej; W. Szafrankowicz vs Sz. Więcek o wycinanie sadu; proces Zofii Kołodziejczykowej vs Jan Grudzieńek o okradzenie skrzyni",
     "Grzegorz Fox, Michał Dubielowic, Balajowa, Zofia (siostra Błażeja), Wojciech Szafrankowicz, Szymon Więcek [Więzikowic?], Jędrzej Szymański, Zofia Kołodziejczykowa (wdowa), Jan Grudzieńek, Bartosz Grudzień",
     "-",
     "Dokończenie aresztu rajców Grzegorza Foxa i Michała Dubielowica w domu Balajowej; skarga Wojciecha Szafrankowicza przeciw Szymonowi Więckowi [Więzikowicowi?] o wycinanie drzew i zabieranie płotów w sadzie kupionym przed 20 laty od Jędrzeja Szymańskiego; sesja przed św. Piotrem i Pawłem 1673 r.: akt oskarżenia wdowy Zofii Kołodziejczykowej przeciw Janowi Grudzieńkowi (synowi kuśnierza Bartosza Grudnia) o okradzenie jej skrzyni z pieniędzy w złocie i monecie, pierścionka, dwóch krzyżyków srebrnych i korali.",
     """[fol. 54r]
[...] Tutorowie na tey krowie... w domu Balajowej areszt położyli.

Szafrankowicz [Wojciech] Actor contra Simonem Więcek [Więzikowic?].
Przed Urzędy i Akty Woytowskie i Ławnicze Kraśnickie stanąwszy Wojciech Szafrankowicz obywatel kraśnicki oskarżył Szymona Więcka o wycinanie drzew w sadzie jego własnym kupionym od Jędrzeja Szymańskiego przed lat dwudziestu i zabieranie płotów.

Actum coram Iudicio composito Feria tertia ante Festum SS. Petri et Pauli Aplorum prox[ima] Anno 1673.
Inter Zophiam Kołodzieyczykowa Viduam Actricem et Ioannem Grudzieńek inculpatum.
Stanąwszy oblicznie uczciwa Zofia Kołodziejczykowa wdowa mieszczka kraśnicka z asystencją opiekunów Grzegorza Foxa i Michała Dubielowica żałowała na obwinionego Jana Grudzieńka syna Bartosza Grudnia kuśnierza o kradzież ze skrzyni (podczas jej wyjazdu do Zamościa) pieniędzy w złocie i monecie, pierścionka złocistego, dwóch krzyżyków srebrnych i korali."""),

    (112, "fol. 54v (46v / 54v)", "1673",
     "Proces J. Grudzieńka (nakaz tortur i ułaskawienie od gardła na 30 plag pod pręgierzem i więzienie w Bramie Krakowskiej)",
     "Zofia Kołodziejczykowa, Jan Grudzieńek, Pańkowa (wdowa), Tomasz Paichowic, Bartosz Grudzień",
     "30 plag",
     "Wigilia i piątek po św. Piotrze i Pawle 1673 r.: dalszy ciąg procesu kryminalnego Zofii Kołodziejczykowej przeciw Janowi Grudzieńkowi — dekret nakazujący badania na torturach (ad extraordinarias quaestiones od egzekutora pytany) w związku z oddaniem łupu u Pańkowej i Tomasza Paichowica, a następnie wyrok końcowy, w którym sąd (na prośbę duchowieństwa i zacnych osób) daruje mu gardło, skazując na 30 plag pod pręgierzem miejskim i więzienie.",
     """[fol. 54v]
Actum Feria 5ta in Vigilia SS. Petri et Pauli Aplorum prox[ima] 1673.
Zofia Kołodziejczykowa wdowa przeciwko Janowi Grudzieńkowi.
Gdy obwiniony Jan Grudzieńek przyznał się do części rzeczy i oddania ich u Pańkowej wdowy i Tomasza Paichowica, sąd skazuje go ad extraordinarias quaestiones, na których ma być od Executora pytany.

Actum Feria Sexta post Festum SS. Petri et Pauli Aplorum prox[ima] 1673.
Inter Zophiam Viduam Kołodzieyczykowa Actricem et Ioannem Grudzieńek inculpatum.
Sąd niniejszy Wójtowski wspólnie z Urzędem Radzieckim... lubo obwiniony na gardło zasłużył, jednak na prośby duchowieństwa i zacnych osób daruje mu gardło, skazując pod Pręgą Miejską na 30 plag, zwrot rzeczy i więzienie."""),

    (113, "fol. 55r (47 / 55)", "1673",
     "12 niedziel więzienia w Bramie Krakowskiej dla J. Grudzieńka; wywołanie z miasta paserki Zofii Janowej; skarga M. Oraśkowicowej vs P. Muszka",
     "Jan Grudzieńek, Bartosz Grudzień, Zofia Kołodziejczykowa, Zofia Janowa (wdowa), Monika Oraśkowicowa [Orzechowicowa?], Piotr Muszka",
     "12 niedziel więzienia",
     "Dokończenie wyroku na Jana Grudzieńka (12 niedziel w Bramie Krakowskiej i zakaz przyjmowania go przez ojca Bartosza Grudnia); dekret instygatora i Zofii Kołodziejczykowej skazujący paserkę wdowę Zofię Janową zaocznie na infamię i wywołanie z miasta; skarga wdowy Moniki Oraśkowicowej przeciw przedmieszczaninowi Piotrowi Muszce o kradzież sukni, żupana i żyta.",
     """[fol. 55r]
[...] skazany jest od Sądu na więzienie niedziel dwanaście w Bramie Krakowskiej, a ojciec Bartosz Grudzień nie ma go przy sobie trzymać pod karą wygnania z miasta.

Inter Instigatorem Iudicii et eius delatores Honestam Zophiam Kołodzieyczykowa Viduam et Bartolomeum Grudzień et Zophiam Viduam dictam Janowa Contumacem inculpatam.
Wdowa Zofia Janowa przechowująca skradzione przez Jana Grudzieńka złoto i kosztowności, trzykrotnie wołana i niestawająca się, skazana na infamię, zwrot rzeczy i wywołanie z miasta.

Honesta Monica Oraśkowicowa [Orzechowicowa?] Vidua Contra Petrum Muszka.
Skarżyła się Monika Oraśkowicowa wdowa na przedmieszczanina Piotra Muszkę o kradzież sukni, żupana i żyta z pieca."""),

    (114, "fol. 55v (47v / 55v)", "1673",
     "50 plag pod pręgierzem dla P. Muszki; ugoda J. Wilczka z G. Wolakiem (10 grzywien vadium); T. Kochański vs młynarz W. Łaziński o otwarcie furtki podczas najazdu żołnierzy",
     "Monika Oraśkowicowa [Orzechowicowa?], Piotr Muszka, Jan Wilczek, Grzegorz Wolak, Tomasz Kochański, Wojciech Łaziński (młynarz), Stanisław Psarski (starosta wolbromski)",
     "50 plag, 10 grzywien",
     "Wyrok na Piotra Muszkę za kradzież u Moniki Oraśkowicowej (darowanie gardła za wstawiennictwem aktorki, 50 plag pod pręgierzem na kaźni, 10 grzywien winy i opłata kata); ugoda Jana Wilczka z Grzegorzem Wolakiem pod vadium 10 grzywien i 4 niedziele więzienia; sesja po Nawiedzeniu NMP 1673 r.: uwolnienie młynarza Wojciecha Łazińskiego po przysiędze z pozwu Tomasza Kochańskiego o rzekome otwarcie furtki przy młynie podczas najazdu chorągwi starosty wolbromskiego.",
     """[fol. 55v]
[...] Piotr Muszka dobrowolnie przyznał się; sąd za wstawiennictwem aktorki daruje gardło, skazuje aby był pod pręgą plag pięćdziesiąt na kaźni bity, grzywien 10 oddał i koszta na kata.

Inter Ioannem Wilczek et consortem eius Actores et Gregorium Wolak Citt[atum] Complanatio.
Grzegorz Wolak przeprosił Jana Wilczka z małżonką pod vadium grzywien dziesięć i więzieniem niedziel cztery.

Actum coram Off[ici]o Advocat[i] et Scabinali Crasn[icensi] Feria 2da post Festum Visitationis B[eatae] M[ariae] Virg[inis] prox[ima] 1673.
Tomasz Kochański Actor Citatum Albertum Łaziński Molitorem.
Skarżył się aktor na Wojciecha młynarza, iż podczas najazdu chorągwi JM P. Starosty Wolbromskiego miał nie zawrzeć furtki przy młynie, przez co żołnierze wpadli i Kochańskiego porąbali. Młynarz przysiągł że furtki przed żołnierzami nie otwierał i został uwolniony."""),

    (115, "fol. 56r (48 / 56)", "1673",
     "Protestacja Żyda Feliksa vs D. Scrybowska; J. Budzik vs Z. Postrzygaczka (14 złp); K. Klecowa vs J. Sobolczyk; M. Dubielowic vs M. Skrzypek (20 złp); M. Cukielka vs W. Głuszek z Rzeczycy",
     "Feliks (Żyd), Dorota Scrybowska [Bambina?], Grzegorz Scrybowski, Michałowski, Zaleski, Jan Budzik, Zuzanna Postrzygaczka, Krystyna Klecowa [Kleczowa?], Józef Sobolczyk, Michał Dubielowic, Mateusz Skrzypek [?], Kiliankowa, Szymon Miedźwiedzek, Maciej Cukielka, Wawrzyniec Głuszek (z Rzeczycy), Proboszcz kraśnicki",
     "14 złp, 20 złp, 30 złp, 13 złp",
     "Protestacja Żyda Feliksa przeciw Dorocie żonie Grzegorza Scrybowskiego o publiczne zelżenie i pobicie w obecności P. Michałowskiego; sesja z piątku po Nawiedzeniu NMP 1673 r.: wyrok dla Jana Budzika przeciw Zuzannie Postrzygaczce (14 złp), wyrok dla Krystyny Klecowej przeciw Józefowi Sobolczykowi, ugoda Michała Dubielowica z Mateuszem Skrzypkiem o 20 złp za wieprza, sprawa Kiliankowej z Szymonem Miedźwiedzkiem o 30 złp; szczegółowa skarga Macieja Cukielki przeciw poddanemu z Rzeczycy Wawrzyńcowi Głuszkowi o kradzież żywności, 55 łokci płótna i gotówki.",
     """[fol. 56r]
Protestatio est Infidelis Felix Iudaeus Contra Honestam Dorotam Bambi[nę?] Consortem Gregorii Scrybowski.
Protestacja Żyda Feliksa przeciw Dorocie Scrybowskiej o publiczne zelżenie i pobicie w obecności P. Michałowskiego sługi JM P. Zaleskiego.

Actum Feria sexta post Festum Visitationis B.M.V. prox[ima] 1673.
Inter laboriosum Ioannem Budzik Actorem et Zuzannam Postrzygaczka Viduam citt[atam]. Nakaz zapłaty złp 14.
Inter Cristinam Clecowa [Kleczowa?] Viduam Actricem et Iosephum Sobolczyk Citt[atum]. Wyrok o zwrot krowy i zapłatę.
Inter Michaelem Dubielowicz Actorem et Matkiem Skrzypek [?] Consortem Citt[atos]. Ugoda o 20 złp za wieprza.
Inter Kiliankowa Viduam Actricem et Symonem Miedzwiedzek Citt[atum]. O 30 złp za ćwierć roli.

Inter Matthaeum Cukielka anteoppidanum Crasn[icensem] Actorem et inculpatum Laurentium Głuszek subditum de Rzeczyca.
Szczegółowy wykaz skradzionych rzeczy przez poddanego proboszcza kraśnickiego z Rzeczycy: słonina, sadło, masło, 30 łokci płótna konopnego białego, 25 łokci płótna zgrzebnego, złp 14 gotówką, suknia za złp 13."""),

    (116, "fol. 56v (48v / 56v)", "1673",
     "Skazanie W. Głuszka z Rzeczycy na śmierć na szubienicy (wspólnik Balaja); skarga W. Bartoszka vs J. Wardęszka o wykup roli Grzebieniowskiej",
     "Wawrzyniec Głuszek (z Rzeczycy), Maciej Cukielka, Wojciech Szumna (z Pasieki), Dzierżek, Balaj, Wojciech Bartoszek, Jakub Wardęszka, Maryna Olechowa, Piotr Grzebień (zm.)",
     "60 złp",
     "Dokończenie procesu kryminalnego przeciw Wawrzyńcowi Głuszkowi z Rzeczycy: skarga Wojciecha Szumny z Pasieki (poddanego JM P. Dzierżka) o kradzież krowy i klaczy w czasie najazdu wołoskiego oraz przyznanie się Głuszka do wspólnictwa ze straconym złodziejem Balajem — wyrok sądu skazujący Głuszka na śmierć przez powieszenie na szubienicy; początek procesu Wojciecha Bartoszka z żoną przeciw Jakubowi Wardęszce o prawo bliskości do ćwierci roli Grzebieniowskiej.",
     """[fol. 56v]
[...] Wojciech Szumna z Pasieki poddany JM P. Dzierżka skarżył się na Wawrzyńca Głuszka o kradzież krowy, półszorka i klaczy podczas najazdu wołoskiego. Głuszek przyznał się do wspólnictwa ze straconym złodziejem Balajem (osądzonego i już iustitiowanego Balaja). Sąd Wójtowski wspólnie z Urzędem Radzieckim skazuje Głuszka na śmierć przez powieszenie na szubienicy (ma bydź Smiercią Szubieniczną na Ukaranie innym karany).

Inter Albertum Bartoszek et Consortem eius Actores et Iacobum Wardęszka Citatum.
Wojciech Bartoszek z małżonką skarżą się na Jakuba Wardęszkę o kupno ćwierci roli Grzebieniowskiej od Maryny Olechowej z pominięciem ich prawa bliskości po zmarłym Piotrze Grzebieniu."""),

    (117, "fol. 57r (49 / 57)", "1673",
     "Wyrok przyznający W. Bartoszkowi wykup roli Grzebieniowskiej (60 złp); dekret komisarski S. Koniecpolskiego w sporze spadkowym Z. Zarzecznej z Bobowa vs M. Łysiak z Blinowa",
     "Wojciech Bartoszek, Jakub Wardęszka, Regina Olechowa, Stanisław Koniecpolski (starosta doliński), Zofia Zarzeczna (z Bobowa), Wawrzyniec Pawłowicz (z Bobowa), Maciej Łysiak (z Blinowa), Katarzyna Zarzeczna (zm.)",
     "60 złp, 40 złp, 20 złp",
     "Wyrok przyznający Wojciechowi Bartoszkowi z żoną prawo wykupu ćwierci roli Grzebieniowskiej od Jakuba Wardęszki za 60 złp; sesja przed św. Małgorzatą 1673 r.: wyrok z komisji J.W. Stanisława Koniecpolskiego starosty dolińskiego w sporze spadkowym Zofii Zarzecznej i jej syna Wawrzyńca Pawłowicza ze wsi Bobów przeciw Maciejowi Łysiakowi ze wsi Blinów po zmarłej Katarzynie (spis garderoby i nakaz mszy św. za duszę zmarłej).",
     """[fol. 57r]
[...] kondycja aby Bartoszek z małżonką swoją za tę ćwierć roli zł 60 Jakubowi Wardęszce oddał (40 złp i 20 złp na św. Bartłomieja 1674).

Actum Feria 2da ante Festum S. Margarithae Virg[inis] et Mart[yris] prox[ima] 1673.
Inter Laboriosam Zophiam Zarzeczna de Bobow et filium ei[us] Laurentium Pawłowicz Actores de Villa Bobow, et Laboriosum Mathiam Łysiak de Villa Blinow Citatum.
W sprawie z komisji J.W. Pana Stanisława na Zamościu i Koniecpolu Koniecpolskiego Starosty Dolińskiego o spadek po zmarłej Katarzynie Zarzecznej (córce Zofii a żonie Macieja Łysiaka): podział ubrań (czapka karwabinowa z ogonkami, suknia spodnia z aksamitem), 20 złp w Stróży oraz nakaz odprawienia mszy św. za duszę zmarłej."""),

    (118, "fol. 57v (49v / 57v)", "1673",
     "K. Troyczak vs G. Lesik; ułaskawienie W. Głuszka z Rzeczycy od szubienicy na 60 plag pod pręgierzem i leżenie krzyżem w kościele; poręka gromad Rzeczycy i Pasieki",
     "Krzysztof Troyczak, Grzegorz Lesik [Leśnik?], Wawrzyniec Głuszek (z Rzeczycy), Jędrzej Maj, Jakub Maj, Szymon Krocik, Jakub Surmaczka, Wawrzyniec Krocik, Stanisław Szost, Jędrzej Kostka, Jan Kosień (wójt), Marcin Maruszek (woźny), Piotr Krupka, Wawrzyniec Skała, Stanisław Sałabuga",
     "60 plag",
     "Wyrok dla Krzysztofa Troyczaka przeciw Grzegorzowi Lesikowi; sesja ze środy przed św. Małgorzatą 1673 r.: ułaskawienie (Relaxatio Decreti) skazanego na szubienicę Wawrzyńca Głuszka z Rzeczycy na prośbę duchowieństwa i gromad wsi Rzeczyca i Pasieka — zamiana kary śmierci na 60 plag pod pręgierzem, leżenie krzyżem przed Wielkim Ołtarzem w kościele i przysięgę poręczoną przez dwudziestu kilku chłopów z Rzeczycy i Pasieki.",
     """[fol. 57v]
Inter Christophorum Troyczak Actorem et Gregorium Lesik [Leśnik?] Citt[atum]. Nakaz zwrotu ćwierci roli Krzysztofowi Troyczakowi.

Actum Feria 4ta ante Festum S. Margarithae Virg[inis] et Mart[yris] prox[ima] 1673.
Relaxatio Decreti contra Laurentium Głuszek Latronem.
Za instancją zacnych osób, duchowieństwa i całej gromady wsi Rzeczyca i Pasieka, sąd daruje skazanemu na śmierć szubieniczną Wawrzyńcowi Głuszkowi gardło, nakazując aby pod Pręgą publicznie sześćdziesiąt plag był karany, przed Wielkim Ołtarzem leżał krzyżem w niedzielę podczas mszy i wykonał przysięgę, że nigdy szkodzić nie będzie.

Iuramentum Laurentii Głusik de Rzeczyca in ca[usa] Ratham.
Przysięga Głuszka oraz poręka gospodarzy ze wsi Rzeczyca (Jędrzej Maj, Jakub Maj, Szymon Krocik, Jakub Surmaczka, Wawrzyniec Krocik, Stanisław Szost, Jędrzej Kostka, Jan Kosień wójt) i ze wsi Pasieka (Marcin Maruszek woźny, Piotr Krupka, Wawrzyniec Skała, Stanisław Sałabuga)."""),

    (119, "fol. 58r (50 / 58)", "1673",
     "Bunt chłopów na targu przeciw akcyzie (przed św. Małgorzatą 1673 r.): protestacja rajcy S. Nawrockiego przeciw Żydowi Sz. Joskowi arendarzowi blinowskiemu i zeznania świadków",
     "Stanisław Nawrocki (rajca), Szymon Josko (Żyd, arendarz blinowski), Wojciech Wróbel [Mikołajczyk?], Szymon Judzielski, Stanisław Krawczyk [Kacper?]",
     "-",
     "Sesja z poniedziałku przed św. Małgorzatą 1673 r.: protestacja rajcy Stanisława Nawrockiego przeciw Żydowi Szymonowi Joskowi arendarzowi blinowskiemu o podburzanie chłopów na targu w Kraśniku przeciw płaceniu akcyzy i pobicie poborcy aż do ucieczki do kościoła; trzy zaprzysiężone zeznania świadków naocznych (Wojciecha Wróbla, mieszczanina Szymona Judzielskiego i Stanisława Krawczyka).",
     """[fol. 58r]
Actum Crasnicii coram Iudicio Advocat[i] et Scab[inorum] Iur[atorum] Crasnicen[sium] Feria Secunda ante Festum S. Margarithae Virg[inis] et Mart[yris] prox[ima] 1673.
Stanąwszy oblicznie Sławetny P. Stanisław Nawrocki mieszczanin i rajca kraśnicki protestował przeciw niewiernemu Szymonowi Joskowi Żydowi arendarzowi blinowskiemu, iż wczoraj podczas targu w Kraśniku chłopów pobuntował, aby akcyzy nie dawali, mówiąc że w Lublinie zniesiona, przez co chłopi z Żydem rzucili się na niego aż musiał uciec do kościoła.
1. Testis Wojciech Wróbel [Mikołajczyk?] zeznał o zwadzie na rynku między Szymonem Joskiem a Nawrockim i uderzeniu laską.
2. Testis Hon[estus] Simon Judzielski civis Crasnicensis potwierdził podburzanie chłopów przez Żyda.
3. Testis Stanisław Krawczyk [Kacper?] zeznał o zbiegowisku przy wozach i krzykach przeciw Nawrockiemu."""),

    (120, "fol. 58v (50v / 58v)", "1673",
     "Dalsze zeznania o buncie przeciw akcyzie (B. Grudzień, wójt M. Dzięcioł z Opoki, W. Piech z Opoki, woźny M. Kowalik) oraz protestacja S. Nawrockiego",
     "Bartłomiej Grudzień, Szymon Josko (Żyd, arendarz blinowski), Stanisław Nawrocki (rajca), Marcin Dzięcioł [Dziurdzel?] (wójt z Opoki), Wincenty Piech [Piec?] (z Opoki), Marcin Kowalik (woźny), Matyjasz Skowronek (z Rzeczycy), Matyjasz Obrzowski [?]",
     "-",
     "Cztery kolejne zeznania świadków w sprawie buntu na targu przeciw akcyzie: mieszczanina Bartłomieja Grudnia, wójta z Opoki Marcina Dzięcioła, Wincentego Piecha z Opoki oraz woźnego przysięgłego Marcina Kowalika (wzmiankowany Matyjasz Skowronek z Rzeczycy), potwierdzające podburzanie chłopów przez Żyda Szymona Joska i uderzenie go laską przez S. Nawrockiego; protestacja Nawrockiego przeciw Żydowi i Matyjaszowi Obrzowskiemu.",
     """[fol. 58v]
4. Testis Hon[estus] Bartholomaeus Grudzień Civis Crasnicensis sub iuramento recognovit o chodzeniu Żyda Szymona Joska między wozami i odradzaniu akcyzy.
Pracowity Marcin Dzięcioł [Dziurdzel?] Woyt z Opoki zeznał, że sprzedając jęczmień i pszenicę słyszał jak Szymon Josko Żyd arendarz ze wsi Blinowa mówił chłopom, aby akcyzy nie dawali, a Nawrocki uderzył Żyda laską.
5. Świadek Pracowity Wincenty Piech [Piec?] z Opoki potwierdził zeznanie wójta.
6. Marcin Kowalik Woźny Przysięgły zeznał o rozmowie Matyjasza Skowronka z Rzeczycy z Żydem Joskiem.
Protestatio Stanisława Nawrockiego przeciw Szymonowi Joskowi i Matyjaszowi Obrzowskiemu [?]."""),

    (121, "fol. 59r (51 / 59)", "1673",
     "Kontraprotestacja Żyda Szymona Joska przeciw rajcy S. Nawrockiemu o pobicie laską na targu oraz zeznania chłopów (M. Skoczek, M. Strzemiecki, S. Kufira)",
     "Szymon Josko (Żyd, arendarz blinowski), Stanisław Nawrocki (rajca), Matysz Kociuba [Kocuba?], Sebastian Balusik (ławnik), Jan Szymura (ławnik), Maciej Skoczek (z Rzeczycy), Maciej Strzemiecki [Strzelecki?] (z Rudnika Małego), Stanisław Kufira (z Chrzanowa)",
     "-",
     "Kontraprotestacja Żyda Szymona Joska arendarza blinowskiego przeciw rajcy Stanisławowi Nawrockiemu o pobicie go laską na lewej ręce i plecach podczas targu w Kraśniku przy kupnie konia od Matysza Kociuby (z obdukcją sinych ran dokonaną przez ławników Sebastiana Balusika i Jana Szymurę); trzy zeznania świadków na rzecz Żyda Joska (Maciej Skoczek z Rzeczycy, Maciej Strzemiecki z Rudnika Małego i Stanisław Kufira z Chrzanowa).",
     """[fol. 59r]
Protestatio Infidel[is] Joska [Joszka?] Żyda Arendarza Blinowskiego contra Nawrocki.
Stanąwszy oblicznie Szymon Josko Żyd Arendarz Blinowski protestował przeciw Stanisławowi Nawrockiemu, iż podczas targu gdy targował konia u Matysza Kociuby [Kocuby?], Nawrocki począł upominać się akcyzy, a potem pobił go laską po ręce lewej i plecach aż musiał uciekać do domu Wójta.
Obdukcja ławników Sebastiana Balusika i Jana Szymury: siny znak na ręce lewej.

Testimonium ex parte Infid[elis] Josko Iudaei cont[ra] Nawrocki.
1. Laboriosus Mathias Skoczek de Villa Rzeczyca zeznał o zatargu przy kupnie konia i uderzeniu Żyda dwa razy laską przez Nawrockiego.
2. Laboriosus Mathias Strzemiecki [Strzelecki?] z Rudnika Małego potwierdził zatarg o akcyzę przy sprzedaży jęczmienia.
3. Hon[estus] Stanislaus Kufira z Chrzanowa widział ucieczkę Żyda do domu P. Wójta i uderzenie po plecach."""),

    (122, "fol. 59v (51v / 59v)", "1673",
     "Protestacja ławnika J. Chrzelewskiego przeciw M. Kępce o zdeptanie wozem 24 zagonów pszenicy i żyta (30 kop straty) z wizją ławników",
     "Jan Chrzelewski [Chrzanowski?], Maciej Kępka (poddany z Łomny), Stanisław Nawrocki, Michał Dubielowic (ławnik), Jan Szymura (ławnik), Ubald Janaszkowic (wójt), Michał Balusik, Sebastian Balusik (ławnik), Jakub Młynarczek, Marcin Rymarzek, Walenty Karbek",
     "30 kop zboża, 24 zagony",
     "Sesja po św. Wawrzyńcu 1673 r.: protestacja ławnika Jana Chrzelewskiego przeciw poddanemu Maciejowi Kępce o przejechanie wozem przez pole pszenicy dzierżawione od Stanisława Nawrockiego oraz obelgi; szczegółowa wizja lokalna ławników Michała Dubielowica i Jana Szymury z ramienia wójta Ubalda Janaszkowica (w asyście M. Balusika, S. Balusika, J. Młynarczka, M. Rymarzka i W. Karbka), szacująca stratę na 24 zagony i 30 kop pszenicy oraz żyta.",
     """[fol. 59v]
Protestatio D. Ioannis Chrzelewski [Chrzanowski?] Scab[ini] Iur[ati] Crasnicen[sis] contra Mathiam Kępka subditu[m] de Łomna [Łomnica?].
Actum Feria 2da post Festum S. Laurentii Mart[yris] prox[ima] 1673.
Sławetny P. Jan Chrzelewski ławnik przysięgły kraśnicki protestował przeciw Maciejowi Kępce o przejechanie wozem przez pole pszenicy trzymane w arendzie od P. Stanisława Nawrockiego.
Wizja lokalna ławników Michała Dubielowica i Jana Szymury z ramienia wójta Ubalda Janaszkowica wraz z ludźmi przysięgłymi (Michał Balusik, Sebastian Balusik, Jakub Młynarczek, Marcin Rymarzek, Walenty Karbek): zdeptanych 24 zagony pszenicy i żyta, szkoda oszacowana na 30 kop."""),

    (123, "fol. 60r (52 / 60)", "1673",
     "Sesja przed św. Marią Magdaleną 1673 r.: pozwy Bractwa Różańcowego; Żyd D. Musza vs Szypłowa; służba Anny u młynarza Wojciecha; taksa kożuszka (14 złp 11 gr)",
     "Matyjasz Surmacz, Matyjasz Ćwikiełka, Michał Dubielowic, Szymon Wiązkowic, Wojciech Zaziębło, Maciej Tkacz, Andrzej Macał, Walenty Karbek, Jan Kresowski (bedel), Dawid Musza (Żyd), Szypłowa [Szypulowa?] Miecznikowa, Wojciech (młynarz), Anna (służąca), Sebastian Balusik (ławnik), Jan Chrzelewski (ławnik), Augustyn (krawiec)",
     "14 złp 11 gr",
     "Dokończenie przysięgi z udziałem Matyjasza Surmacza i Matyjasza Ćwikiełki; sesja przed św. Marią Magdaleną 1673 r.: kontumacje z pozwu prowizorów Bractwa Różańcowego Michała Dubielowica i Szymona Wiązkowica przeciw W. Zazięble, Maciejowi Tkaczowi, Andrzejowi Macałowi i Walentemu Karbkowi (relacja bedela Jana Kresowskiego); dylacja Żyda Dawida Muszy z Szypłową; nakaz dosłużenia roku przez służącą Annę u młynarza Wojciecha; taksa kożuszka miecznika Gąglowskiej na 14 złp 11 gr dokonana przez ławników S. Balusika i J. Chrzelewskiego z krawcem Augustynem na instancję D. Muszy.",
     """[fol. 60r]
[...] Matyjasz Surmacz i Matyjasz Ćwikiełka...
Actum Feria Secunda ante Festu[m] S. Mariae Magdalenae prox[ima] 1673.
Inter Famat[os] Michaelem Dubielowic, Simonem Wiązkowic Procuratores Confratern[itatis] Smi Rosarii Actores et Albertum Zaziębło, Mathiam Textorem, Andream Macał, Valentinum Karbek Citatos Contumaces (relacja bedela Jana Kresowskiego).
Inter Infid[elem] Dawid Musza Iud[aeum] Actorem et Citatam Szypłową [Szypulową?] Miecznikową Dilatio.
Actum Feria 6ta ante Festum S. Mariae Magdalenae prox[ima] 1673.
Inter Albertum Molitorem Actorem et Annam Ancillam ratione dosłużenia: nakaz dosłużenia roku u młynarza.
Taxatio Kożuszka Miecznika Gąglowskiej: Sebastian Balusik, Jan Chrzelewski ławnicy wraz z Augustynem krawcem na instancję Dawida Muszy Żyda oszacowali kożuszek nowy barani na złp 14 gr 11 (10 złp za kożuch, 4 złp za robotę)."""),

    (124, "fol. 60v (52v / 60v)", "1673",
     "Sesja przed św. Jakubem 1673 r.: K. Stolarz vs A. Tokarka; Laudum Commune o płacach żniwiarzy (10 gr / 8 gr za sierp, 9 gr za kosę); taksa chałupy W. Butki (70 złp)",
     "Kazimierz Stolarz, Ewa Stolarzowa, Anna [Ewa?] Tokarka, Ignacy Karemowski [Karczewski?] (proboszcz), Ubald Janaszkowic (wójt), Wojciech Kurewic (rajca), Paweł Czarowicz (burmistrz), Michał Dubielowic (ławnik), Sebastian Balusik (ławnik), Jan Szymura (ławnik), Jan Kondupek (cieśla), Jan Badubek [Poddubek?] (cieśla), Wojciech Butka",
     "10 gr, 8 gr, 9 gr, 20 grzywien, 70 złp",
     "Sesja przed św. Jakubem 1673 r.: sprawa spadkowa Kazimierza i Ewy Stolarzów przeciw wdowie Annie Tokarce; uchwała wspólna (Laudum Commune) regulująca maksymalne dniówki żniwne pod karą 20 grzywien (10 gr od sierpa bez obiadu, 8 gr z obiadem, 9 gr do kosy); taksa chałupy Wojciecha Butki na 70 złp dokonana na instancję proboszcza Ignacego Karemowskiego przez wójta Ubalda Janaszkowica, burmistrza Pawła Czarowicza, rajcę Wojciecha Kurewica, ławników i cieśli Jana Kondupka oraz Jana Badubka.",
     """[fol. 60v]
Actum Feria Secunda ante Festum S. Iacobi Ap[osto]li prox[ima] 1673.
Inter Casimirum Stolarz et Evam Consortem eius Actores et Citatam Annam [Evam?] Viduam Tokarkę. Spór o sukcesję po rodzicach.

Laudum Commune stanęło, a to strony robotnika na ktorym uchwalono, że ktoby ze dniay stawał od Sierpa, powinien na dzień płacić po gr 10, a kiedy kto obiad da to gr 8 powinien dać. Do Kosy zaś po gr 9 powinien będzie każdy Gospodarz płacić, a ktoby się takowey publiczney tey uchwale sprzeciwił, powinien Winy Założyć Grzywien 20.

Taxa Chałupy Woyciecha Butki.
Z instancji Przewielebnego JM X. Ignacego Karemowskiego [Karczewskiego?] Proboszcza konwentu kraśnickiego, Sławetny P. Ubald Janaszkowic Wójt, Wojciech Kurewic Rajca, Paweł Czarowicz Burmistrz, Michał Dubielowic, Sebastian Balusik, Jan Szymura ławnicy oraz cieśle Jan Kondupek i Jan Badubek [Poddubek?] oszacowali chałupę Wojciecha Butki na złotych siedmdziesiąt [70 złp]."""),

    (125, "fol. 61r (53 / 61)", "1673",
     "Sesja po św. Antonim 1673 r.: pierwsza skarga opiekunów Z. Kołodziejczykowej i wdowy Pańkowej przeciw J. Grudzieńkowi o kradzież złota, srebra i 20 złp ze skrzyń",
     "Jan Grudzieńek, Zofia Kołodziejczykowa, Grzegorz Fox, Michał Dubielowic, Pańkowa (wdowa)",
     "2 czerwone złote, 20 złp",
     "Sesja z czwartku po św. Antonim Padewskim 1673 r.: pierwotny akt oskarżenia przeciw Janowi Grudzieńkowi o kradzież ze skrzyni wdowy Zofii Kołodziejczykowej (w imieniu której występowali opiekunowie Grzegorz Fox i Michał Dubielowic) 2 czerwonych złotych, dwóch krzyżyków srebrnych i korali, oraz druga skarga wdowy Pańkowej o kradzież 20 złp ze skrzyni podczas jej nieobecności.",
     """[fol. 61r]
Actum Feria 5ta post Festum S. Antonii Confessoris prox[ima] 1673.
Actio contra Ioannem Grudzieńek furti inculpatum.
Na dzisieyszym terminie przełożona iest skarga przeciwko obwinionemu Janowi Grudzieńkowi od Zofii Kołodziejczykowej wdowy przez opiekunów jej Sławetnych Grzegorza Foxa i Michała Dubielowica o okradzenie skrzyni z pieniędzy w starej monecie, dwóch czerwonych złotych, dwóch krzyżyków srebrnych i korali, za które sobie suknię kupował.
Druga skarga przełożona wdowy Pańkowej, że z jej skrzyni w nocy wykradł 20 złp i srebro, przy czym pod nieobecność jej wszedł do domu.""")
]

for nr, pag, rok, opis, osoby, kwoty, regest, trans in raw_scans:
    if any(x in opis.lower() for x in ["dekret", "wyrok", "proces", "bójk", "pobic", "podpal", "egzekuc", "bunt", "najazd", "obdukc", "kradzież", "skarga", "ułaskawienie"]):
        kat = "Sądownictwo i Sprawy Karne"
    elif any(x in opis.lower() for x in ["kontrakt", "laudum", "płac", "taksa", "areszt", "sprzedaż", "pożyczk", "dług", "złp"]):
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

assert len(main_data) == 125, f"Blad: oczekiwano 125 skanow, jest {len(main_data)}"

with open("main_data_j21_part5.json", "w", encoding="utf-8") as f:
    json.dump(main_data, f, ensure_ascii=False, indent=2)

print(f"Zapisano main_data_j21_part5.json: {len(main_data)} skanow.")
