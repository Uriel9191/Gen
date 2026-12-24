# -*- coding: utf-8 -*-
import json

with open("main_data_j21_part11.json", "r", encoding="utf-8") as f:
    main_data = json.load(f)

assert len(main_data) == 275, f"Oczekiwano 275 skanow, jest {len(main_data)}"

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6989934"
SYGN = "35/40/0/1/21"

raw_scans = [
    (276, "fol. 137v (129v / 137v)", "1679",
     "Ciąg dalszy zeznań o pożarze Kraśnika: 6. świadek M. Łysak [Łyszczak?] o sporze Żyda Szmula z Karaskową i winiarką Urszulą o poduszki",
     "Wojciech Karaski, Karaskowa, Szmul (Żyd), Urszula (winiarka), M. Łysak [Łyszczak?]",
     "-",
     "Ciąg dalszy zeznań świadków z instancji Wojciecha Karaskiego: dokończenie zeznania 5. świadka oraz obszerne zeznanie 6. świadka o rozmowie Żyda Szmula z Karaskową i winiarką Urszulą na temat poduszek zabranych podczas pożaru miasta.",
     """[fol. 137v]
[...] o poduszkach, wyszła była z bożnicy Żydówka i płakała [...] z wielką żałością, mówiąc: co mi po tym wszystkim kiedy mi zginęły poduszki, a ta winiarka Urszula rzekła: nie płacz Żydówko, będą twoje poduszki.

6tus Testis [M. Łysak / Łyszczak?] z Kraśnika to zeznał pod przysięgą: W przeszły poniedziałek po południu przyszedł do mnie Żyd Szmul i zaraz począł mówić o Karaskowej żeby się z nią zgodzić o tę zgubę co na wsi mu powiedziano, że Karaskowa wzięła poduszki. Na to Karaskowa rzekła: nie brałam nigdy twoich poduszek, niech mię Bóg skarze jeśli co mam z twego. A Żyd Szmul począł zaraz wyzywać ją i szkalować bardzo, mówiąc: oddaj poduszki, bo wiem że masz. Wtem nadeszła winiarka Urszula i rzekła: nie krzycz Żydzie na Karaskową, bo to nie ona brała, ale ja sama wzięłam z rąk twoich podczas ognia gdy zgorzało miasto, a ty Żydzie nie pamiętasz kiedyśmy z Opola wracali z Karaskim. To zeznaję pod przysięgą."""),

    (277, "fol. 138r (130 / 138)", "1679",
     "Zeznanie 7. świadka (Wigdor starszy żydowski) o skórach wołowych; sprawa Żyda Szmula przeciwko Wojciechowi Karaskiemu i jego żonie o 4 poduszki",
     "Wigdor (starszy żydowski), Karaskowa, Wojciech Karaski, Szmul (Żyd), Urszula (winiarka)",
     "20 złp",
     "Siódmy świadek — Wigdor, starszy żydowski kraśnicki — zeznał pod przysięgą żydowską, że podczas pożaru przybiegła Karaskowa (gdy jej mąż był na jarmarku w Opolu) i pomagała ratować skóry wołowe z ognia; poniżej początek sprawy sądowej Żyda Szmula przeciwko Wojciechowi Karaskiemu i jego małżonce o 4 poduszki z wozu (wartości 20 złp), w której pozwany stawił winiarkę Urszulę (ciąg dalszy na fol. 138v–139r).",
     """[fol. 138r]
[...] do samego Urszuli y do drugiej [...] aby mi na Karaskową przysięgała, gdyż ja nikogo nie winię tylko tę Urszulę.

7mus Testis Niewierny Żyd Wigdor Starszy Kraśnicki to pod zakonem swoim zeznał: Kiedy miasto gorzało przybiegła do mnie Karaskowa (bo mąż jej był w Opolu na jarmarku) a mieliśmy skóry wołowe na jarmarku rozłożone, prosiła mnie abym ratował te skóry aby nie zgorzały, y doradziłem jej żeby rzuciła owe skóry w studnię, y bawiła się około tych skór ratując je aż prawie miasto zgorzało, a potem oddała te skóry. To prawdziwie zeznawam.

Inter Infidelem Smul Iudaeum Actorem et Albertum Karaski ac Consortem eius Citat[os].
Skarżył się Żyd Szmul Aktor na pozwanego Karaskiego i małżonkę jego iż małżonka jego podczas ognia pobrała mu cztery poduszki z wozu, o które dawniej dochodził, wartości złotych 20, wozem uciekając. Pozwany Karaski odpowiedział że o tym nie wie i nie słyszał, bo w Opolu na jarmarku był tego dnia, małżonka zaś odpowiada że żadnych poduszek nie brała ani widziała. Aktor Szmul stawił winiarkę Urszulę która przyznała o poduszkach, aby ta sama przed sądem zeznała..."""),

    (278, "fol. 138v (130v / 138v)", "1679",
     "Ciąg dalszy procesu Żyda Szmula vs W. Karaskiego: zeznanie winiarki Urszuli (przyznanie się do zabrania 4 poduszek podczas pożaru i złożenie winy na siebie)",
     "Szmul (Żyd), Wojciech Karaski, Karaskowa, Urszula (winiarka), Ryfka (Żydówka)",
     "-",
     "Ciąg dalszy rozprawy Żyda Szmula przeciwko Karaskiemu (fol. 138v): szczegółowa relacja o zachowaniu się podczas pożaru (ratowaniu dzieci na ręku i wyrzucaniu rzeczy z komory przez Ryfkę Żydówkę), po czym winiarka Urszula dobrowolnie przyznała przed sądem, że to ona sama (a nie Karaskowa) zabrała 4 poduszki w czasie ognia (ciąg dalszy dekretu na fol. 139r).",
     """[fol. 138v]
[...] Podczas ognia gdy wybiegała z miasta trzymając dziecię na ręku, a przybiegłszy do komory żydowskiej wyrzucała Ryfka z komory rzeczy, a inni ratowali, wtem przed nią rzucono poduszki dwie małe dziecięce proste a dwie wielkie, i Karaskowa też ratowała na cmentarzu. Tamże Żyd Szmul prosił Karaskową aby mu oddała, lecz ona nie brała, tylko Urszula winiarka przyznała przed sądem że ona sama wzięła te cztery poduszki podczas ognia, mówiąc: nie ma żadnej winy Karaskowa, bo ja sama wzięłam i oddam, a Żyd Szmul niepotrzebnie nas szkaluje i wini o te poduszki. Sąd tedy widząc iż sprawa jest jasna i przyznana przez białogłowę Urszulę, przystąpił do dekretu..."""),

    (279, "fol. 139r (131 / 139)", "1679",
     "Dekret uwalniający W. Karaskiego i żonę od zarzutów Żyda Szmula (skierowanie sprawy przeciw winiarce Urszuli); obdukcja ran Szymona Piotrowskiego pobitego w polu przez ojczyma Jakuba Plewnika",
     "Wojciech Karaski, Karaskowa, Szmul (Żyd), Urszula (winiarka), Szymon Piotrowski, Jakub Plewnik (ojczym), Tomasz Parobek (ławnik), Stanisław Grymuszka (ławnik), Wojciech Janaszkowic (wójt)",
     "-",
     "Zakończenie procesu Żyda Szmula: sąd uwalnia Wojciecha Karaskiego i jego żonę od wszelkich pretensji i nakazuje Żydowi dochodzić szkody wyłącznie na winiarce Urszuli (która przyznała się do zabrania poduszek); poniżej obdukcja ran Szymona Piotrowskiego (delegowani przez wójta Wojciecha Janaszkowica ławnicy Tomasz Parobek i Stanisław Grymuszka) zadanych w polu przez ojczyma Jakuba Plewnika z żoną i synem (ciąg dalszy na fol. 139v).",
     """[fol. 139r]
[...] stronie dołożyć się starał, za swoją szkodą tedy proces przeciwko Karaskiemu o te poduszki upada, a winiarka Urszula ma odpowiadać.
Sąd niniejszy przesłuchawszy pilnie kontrowersyi stron obydwu y wszystkich okoliczności sprawy tej dobrze uważywszy: Ponieważ ta białogłowa Urszula na której wyznaniu Żyd Aktor za fundament sprawy swej ma, sama jaśnie i dobrowolnie przed sądem przyznała że ona sama a nie Karaskowa poduszki cztery podczas ognia wzięła, przeto sąd uwalnia Karaskiego z małżonką od niniejszej sprawy, a Żyd Aktor ma dochodzić swojej szkody na białogłowie Urszuli. Który dekret Żyd Aktor przyjął do Akt zapisano.

Z ramienia Sławetnego P. Wojciecha Janaszkowica Wójta y Sędziego Kraśnickiego deputowani byli Sławetni Panowie Tomasz Parobek [?] y Stanisław Grymuszka ławnicy przysięgli którzy widzieli u Szymona Piotrowskiego rany takowe: Naprzód plecy wszystkie krwawe z pobicie od szyi aż do lędźwi, nogi obie stłuczone, ręce obie na łokciach krwawe. W czym daje winę ojczymowi swemu Jakubowi Plewnikowi i żonie jego y synowi, którzy w polu kradnąc go zbili, także matkę jego pobili i w chustę zawinioną z pola wyprowadzili..."""),

    (280, "fol. 139v (131v / 139v)", "1679",
     "Dokończenie skargi Sz. Piotrowskiego; sesja po św. Marii Magdalenie 1679 r.: obdukcja ran Jana Grudniowica pobitego na ulicy przez braci Wojciecha i Jana Żydków",
     "Szymon Piotrowski, Jakub Plewnik, Jan Grudniowic [Grudzień?], Wojciech Żydek, Jan Żydek, Jan Chrzelewski (ławnik), Sobestian Balcerowski [?] (ławnik)",
     "-",
     "Dokończenie obdukcji i skargi Szymona Piotrowskiego na ojczyma Jakuba Plewnika; poniżej sesja w poniedziałek po św. Marii Magdalenie 1679 r.: protestacja i obdukcja ran Jana Grudniowica napadniętego i pobitego na ulicy miejskiej przez braci rodzonych Wojciecha i Jana Żydków (delegowani ławnicy Jan Chrzelewski i Sobestian opisali rany głowy, oczu, ucha i palców — ciąg dalszy na fol. 140r).",
     """[fol. 139v]
[...] także y matkę swoją starą zbił, iż ledwie z pola uciekła, a teraz się przed sądem protestuje aby go od ojczyma obroniono. Co jest zapisano.

Actum Feria 2da post Festum S. Mariae Magdalenae prox[imo] A.D. 1679.
Obductio Vulnerum Ioanni Grudniowic.
Przyszedłszy do urzędu pomieniony Grudniowic żałośnie y według prawa jako mógł najlepiej solenniter protestował się przeciwko Żydkom braci rodzonej, a osobliwie Wojciechowi Żydkowi jako pryncypałowi a drugiemu Janowi Żydkowi bratu rodzonemu, iż bez żadnej przyczyny napadli na dobrowolnej drodze to jest na ulicy w mieście i bili go jak się im podobało. Na lepszy dowód byli deputowani Jan Chrzelewski y Sobestian [Balcerowski?] ławnicy przysięgli którzy widzieli takowe razy: Naprzód razów dwa w wierzchu głowy i dwa pod uchem lewym, jeden w członku drugim, nad okiem krwawy raz, ucho lewe stłuczone, krwawe na członku..."""),

    (281, "fol. 140r (132 / 140)", "1679",
     "Dokończenie obdukcji J. Grudniowica; zeznania 2 świadków (pracowity Wojciech Konopacki i Agnieszka Gąskowa) o pobiciu J. Grudniowica na ulicy żydowskiej przez braci Żydków",
     "Jan Grudniowic [Grudzień?], Wojciech Żydek, Jan Żydek, Wojciech Konopacki (pracowity), Stanisław Markowic [?], Agnieszka Gąskowa [Gąsiorkowa?]",
     "-",
     "Dokończenie opisu ran Jana Grudniowica (plecy, barki, palce); poniżej zeznania dwóch pierwszych świadków z instancji Jana Grudniowica: 1) pracowity Wojciech Konopacki zeznał pod przysięgą, że widział jak na ulicy żydowskiej bracia Żydkowie pobili Grudniowica bez żadnej przyczyny kijem i zrzucili na ziemię; 2) uczciwa Agnieszka Gąskowa potwierdziła dokładnie zeznanie pierwszego świadka.",
     """[fol. 140r]
[...] na barku raz tłuczony, krwawy, w tyle głowy na karku raz, na łopatce lewej raz tłuczony, na plecach razy trzy krwawe, prezentował włosy z głowy wyrwane, z których ran daje winę braciom Żydkom jako wyżej. D[ecretum] est.

Testimonium ex parte Ioannis Grudniowic.
Laboriosus Albertus Konopacki to pod przysięgą zeznał: Iż dnia wczorajszego byłem w potrzebie swojej na ulicy żydowskiej, tam szedł Jan Grudniowic, a wyszedszy z sieni Stanisław Markowic [?] y bracia Żydkowie uderzyli Grudniowica niewinnie w głowę raz y drugi, aż upadł na ziemię, a potem go bili kijem y obuchami bez litości, aż go ludzie ledwie obronili, mówił tylko: nie bijcie niewinnego. Więcej nie wiem.

2dus Testis Honesta Agnes Gąskowa [Gąsiorkowa?] toż samo jako pierwszy świadek zeznała dokładnie, jak Grudniowic mówił: dajcie pokój, na drodze idę, a oni go bili jak się im podobało."""),

    (282, "fol. 140v (132v / 140v)", "1679",
     "Zeznania Żydów Feliksa i Abla o bójce na ulicy żydowskiej (udział włodarza dworskiego); zeznanie W. Konopackiego z instancji Żyda Icka",
     "Feliks (Żyd), Jan Grudniowic, Abel (Żyd), Wojciech Konopacki, Icek alias Stolarz [?] (Żyd)",
     "-",
     "Dalsze zeznania o zajściu na ulicy żydowskiej: 3) niewierny Żyd Feliks zeznał pod przysięgą żydowską, że widział jak bito Grudniowica, chcąc mu suknie zdjąć, aż włodarz dworski kazał go puścić; 4) niewierny Żyd Abel potwierdził, że włodarz wołał żeby nie bić; poniżej zeznanie Wojciecha Konopackiego z instancji Żyda Icka o konflikcie z Żydkami i interwencji instygatora.",
     """[fol. 140v]
3tius Testis Niewierny Żyd Felix to pod przysięgą zakonu swego zeznał: Ja widziałem jak bito Grudniowica y suknie mu chcieli zdejmować, ale włodarz dworski przyszedł i kazał go puścić, mówiąc: nie bijcie go, bo zabijecie, aż go ludzie ledwie odbili. Więcej nie wiem.
4tus Testis Niewierny Żyd Abel toż zeznał że włodarz wołał aby go nie bić bo go zabiją, aż go ludzie odbili. Więcej nie wiem.

Testimonium ex parte Iudaei Icka alias Stolarza [?].
Laboriosus Albertus Konopacki to pod przysięgą zeznał: Żem był na jarmarku, widziałem jak Żydkowie bracia poszli z kijem za Żydem Ickiem i pobili go, mówiąc: dawnoś was ćwiertowano, a teraz jeszcze nie przestajecie... Więcej nie wiem."""),

    (283, "fol. 141r (133 / 141)", "1679",
     "Sesja po św. Andrzeju 1679 r.: Żyd Feliks vs Jakub Lis (o dług z karczmy); Jakub Smogorzewski vs Sądecki; zeznanie dla P. Kołodzieja; Piotr Kołodziej vs wdowa Pankowa",
     "Feliks (Żyd), Jakub Lis, Jakub Smogorzewski [Smogorzowski?], Sądecki [?], Piotr Kołodziej, Pankowa (wdowa)",
     "12 złp",
     "Sesja w piątek po św. Andrzeju Apostole 1679 r.: 1) sprawa Żyda Feliksa przeciwko Jakubowi Lisowi o 12 złp za piwo i wódkę z karczmy w Batorzu/Zakrzewiu (dylacja do niedzieli); 2) sprawa Jakuba Smogorzewskiego przeciwko Sądeckiemu o dług (dylacja na świadków); 3) zeznanie wdowy z instancji Piotra Kołodzieja; 4) sprawa Piotra Kołodzieja przeciwko wdowie Pankowej o nakaz zwrotu rzeczy i konia (ciąg dalszy na fol. 141v).",
     """[fol. 141r]
Actum Feria 6ta post Festum S. Andreae Ap[ostoli] 1679.
Inter Perfidum Felicem Iudaeum Actorem et Iacobum Lis ac Consortem eius Citat[os].
W sprawie o złotych dwanaście (12 złp) za trunek w karczmie przez Aktora Żyda Feliksa Jakubowi Lisowi pożyczony, pozwany Lis z małżonką swoją przyznał dług, prosząc tylko o dylacyą do niedzieli przyszłej na zapłacenie, na co Aktor pozwolił.

Inter Famatum Iacobum Smogorzewski Actorem et Sądecki [?] Citat[um].
Pozwany nie zna się do długu, o który Aktor się skarży, tedy sąd daje w tej sprawie dylacyą na świadki.

Testimonium ex parte Kołodziej.
Wdowa zeznała że w dzień sobotni widziała jak Pankowa przyszła do domu Kołodzieja po rzeczy.

Inter Petrum Kołodziej Actorem et Pankowa Viduam ac Filiam eius Citat[as].
Ponieważ się to jaśnie pokazało iż pozwana nie mając żadnego dokumentu zabrała rzeczy i konia Aktorowi, przeto sąd nakazuje..."""),

    (284, "fol. 141v (133v / 141v)", "1679",
     "Dokończenie dekretu P. Kołodzieja vs wdowy Pankowej (3 grzywny winy); contumacia Wojciecha Dziewanowskiego vs Żyda Bera (nakaz egzekucji); Rybakowa vs Jakub Wardęga (8 złp)",
     "Piotr Kołodziej, Pankowa (wdowa), Wojciech Dziewanowski [Dzierżanowski?], Ber (Żyd), Rybakowa (wdowa), Jakub Wardęga",
     "3 grzywny, 8 złp",
     "Dokończenie wyroku w sprawie Piotra Kołodzieja przeciwko wdowie Pankowej (nakaz zwrotu rzeczy oraz 3 grzywien kary sądowej); poniżej kontumacja Wojciecha Dziewanowskiego z powództwa niewiernego Żyda Bera (egzekucja na dobrach); u dołu sprawa Rybakowej przeciwko Jakubowi Wardędze o 8 złp długu.",
     """[fol. 141v]
[...] aby pozwana Pankowa oddała wszystkie rzeczy Aktorowi, które zabrała bez żadnego prawa, a za to bezprawne zabranie ma dać 3 grzywny kary sądowej oraz pokryć koszta prawne. D[ecretum] est.

Albertus Dziewanowski [Dzierżanowski?] Contumax ex parte Perfidi Bera Iudaei.
Ponieważ pozwany na terminach wyznaczonych nie stanął ani nie zapłacił długu według dekretu, sąd nakazuje egzekucyą na dobrach pozwanego aż do zupełnej satysfakcyi Aktora Żyda Bera.

Inter Rybakowa Actricem et Iacobum Wardęga Citat[um].
Sąd nakazuje aby pozwany Jakub Wardęga oddał Aktora [Aktorkę] złotych 8 długu za powróz i inne rzeczy do tygodnia. D[ecretum] est."""),

    (285, "fol. 142r (134 / 142)", "1679",
     "Sesja przed Narodzeniem NMP 1679 r.: zeznania 2 świadków (Macieja Mikołajowskiego i Benedykta) z instancji Wojciecha Karaskiego o namawianiu do krzywoprzysięstwa przez Żyda Szmula",
     "Maciej Mikołajowski [Mikołajczyk?], Wojciech Karaski, Szmul (Żyd), Benedykt [Kowal?]",
     "2 złp",
     "Sesja w piątek przed Narodzeniem NMP ('ante Festum Nativitatis B. Mariae') 1679 r.: dwa zeznania z instancji Wojciecha Karaskiego obciążające Żyda Szmula o próby przekupstwa świadków: 1) uczciwy Maciej Mikołajowski zeznał, że Żyd Szmul przychodził do niego do domu i obiecywał mu 2 złp nagrody i dobrą kolację, byleby zeznał przeciwko Karaskiemu; 2) świadek Benedykt zeznał pod przysięgą, że Szmul Żyd chodził do niego przez trzy dni, prosząc i obiecując dobrą zapłatę za zeznanie przeciw Karaskiemu, lecz ten odmówił.",
     """[fol. 142r]
Actum Feria 6ta ante Festum Beatissimae B. Mariae ad Nives [Nativitatis] [1679].
Testimonium ex parte Alberti Karaski.
Honestus Mathias Mikołajowski [Mikołajczyk?] to pod przysięgą zeznał przez podniesienie dwóch palców ku niebu: Niedziel temu dwie po jarmarku przyszedł do mnie w dom Żyd Szmul i prosił mnie abym zeznawał na Karaskiego za 2 złote, które mi obiecał, ale ja odmówiłem mówiąc: trudno sumienie przedawać, bo nie wiem nic o tym. Tenże Szmul przyszedł drugi i trzeci raz, obiecując dobrą nagrodę i kolacyą, żebym tylko zeznał na Karaskiego.

2dus Testis Honestus Benedictus to pod przysięgą zeznał: Że Żyd Szmul tydzień temu chodził do mnie przez trzy dni prosząc mnie abym mu zeznał na Karaskiego, ale jam powiedział że nie widziałem nic i nie mogę przysięgać na rzecz niewiadomą, choć mi obiecywał dobrą zapłatę."""),

    (286, "fol. 143r (135 / 143)", "1679",
     "Sesja przed Narodzeniem NMP / Podwyższeniem Krzyża 1679 r.: obdukcja ran Aleksandra Lachowskiego pobitego przez W. Kominka w gospodzie żydowskiej; sesja przed Podwyższeniem Krzyża: skarga A. Lachowskiego",
     "Aleksander Lachowski [Lachorowski?], Wojciech Kominek, Sobestian Polusiewicz (ławnik), Tomasz Pąskowicz (ławnik), Żyd Żółty [?]",
     "-",
     "Uwaga: brak fol. 142v w mikrofilmie (po 142r następuje 143r). Sesja w środę przed Narodzeniem NMP 1679 r.: obdukcja ran Aleksandra Lachowskiego dokonana przez ławników Sobestiana Polusiewicza i Tomasza Pąskowicza (rany na czole, pod okiem, żuchwie i barkach zadane w gospodzie żydowskiej przez Wojciecha Kominka i jego pomocników); poniżej sesja w poniedziałek przed Podwyższeniem Krzyża Św. 1679 r.: skarga Aleksandra Lachowskiego (tu zapisany jako Różyński/Lachowski) przeciw Wojciechowi Kominkowi (ciąg dalszy na fol. 143v).",
     """[fol. 143r — brak fol. 142v]
Actum Feria 4ta ante Festum Nativitatis Mariae Virginis [1679].
Obductio Vulnerum Alexandri Lachowski [Lachorowski?].
Z ramienia P. Wójta byli deputowani Sławetni P. Sobestian Polusiewicz y Tomasz Pąskowicz ławnicy przysięgli kraśniccy którzy widzieli u Aleksandra Lachowskiego takowe razy: Naprzód pod prawym okiem rana przecięta krwawa o półtora członka głęboka, item na środku czoła raz krwawy głęboki, item nad brwią prawą raz krwawy zbity, item prawa skroń i żuchwa spuchła, item rana krwawa na lewym boku i plecach, z których ran daje winę Wojciechowi Kominkowi y pomocnikom jego, którzy napadli na niego w gospodzie żydowskiej y na zabicie zbili. Solenniter protestuje się.

Actum Feria 2da ante Festum Exaltationis S. Crucis Anno Dni 1679.
Aktor Aleksander Lachowski oskarżył pozwanego Wojciecha Kominka o najście na gospodę gdzie stał z Żydem Żółtym y tam go zdradziecko zbił, pozwany odpowiada że się nie zna..."""),

    (287, "fol. 143v (135v / 143v)", "1679",
     "Dylacja A. Lachowskiego; zeznania 3 świadków (Maciej Polusiewicz, Stanisław, Tomasz Winiarz) z instancji Aleksandra Lachowskiego o pobiciu w gospodzie żydowskiej przez Kominka",
     "Aleksander Lachowski, Maciej Polusiewicz, Szymon (pasierb Kominka), Wojciech Kominek, Stanisław (mieszczanin), Tomasz Winiarz, Paweł Dymowski",
     "-",
     "Dylacja dla A. Lachowskiego na postawienie świadków; poniżej zeznania 3 świadków z instancji Aleksandra Lachowskiego: 1) uczciwy Maciej Polusiewicz zeznał pod przysięgą, że w gospodzie u Żyda byli Lachowski i Szymon pasierb Kominka, a potem wpadł Kominek i w sieni Lachowskiego zbił i przewrócił; 2) mieszczanin Stanisław potwierdził zbicie Lachowskiego przez Kominka i żonę; 3) Tomasz Winiarz zeznał o wywleczeniu Lachowskiego do sieni i pobiciu przez Kominka i Pawła Dymowskiego (ciąg dalszy na fol. 144r).",
     """[fol. 143v]
[...] Sąd niniejszy wysłuchawszy kontrowersyi stron daje dylacyą Aktorowi na świadectwo do przyszłego terminu.

Testimonium ex parte Alexandri Lachowski.
1. Honestus Mathias Polusiewicz Civis Crasn[icensis] to pod przysięgą zeznał: Tydzień temu w dzień niedzielny byliśmy w gospodzie u Żyda gdzie y Lachowski był, tam Szymon pasierb Kominków tańcował z żoną, a Kominek nie dopuścił tańcować, potem wyszedł Lachowski na ganek i tam go Kominek zbił i pchnął, aż na ziemię upadł, a ludzie z trudem ich rozwiedli.
2dus Testis Honestus Stanisław Civis Crasn[icensis] to pod przysięgą zeznał że widział jak Kominek z żoną swoją bili Lachowskiego w sieni.
3tius Testis Tomasz Winiarz zeznał pod przysięgą: Gdy ludzie rozwiedli Lachowskiego z Szymonem pasierbem Kominkowym, tenże Kominek wyszedł do sieni i uderzył Lachowskiego w twarz aż upadł..."""),

    (288, "fol. 144r (136 / 144)", "1679",
     "Dokończenie zeznania Tomasza Winiarza; zeznanie Krystyny żony Mateusza Ćwikły z instancji Kominka o bójce w gospodzie żydowskiej",
     "Tomasz Winiarz, Aleksander Lachowski, Wojciech Kominek, Krystyna Ćwikłowa (żona Mateusza Ćwikły), Szymon (pasierb), Paweł Dymowski",
     "-",
     "Dokończenie zeznania Tomasza Winiarza o ucieczce Lachowskiego ze sieni po ciosie od Kominka; na dole strony zeznanie z instancji Kominka złożone przez uczciwą Krystynę żonę Mateusza Ćwikły o tym, jak w czasie tańców w gospodzie żydowskiej doszło do bójki między Lachowskim a Szymonem i Pawłem Dymowskim (ciąg dalszy na fol. 144v).",
     """[fol. 144r]
[...] przerzeczony Tomasz zeznał że drzwi wysadził y uderzył go w twarz aż upadł na ziemię, a ledwo go ludzie uratowali od Kominka y Pawła syna Dymowskiego.

Testimonium ex parte Kominek.
Honesta Christina Matei Ćwikła [żona] to pod przysięgą zeznała: Gdy byłam w gospodzie u Żyda gdzie Lachowski tańcował z Szymonem pasierbem Kominka, przyszedł tam Paweł Dymowski i zaczęli się wadzić i bić, a potem wyszli do sieni..."""),

    (289, "fol. 144v (136v / 144v)", "1679",
     "Dokończenie zeznania Krystyny Ćwikłowej; sesja po św. Mateuszu 1679 r.: A. Lachowski vs W. Kominek, Sz. Prymka i J. Różyński; sesja przed św. Michałem: Żyd Feliks vs Jakub Lis",
     "Krystyna Ćwikłowa, Aleksander Lachowski, Wojciech Kominek, Szymon Prymka, Jakub Różyński, Paweł Dymowski, Feliks (Żyd), Jakub Lis",
     "kilkaset złp",
     "Dokończenie zeznania Krystyny Ćwikłowej o bójce u Żyda; poniżej sesja w piątek po św. Mateuszu 1679 r.: sprawa Aleksandra Lachowskiego przeciw Wojciechowi Kominkowi, Szymonowi Prymce, Jakubowi Różyńskiemu i Dymowskiemu (nakaz inkwizycji); na dole sesja w poniedziałek przed św. Michałem Archaniołem 1679 r.: sprawa Żyda Feliksa przeciwko Jakubowi Lisowi o poręczenie za bałabana na kilkaset złotych (dylacja do środy).",
     """[fol. 144v]
[...] Paweł Dymowski z Szymonem poszli do sieni i tam pobili Lachowskiego, a Kominek potem wyszedł na dwór, gdzie ludzie ich rozwadzali.

Actum Feria 6ta post Festum S. Matthaei Ap[ostoli] et Evang[elistae] prox[ima] 1679.
Inter Alexandrum Lachowski Actorem et Albertum Kominek, Simonem Prymka ac Iacobum Różyński et Dymowski Citat[os].
W sprawie Aleksandra Lachowskiego o pobicie i zbrodnicze zranienie Aktora z towarzyszami, sąd nakazuje inkwizycyą i dokładne zrozumienie sprawy.

Actum Feria 2da ante Festum S. Michaelis Archangeli 1679.
Inter Perfidum Iudaeum Felicem Actorem et Iacobum Lis Citat[um].
Skarżył Aktor Żyd na pozwanego iż ręczył za bałabana, którego odebrał z kramu na kilkaset złotych, pozwany odpowiada że nie ręczył, sąd daje dylacyą do środy na ekstrakt ksiąg."""),

    (290, "fol. 145r (137 / 145)", "1679",
     "Sesja w wilię św. Michała 1679 r.: protestacja Pawła Różyńskiego z synem vs W. Kominka i Sz. Soleckiego; sprawa Żyda Izydora Herszka vs winiarza Grzegorza o wino",
     "Paweł Różyński, Jakub Różyński, Wojciech Kominek, Szymon Solecki, Izydor Herszko (Żyd), Grzegorz (winiarz)",
     "-",
     "Górny dopisek o dylacji; poniżej sesja w czwartek przed św. Michałem Archaniołem 1679 r.: protestacja Pawła Różyńskiego i syna jego przeciwko Wojciechowi Kominkowi i Szymonowi Soleckiemu o napaść i pobicie Lachowskiego; na dole sprawa Żyda Izydora Herszka przeciwko winiarzowi Grzegorzowi o wyprowadzenie wina bez zapłaty (nakaz przysięgi oczyszczającej lub zwrotu).",
     """[fol. 145r]
[...] nie stanął na terminie bliskim przyszłym.

Actum Feria Quarta ante Festum S. Michaelis Arch[angeli] prox[ima] 1679.
Protestatur Hon[estus] Paulus Różyński suo et Filii sui nomine Contra Albertum Kominek et Simonem Solecki o to iż oni sami namówiwszy się zdradziecko napadli na Aleksandra Lachowskiego i pobili go srodze, o co się protestują. D[ecretum] est.

Inter Perfidum Iudaeum Izydor Herszko Actorem et Gregorium Winiarz Citat[um].
Skarżył Aktor Żyd na pozwanego winiarza iż mu wywiózł wino z piwnicy bez zapłaty, pozwany nie przyznaje się do tego aby miał brać wino bez wiedzy, sąd nakazuje przysięgę pozwanemu że wina nie brał ani nie wywoził z winiarni Aktora. D[ecretum] est."""),

    (291, "fol. 145v (137v / 145v)", "1679",
     "Dekret Żyd Feliks vs Jakub Lis (odesłanie po dokumenty); Paweł Różyński z synem Jakubem vs Wojciech Kominek i Szymon Solecki (dylacja i kontraprotestacja)",
     "Feliks (Żyd), Jakub Lis, Paweł Różyński, Jakub Różyński, Wojciech Kominek, Szymon Solecki",
     "-",
     "Dekret w sprawie Żyda Feliksa przeciwko Jakubowi Lisowi o zastaw w Batorzu/Zakrzewiu (dylacja na pokazanie dokumentów); poniżej sprawa Pawła Różyńskiego z synem Jakubem przeciwko Wojciechowi Kominkowi i Szymonowi Soleckiemu (pozwani nie przyznają się do pobicia Lachowskiego, żądają terminu; na dole protestacja Pawła Różyńskiego).",
     """[fol. 145v]
Inter Felicem Iudaeum Actorem et Iacobum Lis ac Consortem eius Citat[os].
W sprawie o niepłacenie długu z Batorza Aktorowi, pozwany tłumaczy się iż dług nie był jego tylko na żonę, a Aktor pokazuje dokumenta i zapisy, sąd daje dylacyą pozwanemu na okazanie dokumentów do przyszłego sądu. D[ecretum] est.

Inter Paulum Różyński et Simonem [Iacobum] Filium Actores et Albertum Kominek ac Simonem Solecki Citat[os].
Iż pozwani nie przyznają się aby mieli bić Lachowskiego, ale żądają od sądu terminu na stawienie świadków i odparcie skargi. D[ecretum] est.
Na dole: Et in continenti Paulus Różyński protestatus est..."""),

    (292, "fol. 146r (138 / 146)", "1679",
     "Sesja po św. Franciszku 1679 r.: wyrok w sprawie Pawła i Jakuba Różyńskich przeciwko W. Kominkowi i Sz. Soleckiemu (więzienie 12 niedziel i 30 grzywien kary za pobicie Lachowskiego)",
     "Paweł Różyński, Jakub Różyński, Wojciech Kominek, Szymon Solecki, Aleksander Lachowski, Paweł Dymowski",
     "30 grzywien, 20 grzywien",
     "Sesja w piątek po św. Franciszku Wyznawcy 1679 r.: surowy wyrok kończący proces o napaść i pobicie Aleksandra Lachowskiego — sąd na podstawie inkwizycji uznaje winę Wojciecha Kominka, Szymona Soleckiego i Pawła Dymowskiego, skazując ich na 12 niedziel więzienia w wieży pańskiej, podwójne nawiązki 30 grzywien dla poszkodowanego oraz 20 grzywien winy sądowej pod zakładem 20 grzywien pokoju.",
     """[fol. 146r]
Actum Feria 6ta post Festum S. Francisci Confess[oris] prox[ima] 1679.
Inter Paulum Różyński et Filium eius Iacobum Actores et Albertum Kominek et Simonem Solecki Citat[os].
W sprawie przez Aktorów Różyńskich przeciwko Kominkowi i Soleckiemu intentowanej iż oni bez żadnej okazyi napadli na Lachowskiego y onego pobili y zranili. Sąd niniejszy przesłuchawszy pilnie stron obydwu a osobliwie z inkwizycyi ex parte Aktorów wywiedzionej, ponieważ się to jaśnie pokazało iż pozwani Solecki, Paweł Kominków syn i Dymowski zasadzili się na Lachowskiego i zbili go krwawo bez żadnej przyczyny, skazuje pozwanych aby za takowy gwałt y tumult w mieście odsiedzieli 12 niedziel w wieży pańskiej, zapłacili winy duplowanej złotych/grzywien 30 stronie aktorowej, a sądowi grzywien 20 oraz opłacili balwierza i koszta prawne, pod zakładem dwudziestu grzywien (20 grzywien) pokoju. D[ecretum] est."""),

    (293, "fol. 146v (138v / 146v)", "1679",
     "Rybakowa vs Jakub Wardęga; ławnik i cechmistrz kuśnierski Tomasz Pąskowicz vs Stanisław Pestka (pobicie oskubek); rezygnacja W. Dzierżanowskiego z żoną Ewą placu w rynku",
     "Rybakowa (wdowa), Jakub Wardęga, Tomasz Pąskowicz (ławnik i cechmistrz kuśnierski), Stanisław Pestka [Pąstka?], Wojciech Dzierżanowski, Ewa Dzierżanowska, Jan Barankowic",
     "8 złp",
     "Trzy wpisy na fol. 146v: 1) nakaz dla Jakuba Wardęgi oddania 8 złp Rybakowej; 2) sprawa sławetnego Tomasza Pąskowicza ławnika i cechmistrza kuśnierskiego (oraz braci cechowych) przeciwko Stanisławowi Pestce o pobicie podczas sprawowania urzędu cechmistrzowskiego (nakaz inkwizycji); 3) początek rezygnacji Wojciecha Dzierżanowskiego z żoną Ewą z domu i placu w rynku (obok wójta Walentego Janaszkowica) ku klasztorowi (ciąg dalszy na fol. 147r–148v).",
     """[fol. 146v]
Inter Rybakowa Actricem et Iacobum Wardęga Citat[um].
Sąd niniejszy nakazuje aby tenże aktor oddał 8 złp za powróz i inne rzeczy pozwanemu.

Inter Famatum Thomam Pąskowicz Scabinum Crasn[icensem] Ceichmagistrum Pellionum et alios fratres eiusd[em] Contubernii Actores ac Stanislaum Pestka [Pąstka?] Citat[um].
W sprawie o zniewagę i pobicie przez pozwanego Aktora na ten czas urząd swój administrującego, sąd niniejszy pozwala dylacyi na inkwizycyą do poniedziałku przyszłego, tymczasem pozwany jako nieposłuszny ma siedzieć w więzieniu.

Recognitio inter Albertum Dzierżanowski et Evam Consortem eius ac Iudaeum [Barankowic].
W domu Sławetnego P. Wojciecha Janaszkowica Wójta y Sędziego Kraśnickiego stanąwszy P. Wojciech Dzierżanowski z Ewą małżonką swoją sprzedali plac swój własny ze słodownią ku klasztorowi przy gościńcu lubelskim..."""),

    (294, "fol. 147r (139 / 147)", "1679",
     "Karta wklejona (fol. 147r): Kontrakt sprzedaży placu w rynku (obok wójta W. Janaszkowica i M. Dubielowica) przez Wojciecha Dzierżanowskiego Janowi Barankowicowi za 150 złp",
     "Wojciech Dzierżanowski, Jan Barankowic, Walenty Janaszkowic (wójt), Michał Dubielowic",
     "150 złp, 90 złp, 60 złp",
     "Wklejona mniejsza karta (fol. 147r): kontrakt łacińsko-polski, mocą którego uczciwy Wojciech Dzierżanowski sprzedaje plac w rynku miasta Kraśnika ('area in Circulo Civitatis', między placem wójta Walentego Janaszkowica a Michałem Dubielowicem) sławetnemu Janowi Barankowicowi za sumę 150 złp (90 złp gotówką, 60 złp do spłaty na św. Bartłomieja/Marcina).",
     """[fol. 147r]
Honestus Albertus Dzierżanowski vendit aream Famato Ioanni Barankowic in Circulo Civitatis Crasn[icensis] inter metas ex una Famati Valentini Janaszkowic Advocati, ex altera vero Famati Michaelis Dubielowic sitam cum omnibus attinentiis et pertinentiis.
Stało się pewne i wieczne nieodmienne kupno w ten niżej opisany sposób: Iż Wojciech Dzierżanowski z małżonką swoją sprzedał plac swój własny w rynku leżący ze wszystkimi przynależytościami Sławetnemu Janowi Barankowicowi za sumę złotych polskich sto pięćdziesiąt (150 złp), z których zaraz odebrał gotowych złotych 90, a na resztę złotych 60 dał mu czas do spłacenia na termin..."""),

    (295, "fol. 147v (139v / 147v)", "1679",
     "Karta wklejona (fol. 147v): Pełnomocnictwo (Plenipotentia) ks. Piotra Wereszczyńskiego prepozyta kraśnickiego dla Stanisława Drąga w sądach lubelskich (Wigilia Wniebowzięcia NMP 1679 r.)",
     "ks. Piotr Wereszczyński (prepozyt kraśnicki), Stanisław Drąg [Drąś?]",
     "-",
     "Odwrotna strona wklejonej karty (fol. 147v): akt z wigilii Wniebowzięcia NMP ('in Vigilia Assumptionis B.M.V.') 1679 r. — Wielebny ks. Piotr Wereszczyński, prepozyt kraśnicki kanoników regularnych, ustanawia swoim pełnomocnikiem Stanisława Drąga [Drąś?] do prowadzenia spraw w sądzie ziemskim i grodzkim lubelskim.",
     """[fol. 147v]
Actum Feria 2da in Vigilia Assumptionis B.M.V. [1679].
Comparuit personaliter coram Actis et Off[ici]o Consulari Crasn[icensi] Admodum Rndus Pater Petrus Wereszczyński Canonicorum Regularium Praepositus et Loci Ordinarius Generalis, qui in omnibus causis suis tam in Iudicio Terrestri quam Castrensi Lublinensi existentibus constituit suum verum et legitimum Plenipotentem Hon[estum] Stanislaum Drąg [Drąś?]..."""),

    (296, "fol. 148r (140 / 148)", "1679",
     "Rezygnacja W. Dzierżanowskiego i Ewy dla Żyda Herszka Moskowica (160 złp) oraz pełna rezygnacja placu w rynku na rzecz Jana Barankowica i żony Anny (150 złp)",
     "Wojciech Dzierżanowski, Ewa Dzierżanowska, Herszko Moskowic (Żyd), Jan Barankowic, Anna Barankowicowa, Walenty Janaszkowic (wójt), Michał Dubielowic",
     "160 złp, 150 złp, 90 złp, 60 złp",
     "Dwa akty rezygnacji na fol. 148r: 1) zakończenie rezygnacji Wojciecha Dzierżanowskiego z żoną Ewą dla Żyda Herszka Moskowica na sumę 160 złp (z dopiskiem 'Scribatur Resignatio in forma sua'); 2) pełna urzędowa rezygnacja placu w rynku (między wójtem Walentym Janaszkowicem a Michałem Dubielowicem) przez Wojciecha Dzierżanowskiego i żonę Ewę na rzecz sławetnego Jana Barankowica i żony jego Anny za sumę 150 złp (90 złp zapłacono, 60 złp w terminie — ciąg dalszy na fol. 148v).",
     """[fol. 148r]
[...] wraz z sukcesorami jego sprzedali na czasy wieczne za sumę złotych polskich sto sześćdziesiąt (160 złp) i z odebranych pieniędzy kwitują Żyda Herszka Moskowica i sukcesorów jego. Scribatur Resignatio in forma sua.

Resignatio inter Hon[estum] Albertum Dzierżanowski et Evam Consortem eius ac Famatum Ioannem Barankowic et Annam.
W domu Sławetnego P. Wojciecha Janaszkowica Wójta Kraśnickiego stanąwszy P. Wojciech Dzierżanowski z małżonką swoją Ewą zeznał, iż plac swój własny po rodzicach sobie dany, w rynku kraśnickim między z jednej strony Sławetnym P. Walentym Janaszkowicem a z drugiej strony Michałem Dubielowicem leżący, sprzedali Sławetnemu Panu Janowi Barankowicowi y Annie małżonce jego za sumę złotych polskich sto pięćdziesiąt (150 złp), z których zaraz odebrali 90 złotych, a 60 złotych na termin późniejszy..."""),

    (297, "fol. 148v (140v / 148v)", "1679",
     "Dokończenie rezygnacji placu dla Jana Barankowica i Anny (warunek mieszkania w izbie i płacenia podatków); notatka o donacji wzajemnej",
     "Wojciech Dzierżanowski, Ewa Dzierżanowska, Jan Barankowic, Anna Barankowicowa",
     "-",
     "Dokończenie aktu rezygnacji placu na rzecz Jana Barankowica i Anny (fol. 148v): warunek czasowego mieszkania sprzedawców w izbie do św. Marcina, płacenie podatków i pełne przekazanie własności kupującym; poniżej skrócona notatka o wzajemnej donacji ('in forma donationis') między małżonkami.",
     """[fol. 148v]
[...] a resztę złotych 60 do domku na terminie zapłacić, z warunkiem iż małżonkowie Dzierżanowscy do św. Marcina w tym domku mieszkać mogą, a podatki wszelkie z tego placu do skarbu miejskiego płacić będą, po czym całe prawo własności na kupujących Jana Barankowica y Annę przechodzi na wieczne czasy. Które kupno jest potwierdzone.

Scribatur Resignatio in forma donationis: Honestus Dzierżanowski cum Consorte sua donant bona...
Drugi zapis: Resignatio in forma ut supra inter Barankowic et Dzierżanowski."""),

    (298, "fol. 149r (141 / 149)", "1679",
     "Sesja przed św. Jadwigą 1679 r.: zeznania 2 świadków (Jan Sadowski i Stanisław Solecki) z instancji cechu kuśnierskiego o pobiciu cechmistrza Tomasza Pąskowicza przez Stanisława Cieszkowica",
     "Tomasz Pąskowicz (cechmistrz kuśnierski), Stanisław Cieszkowic [Cieślik?], Jan Sadowski [Gadowski?], Stanisław Solecki",
     "-",
     "Sesja w piątek przed św. Jadwigą 1679 r.: zeznania świadków z instancji cechu kuśnierskiego ('ex parte Cechae Magistrorum Pellionum') w sprawie znieważenia i pobicia cechmistrza Tomasza Pąskowicza podczas prowadzenia Stanisława Cieszkowica do więzienia: 1) Jan Sadowski zeznał, że w dzień sobotni przed domem T. Pąskowicza wybuchł hałas, gdy prowadzono Cieszkowica, który rzucił się i pobił cechmistrza za włosy; 2) Stanisław Solecki opisał szczegółowo próbę zabrania do więzienia, wyrwanie się Cieszkowica z rąk cechowych, pobicie cechmistrza i rzucanie się na matkę i braci.",
     """[fol. 149r]
Actum Feria 6ta ante Festum S. Hedvigis Electae Anno Dni 1679.
Testimonium ex parte Cechae Magistrorum Pellionum.
1. Honestus Ioannes Sadowski [Gadowski?] Civis Crasn[icensis] sub iuramento recognovit: W dzień sobotni pamiętam iż była wielka wrzawa przed domem Tomasza Pąskowicza cechmistrza, gdy prowadzono Stanisława Cieszkowica do więzienia, a on się wyrwał i uderzył cechmistrza Tomasza Pąskowicza w twarz i za włosy go porwał.
2dus Testis Honestus Stanisław Solecki mieszkający w Kraśniku to pod przysięgą zeznał: Mieszkając w domu Tomasza Pąskowicza cechmistrza słyszałem kiedy Stanisław Cieszkowic przyszedł do cechu, upijając się y mówiąc słowa zelżywe, a gdy go chcieli prowadzić do więzienia za nieposłuszeństwo, wyrwał się, porwał cechmistrza za głowę, pobił go y kopał nogami, ledwo go do więzienia wsadzono."""),

    (299, "fol. 149v (141v / 149v)", "1679",
     "Zeznania Sz. Świątka i T. Kowalczyka dla cechu kuśnierskiego; 3 zeznania z instancji Stanisława Cieszkowica (Sobestian Studzicki, Zuzanna Pankowa, wdowa Matowikowa)",
     "Szymon Świątek, Tomasz Kowalczyk, Tomasz Pąskowicz, Stanisław Cieszkowic, Sobestian Studzicki, Zuzanna Pankowa (wdowa), Matowikowa [?] (wdowa)",
     "-",
     "Ciąg dalszy zeznań dla cechu kuśnierskiego (3. Szymon Świątek i 4. Tomasz Kowalczyk potwierdzający bójkę z cechmistrzem); poniżej trzy zeznania z instancji oskarżonego Stanisława Cieszkowica: 1) Sobestian Studzicki (ławnik/mieszczanin), 2) Zuzanna Pankowa wdowa ze Starego Kraśnika i 3) wdowa Matowikowa, zeznające że to cechmistrz i Cieszkowicowa kłócili się na ulicy i pobili Cieszkowica przy prowadzeniu do więzienia.",
     """[fol. 149v]
3tius Testis Szymon Świątek to pod przysięgą zeznał: Żem był przy tym kiedy prowadzono Cieszkowica do więzienia, widziałem jak się wyrwał i bił cechmistrza kilka razy w twarz i za włosy porwał.
4tus Testis Tomasz Kowalczyk to pod przysięgą zeznał że widział jak Cieszkowic przy prowadzeniu do więzienia bił cechmistrza kilka razy w twarz.

Testimonium ex parte Stanislai Cieszkowic:
1. Honestus Sobestianus Studzicki to pod przysięgą zeznał: Że gdy Stanisław Cieszkowic szedł spokojnie ulicą, wyszedł cechmistrz z ludźmi i chciał go brać do więzienia bez żadnej przyczyny.
2dus Testis Zuzanna Pankowa wdowa ze Starego Kraśnika zeznała: Słyszałam hałas na ulicy gdy Cieszkowicowa wdowa kłóciła się i prowadzili Cieszkowica do więzienia, bijąc go po drodze.
3tius Testis Matowikowa [?] wdowa zeznała dokładnie to samo co Zuzanna Pankowa."""),

    (300, "fol. 150r (142 / 150)", "1679",
     "Odroczenie sprawy cechu kuśnierskiego vs St. Cieszkowica; dekret wdowy Dronowej vs Jakuba Wojtala (zburzenie płotu); Plewnikowa vs Janowic (zranienie chłopca); K. Barcheński vs Żyd Marek (szkoda w zbożu)",
     "Tomasz Pąskowicz (cechmistrz), Stanisław Cieszkowic, Dronowa [Bronowa?] (wdowa), Jakub Wojtal (ze Zdziechowic), Plewnikowa, Janowic, Kazimierz Barcheński [?], Marek (Żyd)",
     "-",
     "Cztery wpisy z sesji sądu wójtowsko-ławniczego: 1) odłożenie sprawy cechu kuśnierskiego przeciw Stanisławowi Cieszkowicowi do przyjazdu wójta; 2) wyrok w sprawie wdowy Dronowej przeciwko Jakubowi Wojtalowi ze Zdziechowic o zburzenie płotu (nakaz naprawy i zakaz pokoju); 3) wyrok w sprawie Plewnikowej przeciw Janowicowi o zranienie chłopca służącego (nakaz zapłaty kosztów i nawiązki); 4) sprawa Kazimierza Barcheńskiego przeciw Żydowi Markowi o szkodę w zbożu wyrządzoną przez świnie.",
     """[fol. 150r]
Inter Ceichmagistrum Pellionum et alios fratres Actores et Stanislaum Cieszkowic Citat[um].
Odłożona jest sprawa zabita między stronami a to dla nieobecności Pana Wójta do przyszłej sesyi, na którą strony mają stanąć.

Inter Dronowa [Bronowa?] Viduam Actricem et Iacobum Wojtal de Zdziechowice Citat[um].
Dekretem sądu niniejszego nakazano aby pozwany Jakub Wojtal zburzony płot własnym kosztem naprawił y więcej szkód nie czynił pod zakładem winy sądowej. D[ecretum] est.

Inter Plewnikowa Actricem et Janowic Citat[um].
Dekretem sądu niniejszego nakazano aby pozwany Janowic za zranienie chłopca Aktorki zapłacił koszta leczenia i nakłady prawne oraz przeprosił.

Inter Casimirum Barcheński [?] Actorem et Marcum Iudaeum Citat[um].
Skarżył Aktor na pozwanego o szkodę w zbożu przez świnie Żyda uczynioną, sąd nakazuje oszacowanie szkody przez sąsiadów i zapłatę. D[ecretum] est.""")
]

cat_map = {
    276: "Zeznania Świadków",
    277: "Zeznania / Protokół Sądowy",
    278: "Protokół Wójt.-Ławn.",
    279: "Dekret / Obdukcja",
    280: "Obdukcja / Kryminalne",
    281: "Zeznania Świadków",
    282: "Zeznania Świadków",
    283: "Protokół Wójt.-Ławn.",
    284: "Dekret / Kontumacja",
    285: "Zeznania Świadków",
    286: "Obdukcja / Kryminalne",
    287: "Zeznania Świadków",
    288: "Zeznania Świadków",
    289: "Protokół Wójt.-Ławn.",
    290: "Protestacja / Sądowe",
    291: "Protokół Wójt.-Ławn.",
    292: "Dekret Sądowy / Kryminalne",
    293: "Protokół Wójt.-Ławn.",
    294: "Kontrakt / Sprzedaż",
    295: "Pełnomocnictwo (Plenipotentia)",
    296: "Rezygnacja / Sprzedaż",
    297: "Rezygnacja / Donacja",
    298: "Zeznania Świadków (Cech)",
    299: "Zeznania Świadków (Cech)",
    300: "Dekrety Sądowe"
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

with open("main_data_j21_part12.json", "w", encoding="utf-8") as f:
    json.dump(main_data, f, ensure_ascii=False, indent=2)

print(f"Zapisano main_data_j21_part12.json: {len(main_data)} skanow.")
