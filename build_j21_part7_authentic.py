# -*- coding: utf-8 -*-
import json

with open("main_data_j21_part6.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

assert len(main_data) == 150, f"Oczekiwano 150 skanow, jest {len(main_data)}"

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6989934"
SYGN = "35/40/0/1/21"

raw_scans = [
    (151, "fol. 74r (66 / 74)", "1673",
     "Zakończenie sprawy B. Szafankowica; wykaz srebra, korali i ortów skradzionych przez J. Grudzieńka i zastawionych u Żyda Izraela (przed św. Antonim 1673 r.)",
     "Baltazar Szafankowic, Zofia Błażejowa [Kołodziejczykowa] (wdowa), Jan Grudzieńek, Tomasz Paichowic, Bartosz Grudzień, Izrael (Żyd)",
     "19 szt. srebra, 29 korali, 12 ortów",
     "Uwolnienie Baltazara Szafankowica od dalszego procesu; sesja przed św. Antonim 1673 r.: aresztowanie Jana Grudzieńka (Detentio Inculpati Furti) na wniosek wdowy Zofii Błażejowej, ze szczegółowym spisem odnalezionego srebra, 29 korali, 12 ortów w złocie i monecie oraz sukien zastawionych lub sprzedanych u Żyda Izraela.",
     """[fol. 74r]
[...] Baltazar Szafankowic... absque alio ulteriori processu absolvuntur.
Actum F[e]ria 2da ante Festum S. Antonii Confessoris prox[ima] 1673.
Detentio Inculpati Furti Ioannis Grudzień.
Uczciwa Zofia Błażejowa Wdowa przedłożyła przed sądem wykaz skradzionych rzeczy przez Jana Grudzieńka (odnalezionych po rewizji u Paichowica, u ojca Bartosza Grudnia i u Żyda Izraela): srebra sztuk 19, sztuk bieżących 11, korali 29, ortów 12 w złocie i monecie, które Jan Grudzień odniósł i zastawił u Żyda Izraela, suknie i płótna."""),

    (152, "fol. 74v (66v / 74v)", "1673",
     "Dokończenie sekwestru rzeczy po J. Grudzieńku u Żyda Izraela; zapis długu 30 złp K. Kiliankowej dla P. Kępki na ogrodzie przy Sandomierskiej",
     "Jan Grudzieńek, Izrael (Żyd), Katarzyna Kiliankowa (wdowa), Maciej Marczewski [Mardszarczewski?], Krzysztof Trycek [Irycek?], Sebastian Kilianek (zm.), Piotr Kępka, Grzegorz Balusik, Wojciech Szafankowic",
     "30 złp, 2 orty",
     "Dokończenie sekwestru rzeczy odzyskanych od Żyda Izraela i osadzenie Jana Grudzieńka w więzieniu; zeznanie wdowy Katarzyny Kiliankowej (w asyście opiekunów Macieja Marczewskiego i Krzysztofa Trycka), że wraz ze zmarłym mężem Sebastianem Kiliankiem pożyczyła 30 złp od Piotra Kępki na krowę i zabezpiecza ten dług na ogrodzie przy ul. Sandomierskiej między ogrodami Grzegorza Balusika i Wojciecha Szafankowica.",
     """[fol. 74v]
[...] dwa Orty odłożone, a także u Żyda Izraela zostawione do dalszej sprawy, a Jan Grudzieńek do więzienia dany.
Katarzyna Kiliankowa recognoscit Debitum Florenorum Triginta Petro Kępka et assecurat in Horto.
Katarzyna Kiliankowa wdowa w asyście opiekunów Macieja Marczewskiego [Mardszarczewskiego?] i Krzysztofa Trycka [Irycka?] zeznaje, że z nieboszczykiem mężem Sebastianem Kiliankiem pożyczyli od Piotra Kępki złotych polskich trzydzieści (30 złp) na krowę i zabezpiecza ten dług na ogrodzie własnym przy Sandomierskiej miedzy ogrodami Grzegorza Balusika i Wojciecha Szafankowica."""),

    (153, "fol. 75r (67 / 75)", "1674",
     "Otwarcie roku 1674: przedłużenie przysięgi S. Nawrocki vs G. Fox; P. Skakowski vs T. Paichowic (4 złp 18 gr); limitacja świąteczna; K. Stolarz vs S. Zięba i Borucki",
     "Stanisław Nawrocki (prokonsul), Grzegorz Fox (rajca), Paweł Skakowski, Tomasz Paichowic, Michał Dubielowic (ławnik), Jan (bedel), Kazimierz Stolarz, Sebastian Zięba [Szyba?], Borucki",
     "4 złp 18 gr",
     "Otwarcie wpisów z roku 1674: prolongata terminu przysięgi między burmistrzem Stanisławem Nawrockim a rajcą Grzegorzem Foxem; kompromis w sporze Pawła Skakowskiego z Tomaszem Paichowicem o 4 złp 18 gr w domu ławnika Michała Dubielowica; limitacja sądów na Święta Bożego Narodzenia ogłoszona przez bedela Jana; sesja w czwartek po Trzech Królach 1674 r. (Utinam DEO Feliciter novus Annus incipiatur): sprawa Kazimierza Stolarza przeciw Sebastianowi Ziębie i Boruckiemu o czapkę.",
     """[fol. 75r]
1674. Inter Famatum Stanislaum Nawrocki Proconsulem Actorem et Fam[atum] Gregorium Fox Cons[ulem] Citatum: prolongata terminu przysięgi do poniedziałku po Trzech Królach.
Inter H[onestum] Paulum Skakowski actorem et Thomam Paichowic Citatum: o dług zł 4 gr 18, wyznaczono kompromisarzów w domu Michała Dubielowica ławnika.
Limitatio Causarum: zawieszenie sądów przez bedela Jana na Święta Bożego Narodzenia.

Actum F[e]ria 5ta post Festum SS. Trium Regum prox[im]a Anno Dni 1674. Utinam D[EO] Feliciter novus Annus incipiatur.
Inter Casimirum Stolarz actorem et Sebastianum Zięba [Szyba?] et Borucki Citatos: spór o czapkę daną w zastaw na Rynku."""),

    (154, "fol. 75v (67v / 75v)", "1674",
     "Ks. proboszcz i Bractwo Różańcowe vs Żyd Lejba; wyrok A. Panek i Z. Wojciechowa vs W. Zając (2 wieprze, 10 złp, żyto i płótno)",
     "Proboszcz kraśnicki, Lejba (Żyd), Andrzej Panek, Zofia Wojciechowa, Wawrzyniec Zając",
     "10 złp",
     "Sprawa ks. proboszcza, miasta i Bractwa Różańcowego przeciw Żydowi Lejbie (dylacja do poniedziałku); dylacja i wyrok z poniedziałku po 2. niedzieli po Trzech Królach 1674 r. w sporze Andrzeja Panka i Zofii Wojciechowey przeciw Wawrzyńcowi Zającowi o 2 wieprze (10 złp), korzec żyta i 2 sztuki płótna dla siostry aktorki.",
     """[fol. 75v]
Inter Adm[odum] R[evere]ndum Dnum Praepositum et Communitatem Crasnicen[sem] tum et Confraternitatem SSmi Rosarii actores et Infidelem Leyba Iudaeum Citatum: dylacja do poniedziałku.
Inter Andream Panek et Woyciechową Coniuges Actores et Laurentium Zając ac Consortes Citatos: dylacja.

Actum F[e]ria 2da post Dnicam 2dam post Epiphanias prox[ima].
Inter Andream Panek et Zophiam Woyciechową Consortem eius Actores et Laurentium Zając ac Consortem eius Citatos: wyrok nakazujący oddać 10 złp za 2 wieprze, korzec żyta i 2 sztuki płótna dla siostry aktorki."""),

    (155, "fol. 76r (68 / 76)", "1674",
     "Kontrakt sprzedaży słodowni z ogrodem Żydowi Moszkowi Koplikowi przez W. Zająca (200 złp); przysięga ławnika J. Chrzelewskiego vs M. Kępka",
     "Wawrzyniec Zając, Różański, Moszko Koplik (Żyd), Jan Chrzelewski (ławnik), Maciej Kępka, Borkowski (sekretarz JKM)",
     "200 złp",
     "Kontrakt sprzedaży własnej słodowni z ogrodem w Kraśniku przez Wawrzyńca Zająca z małżonką na rzecz Żyda kraśnickiego Moszka Koplika za sumę 200 złotych polskich (na spłatę długu zaciągniętego na budowę); przysięga ławnika Jana Chrzelewskiego przeciw Maciejowi Kępce z remisy sekretarza JKM P. Borkowskiego.",
     """[fol. 76r]
[...] Wawrzyniec Zając z małżonką swoją sprzedali słodownię swoją własną z ogrodem przy ulicy... Różańskiego... Niewiernemu Moszkowi Koplikowi Żydowi Kraśnickiemu i sukcesorom jego za sumę Złotych Polskich Dwieście (200 złp), na spłatę długu zaciągniętego na budowanie tejże słodowni.

Iuramentum Famati Ioannis Chrzelewski Scabini contra Mathiam Kępka.
Z Remissy P. Borkowskiego Sekr[etarza] J.K.Mci naszego Mciwego Pana: przysięga ławnika Jana Chrzelewskiego przeciw Maciejowi Kępce."""),

    (156, "fol. 76v (68v / 76v)", "1674",
     "Dokończenie przysięgi J. Chrzelewskiego przed krucyfiksem (20 złp); sesja po Reminiscere 1674 r.: W. Garwoszyk vs J. Grzymuła i P. Madey; D. Okropowczowa vs K. Troyczak",
     "Jan Chrzelewski (ławnik), Maciej Kępka, Jan Sadowic, Borkowski, Wojciech Garwoszyk [Garwosz?], Jan Grzymuła [Szymura?], Paweł Madey, Tomasz Jajczyk, Dorota Okropowczowa, Krzysztof Troyczak",
     "20 złp",
     "Dokończenie przysięgi ławnika Jana Chrzelewskiego na kolanach przed krucyfiksem w sprawie szkody w zbożu przeciw Maciejowi Kępce (20 złp) oraz protestacja o samowolne odbicie bydła; sesja po niedzieli Reminiscere 1674 r.: dylacje Wojciecha Garwoszyka przeciw Janowi Grzymule i Pawłowi Madeyowi oraz Doroty Okropowczowej przeciw Krzysztofowi Troyczakowi.",
     """[fol. 76v]
[...] wykonał tę przysięgę flexis ad Imaginem Crucifixi genibus w sprawie szkody w zbożu przeciw Maciejowi Kępce (20 złp)... wzmiankowany Jan Sadowic i JM P. Borkowski.

Actum F[e]ria 2da post D[omi]nicam Reminiscere prox[ima] A.D. 1674.
Inter Albertum Garwoszyk [Garwosz?] actorem et Fam[atum] Ioannem Grzymuła [Szymura?] Paulumq[ue] Madey Citatos: sprawa o zabranie u Tomasza Jajczyka, dylacja do środy.
Inter H[onestam] Dorotheam Okropowczowa actricem et H[onestum] Christophorum Troyczak Citatum: sprawa o dług pożyczony i zapis po zmarłym bracie."""),

    (157, "fol. 77r (69 / 77)", "1674",
     "Relacja bedela F. Baranowicza; sesja w Nawrócenie św. Pawła 1674 r.: J. Kłopotowa vs S. Kłopot; Żyd Abram vs Panek (klęczenie na bramie); G. Świtek; M. Zieliński vs M. Kępka; A. Tokarzowa vs M. Pietrakowa",
     "Franciszek Baranowicz (bedel), Kazimierz Stolarz, Jadwiga Kłopotowa (wdowa po Bartłomieju), Sebastian Kłopot, Abram (Żyd), Panek, Gaspar Świtek, Marcin Kowalik, Maciej Zieliński, Maciej Kępka, Anna Tokarzowa, Maryna Pietrakowa [Piotrakowa?]",
     "1 tydzień wieży",
     "Relacja bedela Franciszka Baranowicza o aresztowaniu rzeczy Kazimierza Stolarza; sesja 25 I 1674 r.: tydzień wieży dla Sebastiana Kłopota za kradzież rzepy wdowie Jadwidze Kłopotowej; wyrok dla Żyda Abrama przeciw Pankowi o pobicie we młynie (klęczenie w drewnianej klatce na bramie przez dzień i przeprosiny Żyda); wyrok w sprawie Gaspara Świtka; przysięga Macieja Zielińskiego przeciw Maciejowi Kępce; dylacja Anny Tokarzowej z Maryną Pietrakową.",
     """[fol. 77r]
Honestus Franciscus Baranowicz Bedellus Iudicii relacja o aresztowaniu rzeczy Kazimierza Stolarza.
Actum Feria Sexta ipso die Festi Conversionis S. Pauli Ap[osto]li Anno Dni 1674.
Inter Honestam Hedvigim Honesti olim Bartholomaei Kłopot Relictam Viduam Actricem et H[onestum] Sebastianum Kłopot: skazany na 1 tydzień więzienia za kradzież rzepy.
Inter Infidelem Abramum Actorem et Honestum Panek Citatum: za porwanie na Żyda we młynie skazany na siedzenie w drewnianej klatce na bramie przez dzień i przeprosiny Żyda.
Inter H[onestum] Gasparum Świtek Actorem et Starybrat, Magierowski, Martinum Kowalik et alios.
Inter H[onestum] Mathiam Zieliński Civem Crasn[icensem] Actorem et Hon[estum] Mathiam Kępka Citatum: nakaz przysięgi powoda o dług za piwo.
Inter Hones[tam] Viduam Annam Tokarzowa et Marinam Pietrakowa [Piotrakowa?]: dylacja na 2 tygodnie."""),

    (158, "fol. 77v (69v / 77v)", "1674",
     "Dokończenie dylacji A. Tokarzowej z M. Pietrakową i K. Stolarzem (pozostała część strony pusta)",
     "Anna Tokarzowa, Maryna Pietrakowa [Piotrakowa?], Kazimierz Stolarz",
     "-",
     "Krótka końcówka wpisu z poprzedniej karty (dylacja w sprawie spadkowej Anny Tokarzowej przeciw Marynie Pietrakowej i Kazimierzowi Stolarzowi).",
     """[fol. 77v]
[...] aż do wyjścia tej sprawy między Anną Tokarzową, Maryną Pietrakową a Kazimierzem Stolarzem; termin odłożony do przyszłego piątku."""),

    (159, "fol. 78r (70 / 78)", "1674",
     "Dokończenie dekretu o pożar; W. Zięba vs G. Szwed; P. Madey i Tokarzowa vs K. Stolarz; W. Kilianek vs Kiliankowa",
     "Wojciech Zięba [Pyzik?], Gaspar Szwed, Paweł Madey, Tokarzowa, Kazimierz Stolarz, Wawrzyniec Kilianek, Kiliankowa",
     "-",
     "Dokończenie dekretu w sprawie pożaru; spór Wojciecha Zięby [Pyzika?] z Gasparem Szwedem; sprawa Pawła Madeya z Tokarzową przeciw Kazimierzowi Stolarzowi o grunt i sukcesję; dylacja w sporze Wawrzyńca Kilianka z wdową Kiliankową.",
     """[fol. 78r]
[...] z jakiej okazji ten ogień wzrósł, nakazano aby Aktor dowiódł od poniedziałku.
Inter Albertum Zięba [Pyzik?] Actorem et Gasparem Szwed: dylacja na świadków.
Inter Tokarzową ad praes[ens] Hni Pauli Madey rel[ictam] Consortem Actores, ac Casimirum Stolarz Citatum: sprawa o grunt i sukcesję.
Inter Laurentium Kilianek et Kiliankowa Viduam Citatam: dylacja w sprawie o sukcesję."""),

    (160, "fol. 78v (70v / 78v)", "1674",
     "Manifestacja ks. dziekana T. Pomorackiego (przełożonego Bractwa Różańcowego) o przejęciu pustego ogrodu za Fortą Podleską po śp. S. Borkowskim za 50 złp zapisu Kurewiczowej",
     "Tomasz Pomoracki (dziekan kraśnicki, kanonik regularny), Kurewiczowa (zm.), Stanisław Borkowski (zm.), Dąbski [?], Pańkowa (wdowa)",
     "50 złp",
     "Manifestacja przewielebnego ks. Tomasza Pomorackiego dziekana kraśnickiego i przełożonego Bractwa Różańcowego w sprawie 50 złp zapisanych niegdyś Bractwu przez śp. Kurewiczową na dobrach śp. Stanisława Borkowskiego (ogród za Fortą Miejską Podleską przy gruncie wdowy Pańkowej); wobec opustoszenia gruntu i śmierci Borkowskiego oraz Dąbskiego ks. Pomoracki przejmuje ogród na własność Bractwa Różańcowego.",
     """[fol. 78v]
Adm[odum] R[evere]ndus Dnus Thomas Pomoracki D[ecanus] Crasn[icensis] Can[onicus] Reg[ularis] SS. Rosarii Praesidens manifestat super Cassationem... ratione fl. 50.
Przewielebny ks. Tomasz Pomoracki dziekan kraśnicki i przełożony Bractwa Różańcowego przedkłada, iż 50 złp zapisanych Bractwu Różańcowemu przez nieboszczkę Kurewiczową na ogrodzie śp. JM P. Stanisława Borkowskiego za Fortą Miejską Podleską wedle gruntu Pańkowej wdowy nie było wypłaconych, a grunt leży pustką po śmierci Borkowskiego i JM P. Dąbskiego [?]; przeto ks. Pomoracki ten grunt deokupuje i przejmuje w posesję Bractwa Różańcowego."""),

    (161, "fol. 79r (71 / 79)", "1674",
     "Zeznanie W. Zogaya o długu 3 złp P. Koczanowskiego; W. Gajowczyk z Budzynia vs A. Janaszkówna; uwolnienie A. Gajowczyka z zarzutu podpalenia; Sz. Więzikowic vs młynarz W. Łaziński (8 złp)",
     "Wojciech Zogay [Zogai?], Koczanowski, Walenty Dubielowic, Stanisław Szymura, Wojciech Gajowczyk (z Budzynia), Anna Janaszkówna, Andrzej Gajowczyk, Stanisław Mazur, Augustyn Maraszek, Stanisław Kierdat, Szymon Więzikowic (ławnik), Wojciech Łaziński (młynarz)",
     "3 złp, 8 złp",
     "Zeznanie Wojciecha Zogaya o długu 3 złp P. Koczanowskiego wobec Walentego Dubielowica i Stanisława Szymury; dylacja Wojciecha Gajowczyka z Budzynia przeciw Annie Janaszkównie; uwolnienie Andrzeja Gajowczyka z zarzutu podpalenia z pozwu Stanisława Mazura po zeznaniach Augustyna Maraszka i Stanisława Kierdata; wyrok dla ławnika Szymona Więzikowica przeciw młynarzowi Wojciechowi Łazińskiemu na 8 złp i koszty.",
     """[fol. 79r]
Honestus Albertus Zogay [Zogai?] zeznał pod przysięgą, że P. Koczanowski miał oddać fl 3 do dworu P. Walentemu Dubielowicowi i Stanisławowi Szymurze.
Inter Laboriosum Albertum Gaiowczyk subditum de Villa Budzyń Actorem et Honestam Annam Janaszkowna Citam: spór o kradzież z komory, dylacja.
Honestus Andreas Gaiowczyk citatus ab Actore Honesto Stanislao Mazur: uwolniony z zarzutu podpalenia po zeznaniach Augustyna Maraszka i Stanisława Kierdata (z poniedziałku przed św. Łucją 1674 r.).
Inter Famatum Simonem Więzikowic Scabinum Crasnicen[sem] Actorem et Honestum Albertum Łaziński Molitorem Crasnicen[sem]: wyrok nakazujący młynarzowi zapłatę 8 złp i kosztów prawnych."""),

    (162, "fol. 79v (71v / 79v)", "1675",
     "Otwarcie roku 1675: dług 40 złp Jana Młynarza ze Stróży Żydowi M. Ularowskiemu; wielki tumult antyżydowski poddanych w Rynku Kraśnickim (protestacja Żyda Eliasza Korzennika)",
     "Jan Młynarz (ze Stróży), Marek Ularowski (Żyd, arendarz), Eliasz Korzennik (Żyd), Wawrzyniec Łukasik, Wojciech Wójcik, Walenty Wójcik, Jakubowicz (kowal), Jotowa [Ickowa?] (Żydówka), Eliaszowa (Żydówka)",
     "40 złp",
     "Sesja z piątku po Trzech Królach 1675 r.: zeznanie długu 40 florenów polskich przez Jana Młynarza ze Stróży na rzecz Żyda Marka Ularowskiego arendarza kraśnickiego; sesja w oktawę Trzech Króli 1675 r.: protestacja Żyda kraśnickiego Eliasza Korzennika przeciw poddanym Sędziego Ziemskiego Lubelskiego (Wawrzyńcowi Łukasikowi, Wojciechowi Wójcikowi i Walentemu Wójcikowi) o wzniecenie pijackiego tumultu od Ulicy Żydowskiej aż na Rynek i pobicie Żydówek i czeladzi.",
     """[fol. 79v]
Iudicium necessario Banitum etc. F[e]ria 6ta post Festum SS. Trium Regum prox[ima] A.D. 1675.
Laboriosus Ioannes Młynarz de Stroża uznaje dług quadraginta Floren. Polon. (40 złp) Żydowi Markowi Ularowskiemu arendarzowi kraśnickiemu.

Actum ipso die Dominico in Octava Festi SS. Trium Regum A.D. 1675.
Przyszedłszy Niewierny Elias Korzennik Żyd kraśnicki protestował się przeciwko Wawrzyńcowi Łukasikowi, Wojciechowi Wójcikowi i Walentemu Wójcikowi poddanym JM P. Sędziego Ziemskiego Lubelskiego, iż w niedzielę wieczorem gdy lud wychodził z kościoła, wzniecili tumult od Żydowskiej Ulicy aż na Rynek i przed kowalem Jakubowiczem pobili Żydówkę Jotową [Ickową?], Eliaszową i innych bez przyczyny."""),

    (163, "fol. 80r (72 / 80)", "1675",
     "Dokończenie protestacji o tumult antyżydowski (obdukcja ran E. Korzennika); obdukcja ran sługi miejskiego J. Jaworskiego pobitego przez Gonską; protestacja egzaktorów S. Nawrockiego i A. Foxa przeciw burmistrzowi A. Chmielowskiemu",
     "Eliasz Korzennik (Żyd), Jakub Jaworski (sługa miejski), Gonska [Gąskowa?], Stanisław Nawrocki (rajca / egzaktor), Aleksander Fox (egzaktor), Antoni Chmielowski [Chmielowicz?] (burmistrz)",
     "-",
     "Dokończenie obdukcji ran Żyda Eliasza Korzennika po tumulcie (podarty rękaw żupana, zraniona lewa ręka); sesja przed św. Pryską 1675 r.: obdukcja rany nad lewym okiem sługi miejskiego Jakuba Jaworskiego pobitego kijem przez Panią Gonską [Gąskową?] podczas zbierania składki miejskiej; manifestacja egzaktorów miejskich Stanisława Nawrockiego i Aleksandra Foxa przeciw burmistrzowi Antoniemu Chmielowskiemu o niedopełnienie egzekucji podatkowej.",
     """[fol. 80r]
[...] Eliasz Korzennik Żyd protestuje o podarty żupan i ranę na lewej ręce odniesioną w tumulcie.
Feria Tertia ante Festum Sanctae Priscae V[irginis] et Mar[tyris] prox[ima] A.D. 1675.
Jakub Jaworski Sługa Mieyski obdukował ranę nad lewym okiem zadaną mu kijem przez Panią Gonską [Gąskową?], gdy przyszedł z wybieraczami składki miejskiej.
Spectabilis Stanislaus Nawrocki Manifestatur: burmistrz i rajca Stanisław Nawrocki z kolegą Aleksandrem Foxem (ekzaktorami miejskimi) manifestują przeciw burmistrzowi Antoniemu Chmielowskiemu [Chmielowiczowi?] o brak pomocy sług miejskich przy egzekucji dekretu."""),

    (164, "fol. 80v (72v / 80v)", "1675",
     "Sesje przed i w dzień św. Pryski 1675 r.: kontumacja szewca T. Koczanowskiego (12 złp dla Żyda Feliksa); W. Gajowczyk vs A. Janaszkówna; H. Krupkowa vs T. Jajczyk i Kłopotowa",
     "Stanisław Nawrocki, Aleksander Fox, Tomasz Koczanowski (szewc), Feliks (Żyd, rzeźnik), Wojciech Gajowczyk, Anna Janaszkówna, Szymon Kowaczek, Jadwiga Krupkowa, Tomasz Jajczyk, Kłopotowa (żona Sebastiana)",
     "12 złp",
     "Dokończenie manifestacji egzaktorów; środa przed św. Pryską 1675 r.: kontumacja szewca Tomasza Koczanowskiego z pozwu rzeźnika Żyda Feliksa o 12 złp; piątek w dzień św. Pryski 1675 r.: dylacja Wojciecha Gajowczyka z Anną Janaszkówną i Szymonem Kowaczkiem; sprawy Jadwigi Krupkowej przeciw Tomaszowi Jajczykowi i żonie Sebastiana Kłopota o służących chłopca i dziewczynę.",
     """[fol. 80v]
[...] manifestacja Exactorów miejskich.
Feria Quarta ante Festum S. Priscae Virginis et Mar[tyris] A.D. 1675.
Honestus Thomas Koczanowski Sutor civis Crasnicen[sis] contumax ratione debiti 12 Floren. Polon. ex p[ar]te Infidelis Felicis Iudaei Crasnicen[sis] Lanionis.
Feria Sexta ipso die Festi Sanctae Priscae Virginis et Mar[tyris] A.D. 1675.
Inter Albertum Gaiowczyk de Villa Budzyń Actorem et Honestam Annam Janaszkowna Citam ac Honoratum Simonem Kowaczek: dylacja.
Inter Hedvigim Krupkowa Actricem et Thomam Jajczyk Citatum: o wygnanie dziewczyny służącej.
Inter eandem Actricem et Citatam Kłopotowa Sebastiani Kłopot Consortem: nakaz wydania odzienia chłopca i dziewczyny."""),

    (165, "fol. 81r (73 / 81)", "1675",
     "Zeznanie czeladnika młynarskiego J. Wilczka o bójce Panka z Żydem Abrahamem we młynie; T. Koczanowski skazany na zapłatę Żydowi Feliksowi; kontumacja W. Wojtaszka",
     "Jan Wilczek (czeladnik młynarski), Abram (Żyd), Panek, Feliks (Żyd, rzeźnik), Tomasz Koczanowski (szewc), Wojciech Wojtaszek, Franciszek Baranowicz (bedel), Tokarzowa (wdowa)",
     "-",
     "Zeznanie Jana Wilczka czeladnika młynarza kraśnickiego na rzecz Żyda Abrahama o uderzeniu Żyda pięścią przez Panka w czasie poboru pszenicy i słodu we młynie; nakaz zapłaty długu przez szewca Tomasza Koczanowskiego rzeźnikowi Żydowi Feliksowi w ciągu tygodnia pod winą wieży Krakowskiej; kontumacja Wojciecha Wojtaszka z Tokarzowej Wdowy na rzecz Żyda Feliksa (relacja bedela Franciszka Baranowicza).",
     """[fol. 81r]
Testimonium ex p[ar]te Iudaei Abrahami.
Honestus Ioannes Wilczek famulus Molitoris Crasnicen[sis] zeznał o bójce we młynie między Pankiem a Żydem Abrahamem, gdzie Panek uderzył Żyda pięścią przy poborze pszenicy i słodu.
Infidelis Felix Iudaeus Lanio Crasnicen[sis] Actorem et Honestum Thomam Koczanowski: nakaz zapłaty długu w ciągu tygodnia pod winą wieży Krakowskiej.
Woytaszek [Wojtaszek?] contumax ex p[ar]te Infidelis Felicis Iudaei: relacja bedela Franciszka Baranowicza o pozwie Wojciecha Wojtaszka z Tokarzowej Wdowy."""),

    (166, "fol. 81v (73v / 81v)", "1675",
     "Uwolnienie A. Tokarzowej z pozwu Żyda Feliksa; Piwowar vs M. Kępka; zeznania E. Kłopotowej i Z. Kłopotowej w sprawie T. Jajczyka o dziewczynę",
     "Wojciech Wojtaszek, Feliks (Żyd), Anna Tokarzowa, Piwowar [Kuchar?], Maciej Kępka, Tomasz Jajczyk, Ewa Kłopotowa, Zofia Kłopotowa, Szczepan Kłopot, Bartoszowa Kłopotowa",
     "-",
     "Dokończenie relacji o Wojciechu Wojtaszku; uwolnienie Anny Tokarzowej po zaprzysiężeniu z pozwu Żyda Feliksa; dylacja w sporze z Maciejem Kępką; sesja w sobotę po św. Pryscie 1675 r.: zeznania wdowy Ewy Kłopotowej oraz Zofii żony Szczepana Kłopota na rzecz Tomasza Jajczyka o dziewczynie u Bartoszowej Kłopotowej.",
     """[fol. 81v]
[...] relacja bedela w sprawie Wojciecha Wojtaszka.
Inter Actorem Felicem Iudaeum et Annam Tokarzowa Citatam: uwolnienie Tokarzowej po zaprzysiężeniu.
Inter Honoratum Piwowara [Kuchara?] Actorem et Honestum Mathiam Kępka: dylacja.

Sabbatho in Crastino Festi Sanctae Priscae Vir[ginis] et Martyris A.D. 1675.
Ex Instantia Honest[i] Jajczyk Testimonium:
1ma Testis Eva Kłopotowa Honesti olim Ioannis Kłopot Consors relicta Vidua zeznała o dziewczynie od Jajczyka, która chodziła z Bartoszową Kłopotową.
2da Honesta Zophia Honesti Stephani Kłopot Consors potwierdziła zeznanie o dziewczynie u Bartoszowej Kłopotowej."""),

    (167, "fol. 82r (74 / 82)", "1675",
     "Wyrok T. Jajczyk vs Bartoszowa Kłopotowa o dziewczynę Mariannę (20 grzywien vadium); proces J. Tokarza vs M. Ryczywołek o kradzież z komory (tydzień wieży i 5 grzywien)",
     "Tomasz Mazurek, Tomasz Jajczyk, Bartoszowa Kłopotowa, Marianna (dziewczyna), Jan Tokarz, Marcin Ryczywołek",
     "20 grzywien, 1 grzywna, 4 złp, 5 grzywien",
     "Trzecie zeznanie (Tomasza Mazurka) i wyrok w sprawie Tomasza Jajczyka przeciw Bartoszowej Kłopotowej o wydanie dziewczyny Marianny i 1 grzywny srebrem pod vadium 20 grzywien; proces Jana Tokarza przeciw Marcinowi Ryczywołkowi o kradzież z komory (sukmana, spodnie, 4 złp, miód i kożuch) — skazany na tydzień więzienia na Ratuszu i 5 grzywien na szpital św. Ducha.",
     """[fol. 82r]
3tius Testis Honestus Thomas Mazurek potwierdził zeznanie w sprawie dziewczyny u Bartoszowej Kłopotowej.
Inter Honestum Thomam Jajczyk et Honestam Kłopotowa Bartoszową ratione ablationis certae puellae nomine Marianna: wyrok nakazujący wydanie dziewczyny Marianny i 1 grzywny srebrem pod vadium 20 grzywien.
Inter Honestum Ioannem Tokarz Actorem et Honestum Martinum Ryczywołek Citatum: za kradzież z komory (sukmana, spodnie, 4 złp, miód i kożuch) skazany na więzienie na Ratuszu przez tydzień i 5 grzywien na szpital św. Ducha."""),

    (168, "fol. 82v (74v / 82v)", "1675",
     "Wygnanie M. Ryczywołka z miasta i poręka za niego; sesja po św. Agnieszce 1675 r.: kontumacja B. Wilczka vs W. Łaziński; J. Kłopotowa vs S. Kłopot",
     "Marcin Ryczywołek, Bartłomiej Wilczek (młynarz), Wojciech Łaziński (młynarz), Jadwiga Kłopotowa, Sebastian Kłopot, Marcin Duryc [Duraj?], Tomasz Jajczyk, Wawrzyniec Kowalik alias Owczarek, Wojciech Tokarz, Jan Tokarz",
     "10 grzywien",
     "Dokończenie wyroku na Marcina Ryczywołka (wygnanie z miasta i przedmieść pod karą 10 grzywien dla przechowujących); sesja ze środy po św. Agnieszce 1675 r.: kontumacja młynarza Bartłomieja Wilczka z pozwu młynarza Wojciecha Łazińskiego; nakaz stawienia chłopca i dziewczyny w sprawie Jadwigi Kłopotowej z Sebastianem Kłopotem; poręka Marcina Duryca, Tomasza Jajczyka i Wawrzyńca Kowalika za M. Ryczywołka przy areszcie rzeczy u Wojciecha Tokarza.",
     """[fol. 82v]
[...] Marcin Ryczywołek nie ma więcej przebywać przy mieście ani na przedmieściach pod karą więzienia i 10 grzywien dla przechowujących.
Actum Feria Quarta post Festum Sanctae Agnetis Vir[ginis] et Martyris prox[ima] Anno Dni 1675.
Honestus Bartholomaeus Wilczek Molitor ex p[ar]te H. Alberti Łaziński Molitoris Crasnicen[sis] contumax.
Inter Honestam Hedvigim Honesti olim Bartholomaei Kłopot Viduam et Sebastianum Kłopot: nakaz stawienia chłopca i dziewczyny.
Marcin Duryc [Duraj?], Thomas Jajczyk y Wawrzyniec Kowalik alias Owczarek ręczą za Marcina Ryczywołka, a rzeczy zostają pod aresztem u Wojciecha Tokarza."""),

    (169, "fol. 83r (75 / 83)", "1675",
     "Wielki proces P. Ogonka przeciw Żydowi M. Chai (przed św. Łukaszem 1675 r.) o zniszczenie bani gorzałczanej (90 złp) i pustoszenie słodowni (70 złp)",
     "Piotr Ogonek (kotlarz), Marek Chaja (Żyd kraśnicki)",
     "90 złp, 20 złp, 70 złp, 37 złp, 33 złp",
     "Sesja połączonego sądu radzieckiego i wójtowsko-ławniczego przed św. Łukaszem 1675 r.: akt oskarżenia Piotra Ogonka przeciw Żydowi Markowi Chai o zniszczenie przez 2 lata pędzenia gorzałki zastawionej za 20 złp bani gorzałczanej (szkoda 90 złp) oraz o spustoszenie słodowni wziętej w dzierżawę na 7 lat za 70 złp (z czego Żyd zapłacił 37 złp, a zalegał 33 złp).",
     """[fol. 83r]
Actum Crasnicii coram Iudicio composito tam Consulari quam et Advocatali et Scabinorum Feria Secunda ante Festum S. Lucae Evangelistae prox[ima] Anno 1675.
Inter Hon[estum] Petrum Ogonek Actorem et Infidelem Marek Chaia Civem Iudaeum Crasn[icensem].
Piotr Ogonek skarżył się na Żyda Marka Chaję: 1) o banię gorzałczaną zastawioną przed 3 laty za 20 złp, którą Marek Chaja przez 2 lata pędząc gorzałkę zniszczył na szkodę 90 złp; 2) o słodownię wybudowaną na namowę Żyda w dzierżawie na 7 lat za 70 złp (z czego wypłacił 37 złp, a 33 złp nie oddał) i spustoszoną."""),

    (170, "fol. 83v (75v / 83v)", "1675",
     "Dokończenie procesu P. Ogonka vs Żyd M. Chaja (żądanie 90 złp za banię i 30 złp rocznie za słodownię; obrona M. Chai kontraktem i dekretem)",
     "Piotr Ogonek, Marek Chaja (Żyd)",
     "90 złp, 30 złp, 40 złp, 33 złp",
     "Dokończenie rozprawy Piotra Ogonka przeciw Żydowi Markowi Chai: żądanie Ogonka zwrotu 90 złp za banię lub nowej bani oraz po 30 złp rocznie za 7 lat dzierżawy słodowni; odpowiedź Marka Chai powołującego się na dług 40 złp Ogonka, dekret sądu wójtowskiego oraz kontrakt spisany na 70 złp (z gotowością spłaty reszty 33 złp).",
     """[fol. 83v]
[...] Piotr Ogonek żądał zwrotu 90 złp za banię albo nowej bani oraz po 30 złp rocznie za słodownię przez 7 lat.
Pozwany Marek Chaja odpowiedział, że banię zatrzymał z powodu długu 40 złp na budynek słodowni (okazując dekret sądu wójtowskiego), a co do słodowni okazał kontrakt i kompromis, gotów oddać resztę zł 33."""),

    (171, "fol. 84r (76 / 84)", "1678",
     "Sesje z VII–VIII 1678 r.: skopanie ciężarnej żony J. Tkaika przez S. Pietrakowskiego; wielki proces miasta vs D. Bambina i W. Dziwanowski o spalenie Kraśnika",
     "Jan Tkaik [Tkaczyk?], Sebastian Pietrakowski [Piotrowski?], Dorota Bambina [Bąkowa?], Wojciech Dziwanowski, Jakub Stępkowski (podstarości kraśnicki)",
     "10 grzywien",
     "Sesja z 1678 r. (Rozesłanie Apostołów): skazanie Sebastiana Pietrakowskiego na tydzień więzienia, 10 grzywien i koszta leczenia za skopanie ciężarnej żony Jana Tkaika; sesja we Wniebowzięcie NMP 1678 r.: wielki proces instygatora i pospólstwa miasta Kraśnika (w obecności podstarościego Jakuba Stępkowskiego) przeciw Dorocie Bambinie i jej zięciowi Wojciechowi Dziwanowskiemu o wybuch pożaru i spalenie miasta Kraśnika.",
     """[fol. 84r]
Actum Crasnicii coram Off[ici]o Advocat[i] et Scab[inorum] Iur[atorum] Crasn[icensium] Feria 6ta in festo Divisionis Apostolorum prox[ima] Anno Dni 1678.
Inter Ioannem Tkaik [Tkaczyk?] Actorem et Sebastianum Pietrakowski [Piotrowski?]: za pobicie i skopanie ciężarnej żony aktora skazany na 1 tydzień więzienia, 10 grzywien i koszta leczenia.

Actum Crasnicii coram Off[ici]o composito Consulari Advocat[i] et Scab[inorum] Iur[atorum] Crasn[icensium] Feria 6ta ipso die Assumptionis B.V.M. prox[ima] Anno Dni 1678.
W sprawie między Instygatorem i Pospólstwem Miasta Kraśnika Aktorami a Dorotą Bambiną [Bąkową?] Mieszczką Kraśnicką i Wojciechem Dziwanowskim zięciem jej (w obecności Jakuba Stępkowskiego Podstarościego Kraśnickiego) o wzniecenie pożaru i spalenie miasta Kraśnika."""),

    (172, "fol. 84v (76v / 84v)", "1678",
     "Wyrok w sprawie pożaru Kraśnika: 200 złp z gruntów D. Bambiny i W. Dziwanowskiego dla pogorzelców; kontumacja J. Liska vs J. Kłopotek; A. Chudek",
     "Wojciech Dziwanowski, Dorota Bambina, Jan Karczewski [?] (kasztelan halicki), Jakub Lisek, Jan Kłopotek, Anna Chudek [Chudzik?]",
     "200 złp",
     "Dokończenie procesu o pożar Kraśnika z 1678 r.: mimo przysięgi oczyszczającej Wojciecha Dziwanowskiego z małżonką sąd (zgodnie z deklaracją pana dziedzicznego kasztelana halickiego) zasądza 200 złp z ich gruntów na poratowanie pogorzelców (z dopuszczoną apelacją do dworu); sesja po św. Marii Magdalenie 1678 r.: kontumacja Jakuba Liska z instancji Jana Kłopotka; sesja po św. Annie 1678 r.: dylacje J. Kłopotka z J. Liskiem oraz Anny Chudek.",
     """[fol. 84v]
[...] Wojciech Dziwanowski z małżonką swoją przysięgli że nie byli winni pożaru, jednak sąd (według deklaracji J.W. Pana Kasztelana Halickiego) zasądza z ich gruntów złotych dwieście (200 złp) na poratowanie pogorzelców, z apelacją do dworu.
Actum die Sabbato post Fest[um] S. Mariae Magdalenae prox[imo] Anno Dni 1678.
Contumax Iacobus Lisek ex Instantia Ioannis Kłopotek.
Actum Feria 4ta post Festum S. Annae Matris V.M. prox[imo] Anno Dni 1678.
Inter Ioannem Kłopotek Actorem et Iacobum Lisek Citatum: dylacja na inkwizycję.
Inter Annam Chudek [Chudzik?] Actorem et Mar[tinum?]: dylacja na świadków."""),

    (173, "fol. 85v (77v / 85v)", "1678",
     "Protestacja i wizja szkody P. Kołodzieja przeciw Aurelkowi; protestacja wdowy Gąskowej przeciw M. Piekarkiewiczowi",
     "Piotr Kołodziej, Aurelko [Gawrelko?], Ubald Janaszkowic (wójt), Paweł Czarowicz (ławnik), Tomasz Paichowic (ławnik), Gąskowa [Gęskowa?] (wdowa), Maciej Piekarkiewicz [Piekarczyk?]",
     "-",
     "Protestacja i wizja szkody w zbożu Piotra Kołodzieja przeciw Aurelkowi [Gawrelkowi?] (ławnicy Paweł Czarowicz i Tomasz Paichowic z ramienia wójta Ubalda Janaszkowica); sesja z 1678 r.: dylacja między P. Kołodziejem a Aurelkiem; protestacja wdowy Gąskowej [Gęskowej?] przeciw Maciejowi Piekarkiewiczowi o zabicie wieprza i nieposłuszeństwo burmistrzowi.",
     """[fol. 85v]
Protestatio Honesti Petri Kołodziey contra Aurelko [Gawrelko?].
Piotr Kołodziej protestuje przeciw Aurelkowi o szkodę w zbożu przez bydło; wizja ławników Pawła Czarowicza i Tomasza Paichowica z ramienia wójta Ubalda Janaszkowica.
Actum Crasnicii coram Iudicio Advoc[ati] et Scab[inorum] Anno Dni 1678.
Inter Petrum Kołodziey Actorem et Aurelko Citatum: dylacja na świadków.
Protestatio Viduae Gąskowey [Gęskowey?] contra Mathiam Piekarkiewicz [Piekarczyk?] Civem Crasn[icensem]: o zabicie wieprza i nieposłuszeństwo burmistrzowi."""),

    (174, "fol. 86r (78 / 86)", "1679",
     "Elekcja władz miejskich Kraśnika 1679 r.: ławnicy, burmistrz M. Sitarski, cechmistrzowie (T. Paichowic, M. Sitarski, P. Chmarowic, G. Fox, S. Balusik) i egzaktorowie",
     "Jan Chrzelewski, Sebastian Balusik, Jan Szymura, Paweł Słomkowski, Tomasz Paichowic, Piotr Kosiński, Stanisław Szymura, Marcin Sitarski (burmistrz / cechmistrz szewców), Paweł Chmarowic [Gmarowicz?] (rajca / cechmistrz krawców), Grzegorz Fox (cechmistrz kowali), Wojciech Kołodziejczyk (egzaktor)",
     "-",
     "Księga elekcji miejskich z 1679 r.: skład dawnych ławników (J. Chrzelewski, S. Balusik, J. Szymura, P. Słomkowski, T. Paichowic, P. Kosiński, S. Szymura), wybór asesora i burmistrza Marcina Sitarskiego, lista pięciu cechmistrzów (Archimagistri: kuśnierzy Tomasz Paichowic, szewców Marcin Sitarski, krawców Paweł Chmarowic, kowali Grzegorz Fox, tkaczy Sebastian Balusik) oraz wybór egzaktorów miejskich (w tym Wojciecha Kołodziejczyka).",
     """[fol. 86r]
1679. Scabini antiqui: Fam[atus] Ioannes Chrzelewski, Sebastianus Balusik, Ioannes Szymura, Paulus Słomkowski, Thomas Paichowic, Petrus Kosiński, Stanisław Szymura.
Proconsules: Martinus Sitarski (złożenie i przyjęcie urzędu z rachunkiem skarbu miasta).
In Archimagistros [Cechmistrzowie]:
- Pellionum (Kuśnierzy): Fam. Thomas Paichowic,
- Sutorum (Szewców): F. Martinus Sitarski Consul Crasn.,
- Sartorum (Krawców): Fam. Paulus Chmarowic [Gmarowicz?] Consul Crasn.,
- Fabrorum (Kowali): Fam. Gregorius Fox Scabinus Crasn.,
- Textorum (Tkaczy): Fam. Sebastianus Balusik Scabinus Crasn.
Exactores ad Exactiones Reipublicae Crasn.: Martinus... i Albertus Kołodziejczyk wybrani przez pospólstwo."""),

    (175, "fol. 86v (78v / 86v)", "1679",
     "Roty przysiąg urzędniczych i obywatelskich Kraśnika: Przysięga Radziecka, Przysięga Przysiężników (ławników) oraz Przysięga Nowego Mieszczanina",
     "Rada Miejska, Ława Przysięgła, Nowy Mieszczanin (formularze przysiąg)",
     "-",
     "Trzy pełne roty przysiąg miejskich wpisane przy elekcji 1679 r.: Przysięga Radziecka (wyjęta z Porządku), Przysięga Przysiężników (ławników sądzących według prawa magdeburskiego) oraz Przysięga Nowego Mieszczanina (przyjmowanego do prawa miejskiego Kraśnika).",
     """[fol. 86v]
Przysięga Radziecka Wyięta z Porządku.
Ja N. przysięgam P. Bogu Wszechmogącemu y Panu memu Miłościwemu, iż wszystkiemu Pospólstwu Miasta tego będę wierny y sprawiedliwy, tak bogatym jako y ubogim, sąsiadom y gościom, praw y przywilejów przestrzegać, tajemnic miejskich nikomu nie objawiać, sierot i wdów bronić... Tak mi P. Boże dopomoż.

Przysięga Przysiężnikow.
Ja N. przysięgam P. Bogu Wszechmogącemu, iż w sądzie tym miasta tego sprawiedliwie sądzić i wydawać będę według prawa majdeburskiego i przywilejów miejskich... Tak mi P. Boże dopomoż.

Przysięga Nowego Mieszczanina.
Ja N. przysięgam Bogu Wszechmogącemu, iż chcę być wiernym i posłusznym Radzie tego miasta, tajemnic miejskich nie wyjawiać, do pomnożenia dobra pospolitego się przykładać i niesprawiedliwościom sprzeciwiać... Tak mi P. Boże dopomoż.""")
]

for nr, pag, rok, opis, osoby, kwoty, regest, trans in raw_scans:
    if any(x in opis.lower() for x in ["dekret", "wyrok", "proces", "bójk", "pobic", "podpal", "egzekuc", "obdukc", "kradzież", "skarga", "kontumac", "skopanie", "tumult", "wygnanie"]):
        kat = "Sądownictwo i Sprawy Karne"
    elif any(x in opis.lower() for x in ["kontrakt", "sprzedaż", "dług", "złp", "podat", "elekc", "przysięg"]):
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

assert len(main_data) == 175, f"Blad: oczekiwano 175 skanow, jest {len(main_data)}"

with open("main_data_j21_part7.json", "w", encoding="utf-8") as f:
    json.dump(main_data, f, ensure_ascii=False, indent=2)

print(f"Zapisano main_data_j21_part7.json: {len(main_data)} skanow.")
